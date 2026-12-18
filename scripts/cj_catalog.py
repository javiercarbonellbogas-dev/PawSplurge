#!/usr/bin/env python3
"""Find CJdropshipping products with EU stock for each store section and download their photos.

Reads data/cj_search.json, writes data/cj_catalog.json, data/cj_log.txt, data/cj_debug/*.json
and assets/p/<pid>/<n>.webp. Never exits non-zero: everything is logged so the run can be reviewed.
Needs env CJ_API_KEY. Uses only the standard library plus Pillow (optional) for image resizing.
"""
import io, json, os, re, sys, time, traceback, urllib.parse, urllib.request

CJ = "https://developers.cjdropshipping.com/api2.0/v1"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = []
DEBUG_SAVED = set()


def log(*a):
    line = " ".join(str(x) for x in a)
    print(line, flush=True)
    LOG.append(line)


def save_debug(name, obj):
    if name in DEBUG_SAVED:
        return
    DEBUG_SAVED.add(name)
    d = os.path.join(ROOT, "data", "cj_debug")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, name + ".json"), "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


LAST = [0.0]


def call(method, path, token=None, params=None, body=None, tries=4):
    for attempt in range(tries):
        wait = 1.15 - (time.time() - LAST[0])
        if wait > 0:
            time.sleep(wait)
        url = CJ + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Content-Type", "application/json")
        if token:
            req.add_header("CJ-Access-Token", token)
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                LAST[0] = time.time()
                res = json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            LAST[0] = time.time()
            txt = e.read().decode(errors="replace")[:300]
            log(f"  HTTP {e.code} {path}: {txt}")
            if e.code == 429:
                time.sleep(3 * (attempt + 1))
                continue
            return None
        except Exception as e:
            LAST[0] = time.time()
            log(f"  error {path}: {e}")
            time.sleep(2)
            continue
        if res.get("result") is False or res.get("code") not in (200, None):
            msg = str(res.get("message"))
            log(f"  CJ {path} code={res.get('code')} msg={msg[:200]}")
            if "too many" in msg.lower() or res.get("code") in (1600200, 429):
                time.sleep(3 * (attempt + 1))
                continue
            return None
        return res.get("data")
    return None


def num(x):
    try:
        if isinstance(x, str):
            x = re.split(r"\s*-+\s*", x.strip())[0]
        return float(x)
    except Exception:
        return 0.0


STOP = {"pet", "pets", "for", "and", "with", "the", "a", "of", "set", "large", "small", "indoor", "toy", "toys"}


def words(t):
    return {w[:-1] if w.endswith("s") and len(w) > 3 else w for w in re.findall(r"[a-z]+", (t or "").lower())}


def relevant(query, name):
    q = words(query) - STOP
    if not q:
        return True
    n = words(name)
    hit = len(q & n)
    return hit >= max(1, (len(q) + 1) // 2)


def search(token, query):
    """Keyword search (CJ ignores keywords when a country filter is added). Returns relevant hits in CJ order."""
    out = []
    data = call("GET", "/product/listV2", token, {"keyWord": query, "page": 1, "size": 40})
    if data is not None:
        save_debug("listV2", data)
        for b in data.get("content") or []:
            for p in (b.get("productList") or []):
                out.append({
                    "pid": p.get("id") or p.get("pid"),
                    "name": p.get("nameEn") or "",
                    "price": num(p.get("nowPrice") or p.get("sellPrice")),
                    "listed": int(num(p.get("listedNum") or 0)),
                })
    seen, res = set(), []
    for p in out:
        key = re.sub(r"\W+", "", p["name"].lower())[:40]
        if p["pid"] and key not in seen and relevant(query, p["name"]):
            seen.add(key)
            res.append(p)
    return res


def eu_stock(token, pid, eu):
    """Return ({country: qty}, {vid: {country: qty}}) for EU warehouses."""
    data = call("GET", "/product/stock/getInventoryByPid", token, {"pid": pid})
    if not isinstance(data, dict):
        return {}, {}
    save_debug("stock_pid", data)
    total = {}
    for r in data.get("inventories") or []:
        cc, n = r.get("countryCode"), int(num(r.get("totalInventoryNum")))
        if cc in eu and n > 0:
            total[cc] = total.get(cc, 0) + n
    per_vid = {}
    for v in data.get("variantInventories") or []:
        for r in v.get("inventory") or []:
            cc, n = r.get("countryCode"), int(num(r.get("totalInventory")))
            if cc in eu and n > 0:
                per_vid.setdefault(v.get("vid"), {})[cc] = n
    return total, per_vid


def detail(token, pid):
    data = call("GET", "/product/query", token, {"pid": pid})
    if data:
        save_debug("query", data)
    return data


def freight(token, vid, start):
    data = call("POST", "/logistic/freightCalculate", token,
                body={"startCountryCode": start, "endCountryCode": "ES", "products": [{"quantity": 1, "vid": vid}]})
    if data:
        save_debug("freight", data)
    opts = []
    for o in data or []:
        opts.append({"name": o.get("logisticName"), "price": num(o.get("logisticPrice")), "aging": o.get("logisticAging")})
    opts.sort(key=lambda o: o["price"] if o["price"] > 0 else 9999)
    return opts


def images_of(d):
    imgs = []
    s = d.get("productImageSet") or d.get("productImage") or []
    if isinstance(s, str):
        try:
            s = json.loads(s)
        except Exception:
            s = [x for x in re.split(r"[,;]", s) if x.startswith("http")]
    for u in s:
        if isinstance(u, str) and u.startswith("http") and u not in imgs:
            imgs.append(u)
    return imgs


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.thumbnail((1100, 1100))
        im.save(dest, "WEBP", quality=80)
    except ImportError:
        with open(dest, "wb") as f:
            f.write(raw)


def text_of(html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html or "", flags=re.S | re.I)
    t = re.sub(r"<br\s*/?>|</p>|</li>|</div>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&nbsp;", " ", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()[:1800]


def main():
    cfg = json.load(open(os.path.join(ROOT, "data", "cj_search.json")))
    eu = cfg["eu_countries"]
    want = cfg["want_per_cat"]
    key = os.environ.get("CJ_API_KEY", "").strip()
    out = {"generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cats": {}}
    if not key:
        log("CJ_API_KEY missing")
        return out
    tok = call("POST", "/authentication/getAccessToken", body={"apiKey": key})
    token = (tok or {}).get("accessToken")
    if not token:
        log("could not get access token")
        return out
    log("token ok")
    used = set()
    for cat, queries in cfg["cats"].items():
        picks = []
        log(f"== {cat}")
        for q in queries:
            if len(picks) >= want:
                break
            cands = [c for c in search(token, q) if c["pid"] not in used]
            log(f"  '{q}': {len(cands)} relevant")
            chosen = None
            for c in cands[:10]:
                stock, per_vid = eu_stock(token, c["pid"], eu)
                if not stock:
                    continue
                d = detail(token, c["pid"])
                if not d:
                    continue
                imgs = images_of(d)
                if not imgs:
                    log(f"    skip {c['pid']} (no images)")
                    continue
                variants = []
                for v in d.get("variants") or []:
                    if v.get("vid") in per_vid:
                        variants.append({"vid": v.get("vid"), "name": v.get("variantNameEn") or v.get("variantKey"),
                                         "sku": v.get("variantSku"), "price": num(v.get("variantSellPrice")),
                                         "image": v.get("variantImage"), "eu_stock": per_vid[v.get("vid")]})
                if not variants:
                    log(f"    skip {c['pid']} (no variant with EU stock)")
                    continue
                fr, start = [], None
                for cc in sorted(variants[0]["eu_stock"], key=lambda k: -variants[0]["eu_stock"][k]):
                    fr = freight(token, variants[0]["vid"], cc)
                    if fr:
                        start = cc
                        break
                if not fr:
                    log(f"    skip {c['pid']} (no freight to ES)")
                    continue
                folder = os.path.join(ROOT, "assets", "p", c["pid"])
                os.makedirs(folder, exist_ok=True)
                local = []
                for i, u in enumerate(imgs[:4]):
                    dest = os.path.join(folder, f"{i + 1}.webp")
                    try:
                        download(u, dest)
                        local.append(os.path.relpath(dest, ROOT))
                    except Exception as e:
                        log(f"    image fail {u}: {e}")
                if not local:
                    continue
                chosen = {
                    "query": q, "pid": c["pid"], "name_cj": d.get("productNameEn") or c["name"],
                    "sku": d.get("productSku"), "listed": c["listed"], "eu_stock": stock, "from": start,
                    "price_usd": variants[0]["price"] or c["price"], "weight_g": num(d.get("productWeight")),
                    "variants": variants[:12], "freight_to_es": fr[:3], "images": local,
                    "category_cj": d.get("categoryName"), "description": text_of(d.get("description")),
                }
                break
            if chosen:
                used.add(chosen["pid"])
                picks.append(chosen)
                log(f"    PICK {chosen['pid']} {chosen['name_cj'][:70]} ${chosen['price_usd']} from {chosen['from']}")
        out["cats"][cat] = picks
        log(f"   {cat}: {len(picks)} picks")
        json.dump(out, open(os.path.join(ROOT, "data", "cj_catalog.json"), "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    try:
        res = main()
        json.dump(res, open(os.path.join(ROOT, "data", "cj_catalog.json"), "w"), ensure_ascii=False, indent=1)
    except Exception:
        log(traceback.format_exc())
    with open(os.path.join(ROOT, "data", "cj_log.txt"), "w") as f:
        f.write("\n".join(LOG) + "\n")
    sys.exit(0)
