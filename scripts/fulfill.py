#!/usr/bin/env python3
"""PawSplurge order automation.

Runs on GitHub Actions every 15 minutes:
1. Reads completed, paid Stripe Checkout Sessions created by the store's Payment Links.
2. For each session not yet processed, creates the order in CJdropshipping. With the repository
   variable CJ_PAY_WITH_BALANCE=true it is also paid with the CJ wallet (payType=2); otherwise it is
   only created (payType=3) and waits in MyCJ to be paid by card or PayPal.
3. Records the session in data/processed.json so it is never sent twice. CJ also treats
   orderNumber (= Stripe session id) as idempotent: resubmitting returns the existing order.

Secrets (GitHub > Settings > Secrets and variables > Actions):
  STRIPE_API_KEY  restricted key, read-only: Checkout Sessions, Products, Prices
  CJ_API_KEY      CJdropshipping API key

Safety: with a Stripe *test* key (rk_test_/sk_test_) no real CJ order is created
(dry run), unless CJ_LIVE_ORDERS=true is set as a repository variable.
Only standard library: no pip install needed.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

STRIPE = "https://api.stripe.com/v1"
CJ = "https://developers.cjdropshipping.com/api2.0/v1"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "data", "processed.json")
LOOKBACK_DAYS = 7
STORE_TAG = "pawsplurge"
DEFAULT_LOGISTIC = os.environ.get("CJ_DEFAULT_LOGISTIC", "CJPacket Ordinary")
DEFAULT_FROM = os.environ.get("CJ_DEFAULT_FROM", "CN")
IOSS_LIMIT_CENTS = 15000
PAY_WITH_BALANCE = os.environ.get("CJ_PAY_WITH_BALANCE", "").lower() == "true"


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def http(method, url, headers=None, body=None):
    data = None
    headers = dict(headers or {})
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:500]
        raise RuntimeError(f"{method} {url.split('?')[0]} -> HTTP {e.code}: {detail}")


def stripe_get(path, params, key):
    q = urllib.parse.urlencode(params, doseq=True)
    return http("GET", f"{STRIPE}{path}?{q}", {"Authorization": f"Bearer {key}"})


def load_state():
    try:
        with open(STATE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"processed": {}}


def save_state(state):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w") as f:
        json.dump(state, f, indent=2, sort_keys=True)
        f.write("\n")


def paid_sessions(key):
    since = int(time.time()) - LOOKBACK_DAYS * 86400
    params = {"status": "complete", "limit": 100, "created[gte]": since}
    out, after = [], None
    while True:
        if after:
            params["starting_after"] = after
        page = stripe_get("/checkout/sessions", params, key)
        for s in page.get("data", []):
            if s.get("payment_status") == "paid" and (s.get("metadata") or {}).get("store") == STORE_TAG:
                out.append(s)
        if not page.get("has_more"):
            return out
        after = page["data"][-1]["id"]


def line_items(session_id, key):
    page = stripe_get(f"/checkout/sessions/{session_id}/line_items",
                      {"limit": 100, "expand[]": "data.price.product"}, key)
    return page.get("data", [])


def cj_token(api_key):
    r = http("POST", f"{CJ}/authentication/getAccessToken", body={"apiKey": api_key})
    if not r.get("result"):
        raise RuntimeError(f"CJ login failed: {r.get('message')}")
    return r["data"]["accessToken"]


def build_order(session, items):
    ship = (session.get("collected_information") or {}).get("shipping_details") \
        or session.get("shipping_details") or {}
    addr = ship.get("address") or {}
    cust = session.get("customer_details") or {}
    products, from_codes, logistics = [], set(), set()
    for li in items:
        prod = (li.get("price") or {}).get("product") or {}
        meta = prod.get("metadata") or {}
        vid = meta.get("cj_vid") or ""
        sku = meta.get("cj_sku") or ""
        if (not vid and not sku) or sku.upper() == "PENDIENTE":
            raise RuntimeError(f"product {prod.get('id')} ({prod.get('name')}) has no CJ vid/sku in metadata")
        p = {"quantity": li["quantity"]}
        if vid:
            p["vid"] = vid
        else:
            p["sku"] = sku
        products.append(p)
        from_codes.add(meta.get("cj_from", DEFAULT_FROM))
        logistics.add(meta.get("cj_logistic", DEFAULT_LOGISTIC))
    if len(from_codes) > 1 or len(logistics) > 1:
        raise RuntimeError("items ship from different CJ warehouses/methods; split not supported yet")
    if not addr.get("line1") or not addr.get("country"):
        raise RuntimeError("missing shipping address")
    return {
        "orderNumber": session["id"],
        "shippingCountryCode": addr.get("country"),
        "shippingCountry": addr.get("country"),
        "shippingProvince": addr.get("state") or addr.get("city") or "",
        "shippingCity": addr.get("city") or "",
        "shippingZip": addr.get("postal_code") or "",
        "shippingAddress": addr.get("line1"),
        "shippingAddress2": addr.get("line2") or "",
        "shippingCustomerName": ship.get("name") or cust.get("name") or "",
        "shippingPhone": cust.get("phone") or "",
        "email": cust.get("email") or "",
        "logisticName": logistics.pop(),
        "fromCountryCode": from_codes.pop(),
        "payType": 2 if PAY_WITH_BALANCE else 3,
        # EU import VAT: CJ's IOSS covers parcels up to EUR 150, so the customer pays nothing on delivery.
        # Above that IOSS cannot be used (EU rule) and the parcel goes without it.
        **({"iossType": 3, "iossNumber": "CJ-IOSS"} if (session.get("amount_total") or 0) <= IOSS_LIMIT_CENTS
           else {"iossType": 1}),
        "remark": "PawSplurge",
        "products": products,
    }


def main():
    skey = os.environ.get("STRIPE_API_KEY") or die("STRIPE_API_KEY secret missing")
    ckey = os.environ.get("CJ_API_KEY") or die("CJ_API_KEY secret missing")
    if not skey.startswith(("rk_", "sk_")):
        print("::warning::STRIPE_API_KEY does not look like a Stripe key (it should start with rk_test_ "
              "or rk_live_). Nothing was done. Replace the secret in GitHub > Settings > Secrets.")
        return 0
    test_mode = skey.startswith(("rk_test_", "sk_test_"))
    live_orders = os.environ.get("CJ_LIVE_ORDERS", "").lower() == "true"
    # Real CJ orders (which spend CJ balance) only when the repo variable CJ_LIVE_ORDERS is "true".
    dry_run = not live_orders
    print(f"Stripe mode: {'TEST' if test_mode else 'LIVE'}; CJ orders: {'DRY RUN' if dry_run else 'REAL'}; "
          f"CJ payment: {'wallet balance' if PAY_WITH_BALANCE else 'created only, pay in MyCJ'}")

    state = load_state()
    done = state.setdefault("processed", {})
    sessions = [s for s in paid_sessions(skey) if s["id"] not in done]
    print(f"{len(sessions)} new paid session(s)")
    if not sessions:
        return 0

    token = None if dry_run else cj_token(ckey)
    failures = 0
    for s in sessions:
        try:
            order = build_order(s, line_items(s["id"], skey))
            if dry_run:
                print(f"[dry run] {s['id']}: would create CJ order "
                      f"({len(order['products'])} line(s), to {order['shippingCountryCode']})")
                done[s["id"]] = {"status": "dry_run", "at": int(time.time())}
                continue
            r = http("POST", f"{CJ}/shopping/order/createOrderV2",
                     {"CJ-Access-Token": token, "platformToken": ""}, order)
            if not r.get("result"):
                raise RuntimeError(f"CJ refused order: {r.get('message')}")
            d = r.get("data") or {}
            done[s["id"]] = {"status": "sent", "cj_order_id": d.get("orderId"),
                             "cj_status": d.get("orderStatus"), "at": int(time.time())}
            print(f"OK {s['id']} -> CJ order {d.get('orderId')} ({d.get('orderStatus')})")
        except Exception as e:  # keep going with the other orders, fail the run at the end
            if dry_run:
                print(f"[dry run] {s['id']} would fail: {e}")
                done[s["id"]] = {"status": "dry_run_error", "error": str(e)[:300], "at": int(time.time())}
                continue
            failures += 1
            print(f"FAILED {s['id']}: {e}", file=sys.stderr)
        finally:
            save_state(state)
    if failures:
        die(f"{failures} order(s) failed; they will be retried on the next run")
    return 0


if __name__ == "__main__":
    sys.exit(main())
