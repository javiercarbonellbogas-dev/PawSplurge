#!/usr/bin/env python3
"""Probe: freight destinations for EU-warehouse items, and candidate lists for keyword queries."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cj_catalog as c

FREIGHT_PIDS = ["2067157172623015937", "2004764489420156929", "2067127531210465281", "1990691674766823426", "1990503393088167938"]
DESTS = ["DE", "ES", "FR", "IT", "AT", "NL"]
QUERIES = [
 "cat tree", "modern cat tree wood", "cat wall shelf", "cat climbing wall", "cat exercise wheel", "cat window perch",
 "litter box enclosure", "cat house wooden", "cat scratcher lounge", "cardboard cat house", "dog sofa bed", "pet stairs",
 "elevated dog bowl stand", "cat hammock bed", "cat condo", "flower cat tree", "cactus cat tree", "cat bed furniture",
 "calming donut pet bed", "lick mat dog", "spinning slow feeder", "cat sleeping bag", "pet blanket", "cat cave",
 "ball launcher dog", "snuffle mat", "cat track toy", "bubble machine dog", "dog puzzle toy", "cat tunnel",
 "hands free dog leash", "cat backpack", "dog water bottle", "dog car seat", "dog harness", "dog backpack carrier",
 "pet stroller", "dog raincoat", "paw cleaner", "paw print kit", "cat mug", "pet hair remover", "nail grinder",
 "slicker brush", "treat pouch", "grooming vacuum", "pet hair laundry", "pet keychain", "dog ornament"]
key = os.environ["CJ_API_KEY"].strip()
tok = c.call("POST", "/authentication/getAccessToken", body={"apiKey": key})["accessToken"]
out = {"freight": {}, "queries": {}}
for pid in FREIGHT_PIDS:
    stock, per_vid = c.eu_stock(tok, pid, ["DE", "ES", "FR", "IT", "PL"])
    vid = next(iter(per_vid), None)
    res = {"stock": stock}
    for dst in DESTS:
        d = c.call("POST", "/logistic/freightCalculate", tok,
                   body={"startCountryCode": "DE", "endCountryCode": dst, "products": [{"quantity": 1, "vid": vid}]})
        res[dst] = [(o.get("logisticName"), o.get("logisticPrice")) for o in (d or [])][:3]
    out["freight"][pid] = res
for q in QUERIES:
    d = c.call("GET", "/product/listV2", tok, {"keyWord": q, "page": 1, "size": 30})
    hits = []
    for b in (d or {}).get("content") or []:
        for p in b.get("productList") or []:
            hits.append([p.get("id"), p.get("nameEn", "")[:90], p.get("listedNum"), p.get("sellPrice") or p.get("nowPrice")])
    out["queries"][q] = hits
out["log"] = c.LOG
json.dump(out, open(os.path.join(c.ROOT, "data", "cj_probe.json"), "w"), ensure_ascii=False, indent=0)
