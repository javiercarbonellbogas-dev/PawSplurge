#!/usr/bin/env python3
"""Phase 1: list every pet product CJ holds in its EU warehouses (data/cj_eu_pool.json).

/product/list with countryCode filters by warehouse; productNameEn matches loosely, so we
page through broad pet terms and keep everything, then choose by hand.
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cj_catalog as c

TERMS = ["pet", "dog", "cat", "puppy", "kitten"]
COUNTRIES = ["DE", "FR", "ES", "IT", "PL", "CZ", "NL", "BE", "HU"]
key = os.environ.get("CJ_API_KEY", "").strip()
pool = {}
try:
    tok = c.call("POST", "/authentication/getAccessToken", body={"apiKey": key})["accessToken"]
    for cc in COUNTRIES:
        for term in TERMS:
            page = 1
            while page <= 40:
                d = c.call("GET", "/product/list", tok,
                           {"productNameEn": term, "pageNum": page, "pageSize": 200, "countryCode": cc})
                if not d:
                    break
                rows = d.get("list") or []
                if page == 1:
                    c.log(f"{cc} '{term}': total {d.get('total')}")
                    c.save_debug("pool_list", d)
                for p in rows:
                    pid = p.get("pid")
                    if not pid:
                        continue
                    e = pool.setdefault(pid, {
                        "pid": pid, "name": p.get("productNameEn"), "price": p.get("sellPrice"),
                        "cat": p.get("categoryName"), "listed": p.get("listedNum"),
                        "image": p.get("productImage"), "weight": p.get("productWeight"), "countries": []})
                    if cc not in e["countries"]:
                        e["countries"].append(cc)
                if len(rows) < 200:
                    break
                page += 1
except Exception as e:
    c.log("error", repr(e))
c.log(f"pool size {len(pool)}")
os.makedirs(os.path.join(c.ROOT, "data"), exist_ok=True)
json.dump(sorted(pool.values(), key=lambda x: -(x.get("listed") or 0)),
          open(os.path.join(c.ROOT, "data", "cj_eu_pool.json"), "w"), ensure_ascii=False, indent=0)
open(os.path.join(c.ROOT, "data", "cj_pool_log.txt"), "w").write("\n".join(c.LOG) + "\n")
