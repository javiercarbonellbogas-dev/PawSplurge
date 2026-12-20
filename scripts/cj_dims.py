#!/usr/bin/env python3
"""Fetch full CJ details for products whose sizes we need: every gallery and description photo
(640 px) plus variant dimension fields. Reads data/dims_pids.json, writes data/dims/. Needs CJ_API_KEY."""
import io, json, os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cj_catalog as c

OUT = os.path.join(c.ROOT, "data", "dims")


def save(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    from PIL import Image
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    im.thumbnail((640, 640))
    im.save(dest, "JPEG", quality=80)


def main():
    pids = json.load(open(os.path.join(c.ROOT, "data", "dims_pids.json")))
    os.makedirs(OUT, exist_ok=True)
    key = os.environ.get("CJ_API_KEY", "").strip()
    tok = (c.call("POST", "/authentication/getAccessToken", body={"apiKey": key}) or {}).get("accessToken")
    if not tok:
        c.log("no token"); return
    index = {}
    for pid in pids:
        d = c.detail(tok, pid) or {}
        gallery = c.images_of(d)
        desc = re.findall(r'<img[^>]+src="([^"]+)"', d.get("description") or "", flags=re.I)
        urls = list(dict.fromkeys(gallery + desc))[:30]
        folder = os.path.join(OUT, pid); os.makedirs(folder, exist_ok=True)
        files = []
        for i, u in enumerate(urls):
            dest = os.path.join(folder, f"{i:02d}.jpg")
            try:
                save(u if u.startswith("http") else "https:" + u, dest); files.append(f"{i:02d}.jpg")
            except Exception as e:
                c.log(f"{pid} img {i}: {e}")
        vars_ = [{k: v.get(k) for k in ("variantKey", "variantLength", "variantWidth", "variantHeight", "variantStandard", "variantWeight", "variantVolume")} for v in d.get("variants") or []]
        index[pid] = {"name": d.get("productNameEn"), "packing": d.get("packingNameEn"), "gallery": len(gallery),
                      "files": files, "variants": vars_, "description": c.text_of(d.get("description"))}
        c.log(f"{pid}: {len(files)} photos")
    json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
