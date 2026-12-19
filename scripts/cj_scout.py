#!/usr/bin/env python3
"""Scout: search CJ for candidate products and save small photos to review by eye.

Reads data/scout_queries.json ({"queries": [...], "per_query": N}), writes data/scout/index.json
and data/scout/<pid>_<n>.jpg (first 4 photos, 320 px). Nothing here goes into the store:
picks are added to data/cj_picks.json by hand afterwards. Needs env CJ_API_KEY.
"""
import io, json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cj_catalog as c

OUT = os.path.join(c.ROOT, "data", "scout")


def thumb(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    from PIL import Image
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    im.thumbnail((320, 320))
    im.save(dest, "JPEG", quality=78)


def main():
    cfg = json.load(open(os.path.join(c.ROOT, "data", "scout_queries.json")))
    os.makedirs(OUT, exist_ok=True)
    key = os.environ.get("CJ_API_KEY", "").strip()
    tok = (c.call("POST", "/authentication/getAccessToken", body={"apiKey": key}) or {}).get("accessToken")
    if not tok:
        c.log("no token")
        return
    path = os.path.join(OUT, "index.json")
    index = json.load(open(path)) if os.path.exists(path) else {}
    for q in cfg["queries"]:
        hits = c.search(tok, q)
        hits.sort(key=lambda h: -h["listed"])
        c.log(f"== {q}: {len(hits)} hits")
        for h in hits[: cfg.get("per_query", 8)]:
            pid = h["pid"]
            if pid in index:
                index[pid]["queries"].append(q)
                continue
            d = c.detail(tok, pid)
            if not d:
                continue
            imgs = c.images_of(d)[:4]
            files = []
            for i, u in enumerate(imgs):
                dest = os.path.join(OUT, f"{pid}_{i + 1}.jpg")
                try:
                    thumb(u, dest)
                    files.append(os.path.basename(dest))
                except Exception as e:
                    c.log(f"   img fail {pid}: {e}")
            vs = d.get("variants") or []
            index[pid] = {"name": h["name"], "price_usd": h["price"], "listed": h["listed"], "queries": [q],
                          "weight_g": c.num(d.get("productWeight")), "category": d.get("categoryName"),
                          "variants": [v.get("variantKey") or v.get("variantNameEn") for v in vs][:20],
                          "files": files}
            c.log(f"  {pid} ${h['price']} listed {h['listed']} {h['name'][:70]}")
        json.dump(index, open(os.path.join(OUT, "index.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        c.log("error", repr(e))
    open(os.path.join(c.ROOT, "data", "scout_log.txt"), "w").write("\n".join(c.LOG) + "\n")
