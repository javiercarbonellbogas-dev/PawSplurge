#!/usr/bin/env python3
"""Try CJ search parameter variants and record result counts and first names (data/cj_probe.json)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cj_catalog as c

tests = [
    ("listV2", {"keyWord": "cat toy", "page": 1, "size": 10}),
    ("listV2", {"keyWord": "flapping bird cat toy", "page": 1, "size": 10}),
    ("listV2", {"keyWord": "cat toy", "page": 1, "size": 10, "countryCode": "DE"}),
    ("listV2", {"keyWord": "cat tree", "page": 1, "size": 10, "warehouseCountryCode": "DE"}),
    ("listV2", {"keyWord": "cat tree", "page": 1, "size": 10, "startWarehouseInventory": 1, "countryCode": "DE"}),
    ("list", {"productNameEn": "cat tree", "pageNum": 1, "pageSize": 10}),
    ("list", {"productNameEn": "cat tree", "pageNum": 1, "pageSize": 10, "countryCode": "DE"}),
    ("list", {"productName": "cat tree", "pageNum": 1, "pageSize": 10, "countryCode": "DE"}),
]
out = []
key = os.environ["CJ_API_KEY"].strip()
tok = c.call("POST", "/authentication/getAccessToken", body={"apiKey": key})["accessToken"]
for ep, params in tests:
    d = c.call("GET", "/product/" + ep, tok, params)
    names = []
    total = None
    if d:
        total = d.get("totalRecords") or d.get("total")
        if ep == "listV2":
            for b in d.get("content") or []:
                names += [p.get("nameEn") for p in b.get("productList") or []]
        else:
            names = [p.get("productNameEn") for p in d.get("list") or []]
    out.append({"ep": ep, "params": params, "total": total, "names": names[:8]})
json.dump({"tests": out, "log": c.LOG}, open(os.path.join(c.ROOT, "data", "cj_probe.json"), "w"), indent=1)
