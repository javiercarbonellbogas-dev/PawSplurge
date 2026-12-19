// PawSplurge checkout: a Cloudflare Worker that turns the shopping bag into one Stripe Checkout session.
// Prices and CJ ids come from https://pawsplurge.com/checkout.json (built by scripts/make_products.py),
// never from the browser. scripts/fulfill.py later reads the paid sessions and sends them to CJ.
//
// Settings in Cloudflare (Workers > pawsplurge-checkout > Settings > Variables and secrets):
//   STRIPE_SECRET_KEY  secret   sk_live_... (or sk_test_... to try it)
//   SITE_URL           text     https://pawsplurge.com   (optional, this is the default)

const SHIPPING_CENTS = 0; // free shipping, built into product prices
const EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE"];

function form(obj, prefix, out = []) {
  for (const [k, v] of Object.entries(obj)) {
    if (v === undefined || v === null || v === "") continue;
    const key = prefix ? `${prefix}[${k}]` : k;
    if (typeof v === "object") form(v, key, out);
    else out.push(encodeURIComponent(key) + "=" + encodeURIComponent(v));
  }
  return out.join("&");
}

function cors(origin, site) {
  const ok = origin === site || origin === site.replace("://", "://www.");
  return {
    "Access-Control-Allow-Origin": ok ? origin : site,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin",
  };
}

function json(body, status, headers) {
  return new Response(JSON.stringify(body), { status, headers: { ...headers, "Content-Type": "application/json", "Cache-Control": "no-store" } });
}

export default {
  async fetch(request, env) {
    const site = (env.SITE_URL || "https://pawsplurge.com").replace(/\/$/, "");
    const headers = cors(request.headers.get("Origin") || "", site);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers });
    if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405, headers);
    if (!env.STRIPE_SECRET_KEY) return json({ error: "checkout_not_configured" }, 503, headers);

    let body;
    try { body = await request.json(); } catch { return json({ error: "bad_request" }, 400, headers); }
    const lang = ["es", "fr", "de", "it"].includes(body.lang) ? body.lang : "en";
    const items = Array.isArray(body.items) ? body.items.slice(0, 20) : [];

    const catRes = await fetch(site + "/checkout.json", { cf: { cacheTtl: 300, cacheEverything: true } });
    if (!catRes.ok) return json({ error: "catalogue_unavailable" }, 502, headers);
    const catalogue = await catRes.json();

    const line_items = [];
    for (const it of items) {
      const p = catalogue[String(it.id || "")];
      if (!p) continue;
      const vids = Object.keys(p.variants);
      const vid = p.single ? vids[0] : String(it.v || "");
      const v = p.variants[vid];
      if (!v) continue;
      const q = Math.max(1, Math.min(10, parseInt(it.q, 10) || 1));
      const name = (p[lang] || p.en) + (p.single ? "" : " · " + (v[lang] || v.en));
      line_items.push({
        quantity: q,
        price_data: {
          currency: "eur",
          unit_amount: Math.round(v.price * 100),
          tax_behavior: "inclusive",
          product_data: {
            name: name.slice(0, 250),
            images: p.image ? { 0: site + "/" + p.image } : undefined,
            metadata: { product: String(it.id), cj_vid: vid, cj_from: p.from, cj_logistic: p.logistic },
          },
        },
      });
    }
    if (!line_items.length) return json({ error: "empty_bag" }, 400, headers);

    const params = {
      mode: "payment",
      locale: lang,
      line_items: Object.fromEntries(line_items.map((l, i) => [i, l])),
      shipping_address_collection: { allowed_countries: Object.fromEntries(EU.map((c, i) => [i, c])) },
      shipping_options: { 0: { shipping_rate_data: {
        type: "fixed_amount", tax_behavior: "inclusive",
        display_name: { en: "Free tracked shipping", es: "Envío gratis con seguimiento", fr: "Livraison suivie gratuite", de: "Kostenloser Versand mit Sendungsverfolgung", it: "Spedizione tracciata gratuita" }[lang],
        fixed_amount: { amount: SHIPPING_CENTS, currency: "eur" },
      } } },
      phone_number_collection: { enabled: "true" },
      success_url: site + "/thanks.html?session_id={CHECKOUT_SESSION_ID}",
      cancel_url: site + "/index.html?cancelled=1",
      metadata: { store: "pawsplurge" },
    };

    const r = await fetch("https://api.stripe.com/v1/checkout/sessions", {
      method: "POST",
      headers: { Authorization: "Bearer " + env.STRIPE_SECRET_KEY, "Content-Type": "application/x-www-form-urlencoded" },
      body: form(params),
    });
    const data = await r.json();
    if (!r.ok) { console.log("stripe error", data.error && data.error.message); return json({ error: "payment_unavailable" }, 502, headers); }
    return json({ url: data.url }, 200, headers);
  },
};
