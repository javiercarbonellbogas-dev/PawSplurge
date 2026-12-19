#!/usr/bin/env python3
"""Phase 2: build the store catalogue from hand-picked CJ products (data/cj_picks.json).

Each pick is {"pid": ...} (fetch that product) or {"query": ...} (keyword search over the
whole CJ catalogue; take the most-listed relevant result). Prefers a variant with EU stock;
otherwise ships from CJ's China warehouse. Writes data/cj_catalog.json and assets/p/<pid>/n.webp.
"""
import json, os, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cj_catalog as c

EU = ["DE", "FR", "ES", "IT", "PL", "CZ", "NL", "BE", "HU"]
WANT = 30


def build(token, pid, query, used, want_variant=None):
    stock, per_vid = c.eu_stock(token, pid, EU)
    d = c.detail(token, pid)
    if not d:
        return None
    imgs = c.images_of(d)
    if not imgs:
        c.log(f"    {pid}: no images")
        return None
    variants = []
    for v in d.get("variants") or []:
        if not v.get("vid"):
            continue
        variants.append({"vid": v["vid"], "name": v.get("variantNameEn") or v.get("variantKey"),
                         "key": v.get("variantKey"), "sku": v.get("variantSku"),
                         "price": c.num(v.get("variantSellPrice")), "image": v.get("variantImage"),
                         "eu_stock": per_vid.get(v["vid"], {})})
    if not variants:
        c.log(f"    {pid}: no variants")
        return None
    variants.sort(key=lambda v: -sum(v["eu_stock"].values()))
    if want_variant:
        variants.sort(key=lambda v: 0 if want_variant.lower() in (v["key"] or v["name"] or "").lower() else 1)
    v0 = variants[0]
    fr, start = [], None
    for cc in sorted(v0["eu_stock"], key=lambda k: -v0["eu_stock"][k]) + ["CN"]:
        fr = c.freight(token, v0["vid"], cc)
        if fr:
            start = cc
            break
    if not fr:
        c.log(f"    {pid}: no freight to ES")
        return None
    folder = os.path.join(c.ROOT, "assets", "p", pid)
    os.makedirs(folder, exist_ok=True)
    local = []
    for i, u in enumerate(imgs[:5]):
        dest = os.path.join(folder, f"{i + 1}.webp")
        try:
            c.download(u, dest)
            local.append(os.path.relpath(dest, c.ROOT))
        except Exception as e:
            c.log(f"    image fail: {e}")
    if not local:
        return None
    return {
        "query": query, "pid": pid, "name_cj": d.get("productNameEn"), "sku": d.get("productSku"),
        "eu_stock": stock, "from": start, "price_usd": v0["price"], "weight_g": c.num(d.get("productWeight")),
        "variants": variants[:15], "freight_to_es": fr[:3], "images": local,
        "category_cj": d.get("categoryName"), "description": c.text_of(d.get("description")),
    }


def variant_images(out):
    """Download each variant's own photo to assets/p/<pid>/v-<vid>.webp (skips ones already there)."""
    for lst in out["cats"].values():
        for r in lst:
            for v in r["variants"]:
                u = v.get("image")
                if not u:
                    continue
                if u.startswith("//"):
                    u = "https:" + u
                dest = os.path.join(c.ROOT, "assets", "p", r["pid"], f"v-{v['vid']}.webp")
                if os.path.exists(dest):
                    continue
                try:
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    c.download(u, dest)
                except Exception as e:
                    c.log(f"    variant image fail {r['pid']} {v['vid']}: {e}")


def main():
    picks = json.load(open(os.path.join(c.ROOT, "data", "cj_picks.json")))
    key = os.environ.get("CJ_API_KEY", "").strip()
    token = (c.call("POST", "/authentication/getAccessToken", body={"apiKey": key}) or {}).get("accessToken")
    out = {"cats": {}}
    if not token:
        c.log("no token")
        return out
    used = set()
    prev = {}
    try:
        for lst in json.load(open(os.path.join(c.ROOT, "data", "cj_catalog.json")))["cats"].values():
            for r in lst:
                prev[r["pid"]] = r
    except Exception:
        pass
    for cat, items in picks.items():
        res = []
        c.log(f"== {cat}")
        for it in items:
            if len(res) >= WANT:
                break
            try:
                if "pid" in it:
                    cands = [it["pid"]]
                else:
                    hits = c.search(token, it["query"])
                    hits.sort(key=lambda h: -h["listed"])
                    cands = [h["pid"] for h in hits[:4]]
                for pid in cands:
                    if pid in used:
                        continue
                    r = (None if it.get("variant") and not (prev.get(pid) or {}).get("variant_pick") else prev.get(pid)) or build(token, pid, it.get("query"), used, it.get("variant"))
                    if r and it.get("variant"):
                        r["variant_pick"] = it["variant"]
                    if r:
                        used.add(pid)
                        res.append(r)
                        c.log(f"  OK {pid} {r['from']} ${r['price_usd']} +{r['freight_to_es'][0]['price']} {r['name_cj'][:70]}")
                        break
                else:
                    c.log(f"  MISS {it}")
            except Exception:
                c.log(traceback.format_exc())
        out["cats"][cat] = res
        json.dump(out, open(os.path.join(c.ROOT, "data", "cj_catalog.json"), "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    try:
        o = main()
        variant_images(o)
        json.dump(o, open(os.path.join(c.ROOT, "data", "cj_catalog.json"), "w"), ensure_ascii=False, indent=1)
    except Exception:
        c.log(traceback.format_exc())
    open(os.path.join(c.ROOT, "data", "cj_log.txt"), "w").write("\n".join(c.LOG) + "\n")
