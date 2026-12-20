/* PawSplurge storefront: header, footer, i18n, catalogue, search, product page and cart. */
(function () {
  var T = {
    en: { dims: "Dimensions", announce: "14-day returns · Free shipping to all of Europe", nav_all: "Shop all", search: "Search", cart: "Your bag",
      empty_cart: "Your bag is empty.", subtotal: "Subtotal", ship_note: "Free shipping to any EU country. VAT included.",
      checkout: "Checkout", soon: "Checkout opens very soon. Your bag will be saved here.", pay_error: "We couldn\u2019t start the payment. Please try again in a moment or write to us.",
      unavailable: "This product isn't available to buy yet.", add: "Add to bag", added: "Added ♡", new_: "New", sample: "Sample",
      hero_eyebrow: "Furniture & objects for pets", hero_h: "Designed for your home. Loved by them.", hero_p: "Pet furniture and objects in natural materials, chosen one by one to sit beautifully in a well-kept home.", hero_cta: "Discover the collection",
      cats_h: "Shop by category", cats_p: "Pieces that belong in a well-designed home.", all_h: "All products", items: "items", none: "No products match your search.",
      s1: "Tracked shipping", s1b: "Free to any EU country", s2: "14-day returns", s2b: "Easy and free of hassle", s3: "Secure payment", s3b: "Card, Apple Pay, Google Pay", s4: "Picked with care", s4b: "Only pieces we'd have at home",
      d_ship: "Shipping & returns", d_ship_t: "Made to order by our supplier and delivered in {d} business days, with free tracked shipping. You can return it within 14 days.", eta: "Delivery: {d} business days", option: "Option", from: "from", d_vat: "Price", d_vat_t: "VAT included. No surprises at checkout.", big_bag: "Your order is over €150. Because it ships from outside the EU, the carrier may charge you import VAT and a customs fee on delivery.", big_pdp: "Over €150: on delivery the carrier may charge you import VAT and a customs fee.",
      f_about: "PawSplurge is a small online boutique of well-designed things for every animal in the family, and the people who love them.", f_shop: "Shop", f_help: "Help", terms: "Terms of sale", returns: "Returns", privacy: "Privacy", contact: "Contact", qty: "Quantity", back: "Shop",
      thanks_h: "Thank you for your order ♡", thanks_p: "We\u2019ve received your payment. You\u2019ll get a confirmation email shortly, and another one with tracking when your order ships.", legal_h: "Legal information", legal_upd: "Last updated:", legal: "Legal notice" },
    es: { dims: "Medidas", announce: "Devoluciones en 14 días · Envío gratis a toda Europa", nav_all: "Ver todo", search: "Buscar", cart: "Tu cesta",
      empty_cart: "Tu cesta está vacía.", subtotal: "Subtotal", ship_note: "Envío gratis a cualquier país de la UE. IVA incluido.",
      checkout: "Finalizar compra", soon: "El pago se abre muy pronto. Tu cesta se queda guardada aquí.", pay_error: "No hemos podido iniciar el pago. Inténtalo de nuevo en un momento o escríbenos.",
      unavailable: "Este producto aún no se puede comprar.", add: "Añadir a la cesta", added: "Añadido ♡", new_: "Novedad", sample: "Ejemplo",
      hero_eyebrow: "Muebles y objetos para mascotas", hero_h: "Pensado para tu casa. Querido por ellos.", hero_p: "Muebles y objetos para mascotas en materiales naturales, elegidos uno a uno para lucir en una casa cuidada.", hero_cta: "Descubrir la colección",
      cats_h: "Compra por categoría", cats_p: "Piezas que encajan en una casa bien diseñada.", all_h: "Todos los productos", items: "productos", none: "Ningún producto coincide con tu búsqueda.",
      s1: "Envío con seguimiento", s1b: "Gratis a cualquier país de la UE", s2: "Devolución en 14 días", s2b: "Fácil y sin complicaciones", s3: "Pago seguro", s3b: "Tarjeta, Apple Pay, Google Pay", s4: "Elegido con mimo", s4b: "Solo piezas que tendríamos en casa",
      d_ship: "Envío y devoluciones", d_ship_t: "Lo prepara nuestro proveedor y llega en {d} días hábiles, con envío gratis y seguimiento. Puedes devolverlo en 14 días.", eta: "Entrega: {d} días hábiles", option: "Opción", from: "desde", d_vat: "Precio", d_vat_t: "IVA incluido. Sin sorpresas al pagar.", big_bag: "Tu pedido supera los 150 €. Como se envía desde fuera de la UE, la empresa de transporte puede cobrarte el IVA de importación y una tasa de aduanas al entregarlo.", big_pdp: "Más de 150 €: al recibirlo, la empresa de transporte puede cobrarte el IVA de importación y una tasa de aduanas.",
      f_about: "PawSplurge es una pequeña boutique online de cosas bien diseñadas para todos los animales de la casa y las personas que los quieren.", f_shop: "Tienda", f_help: "Ayuda", terms: "Condiciones de venta", returns: "Devoluciones", privacy: "Privacidad", contact: "Contacto", qty: "Cantidad", back: "Tienda",
      thanks_h: "Gracias por tu pedido ♡", thanks_p: "Hemos recibido tu pago. En breve te llegará un email de confirmación y otro con el seguimiento cuando salga tu pedido.", legal_h: "Información legal", legal_upd: "Última actualización:", legal: "Aviso legal" },
    fr: { dims: "Dimensions", announce: "Retours sous 14 jours · Livraison gratuite dans toute l'Europe", nav_all: "Tout voir", search: "Rechercher", cart: "Votre panier",
      empty_cart: "Votre panier est vide.", subtotal: "Sous-total", ship_note: "Livraison gratuite vers tout pays de l'UE. TVA incluse.",
      checkout: "Passer commande", soon: "Le paiement ouvre très bientôt. Votre panier reste enregistré ici.", pay_error: "Nous n'avons pas pu lancer le paiement. Réessayez dans un instant ou écrivez-nous.",
      unavailable: "Ce produit n'est pas encore disponible à l'achat.", add: "Ajouter au panier", added: "Ajouté ♡", new_: "Nouveau", sample: "Exemple",
      hero_eyebrow: "Mobilier et objets pour animaux", hero_h: "Pensé pour votre maison. Aimé par eux.", hero_p: "Du mobilier et des objets pour animaux en matériaux naturels, choisis un à un pour s'intégrer joliment à une maison soignée.", hero_cta: "Découvrir la collection",
      cats_h: "Acheter par catégorie", cats_p: "Des pièces à leur place dans une maison bien pensée.", all_h: "Tous les produits", items: "produits", none: "Aucun produit ne correspond à votre recherche.",
      s1: "Livraison suivie", s1b: "Gratuite vers tout pays de l'UE", s2: "Retours sous 14 jours", s2b: "Simples et sans tracas", s3: "Paiement sécurisé", s3b: "Carte, Apple Pay, Google Pay", s4: "Choisi avec soin", s4b: "Seulement des pièces que nous aurions chez nous",
      d_ship: "Livraison et retours", d_ship_t: "Préparé par notre fournisseur et livré en {d} jours ouvrés, avec livraison suivie gratuite. Vous pouvez le retourner sous 14 jours.", eta: "Livraison : {d} jours ouvrés", option: "Option", from: "à partir de", d_vat: "Prix", d_vat_t: "TVA incluse. Aucune surprise au paiement.", big_bag: "Votre commande dépasse 150 €. Comme elle est expédiée depuis l'extérieur de l'UE, le transporteur peut vous facturer la TVA à l'importation et des frais de douane à la livraison.", big_pdp: "Plus de 150 € : à la livraison, le transporteur peut vous facturer la TVA à l'importation et des frais de douane.",
      f_about: "PawSplurge est une petite boutique en ligne d'objets bien pensés pour tous les animaux de la famille, et pour ceux qui les aiment.", f_shop: "Boutique", f_help: "Aide", terms: "Conditions de vente", returns: "Retours", privacy: "Confidentialité", contact: "Contact", qty: "Quantité", back: "Boutique",
      thanks_h: "Merci pour votre commande ♡", thanks_p: "Nous avons bien reçu votre paiement. Vous recevrez bientôt un e-mail de confirmation, puis un autre avec le suivi à l'expédition.", legal_h: "Informations légales", legal_upd: "Dernière mise à jour :", legal: "Mentions légales" },
    de: { dims: "Maße", announce: "14 Tage Rückgabe · Kostenloser Versand in ganz Europa", nav_all: "Alle ansehen", search: "Suchen", cart: "Ihr Warenkorb",
      empty_cart: "Ihr Warenkorb ist leer.", subtotal: "Zwischensumme", ship_note: "Kostenloser Versand in jedes EU-Land. Inkl. MwSt.",
      checkout: "Zur Kasse", soon: "Die Kasse öffnet in Kürze. Ihr Warenkorb bleibt hier gespeichert.", pay_error: "Die Zahlung konnte nicht gestartet werden. Bitte versuchen Sie es gleich noch einmal oder schreiben Sie uns.",
      unavailable: "Dieses Produkt ist noch nicht erhältlich.", add: "In den Warenkorb", added: "Hinzugefügt ♡", new_: "Neu", sample: "Beispiel",
      hero_eyebrow: "Möbel und Objekte für Haustiere", hero_h: "Für Ihr Zuhause gemacht. Von ihnen geliebt.", hero_p: "Haustiermöbel und Objekte aus natürlichen Materialien, einzeln ausgewählt, damit sie in einem gepflegten Zuhause schön aussehen.", hero_cta: "Kollektion entdecken",
      cats_h: "Nach Kategorie einkaufen", cats_p: "Stücke, die in ein gut eingerichtetes Zuhause passen.", all_h: "Alle Produkte", items: "Produkte", none: "Keine Produkte passen zu Ihrer Suche.",
      s1: "Sendungsverfolgung", s1b: "Kostenlos in jedes EU-Land", s2: "14 Tage Rückgabe", s2b: "Einfach und unkompliziert", s3: "Sichere Zahlung", s3b: "Karte, Apple Pay, Google Pay", s4: "Sorgfältig ausgewählt", s4b: "Nur Stücke, die wir selbst zu Hause hätten",
      d_ship: "Versand und Rückgabe", d_ship_t: "Von unserem Lieferanten vorbereitet und in {d} Werktagen kostenlos mit Sendungsverfolgung geliefert. Rückgabe innerhalb von 14 Tagen möglich.", eta: "Lieferung: {d} Werktage", option: "Option", from: "ab", d_vat: "Preis", d_vat_t: "Inkl. MwSt. Keine Überraschungen an der Kasse.", big_bag: "Ihre Bestellung liegt über 150 €. Da sie von außerhalb der EU versendet wird, kann der Zusteller bei der Lieferung Einfuhrumsatzsteuer und eine Zollgebühr verlangen.", big_pdp: "Über 150 €: Bei der Lieferung kann der Zusteller Einfuhrumsatzsteuer und eine Zollgebühr verlangen.",
      f_about: "PawSplurge ist eine kleine Online-Boutique mit gut gestalteten Dingen für alle Tiere der Familie und die Menschen, die sie lieben.", f_shop: "Shop", f_help: "Hilfe", terms: "AGB", returns: "Rückgabe", privacy: "Datenschutz", contact: "Kontakt", qty: "Menge", back: "Shop",
      thanks_h: "Danke für Ihre Bestellung ♡", thanks_p: "Wir haben Ihre Zahlung erhalten. Sie bekommen in Kürze eine Bestätigung per E-Mail und eine weitere mit der Sendungsverfolgung, sobald Ihre Bestellung versandt wird.", legal_h: "Rechtliche Informationen", legal_upd: "Zuletzt aktualisiert:", legal: "Impressum" },
    it: { dims: "Misure", announce: "Reso entro 14 giorni · Spedizione gratuita in tutta Europa", nav_all: "Vedi tutto", search: "Cerca", cart: "Il tuo carrello",
      empty_cart: "Il tuo carrello è vuoto.", subtotal: "Subtotale", ship_note: "Spedizione gratuita in qualsiasi paese UE. IVA inclusa.",
      checkout: "Vai al pagamento", soon: "Il pagamento apre molto presto. Il carrello resta salvato qui.", pay_error: "Non siamo riusciti ad avviare il pagamento. Riprova tra un momento o scrivici.",
      unavailable: "Questo prodotto non è ancora acquistabile.", add: "Aggiungi al carrello", added: "Aggiunto ♡", new_: "Novità", sample: "Esempio",
      hero_eyebrow: "Arredi e oggetti per animali", hero_h: "Pensato per la tua casa. Amato da loro.", hero_p: "Arredi e oggetti per animali in materiali naturali, scelti uno a uno per stare bene in una casa curata.", hero_cta: "Scopri la collezione",
      cats_h: "Acquista per categoria", cats_p: "Pezzi che stanno bene in una casa ben arredata.", all_h: "Tutti i prodotti", items: "prodotti", none: "Nessun prodotto corrisponde alla ricerca.",
      s1: "Spedizione tracciata", s1b: "Gratuita in qualsiasi paese UE", s2: "Reso entro 14 giorni", s2b: "Facile e senza complicazioni", s3: "Pagamento sicuro", s3b: "Carta, Apple Pay, Google Pay", s4: "Scelto con cura", s4b: "Solo pezzi che terremmo in casa",
      d_ship: "Spedizione e resi", d_ship_t: "Preparato dal nostro fornitore e consegnato in {d} giorni lavorativi, con spedizione tracciata gratuita. Puoi restituirlo entro 14 giorni.", eta: "Consegna: {d} giorni lavorativi", option: "Opzione", from: "da", d_vat: "Prezzo", d_vat_t: "IVA inclusa. Nessuna sorpresa al pagamento.", big_bag: "Il tuo ordine supera i 150 €. Poiché viene spedito da fuori UE, il corriere può addebitarti l'IVA all'importazione e una tassa doganale alla consegna.", big_pdp: "Oltre 150 €: alla consegna il corriere può addebitarti l'IVA all'importazione e una tassa doganale.",
      f_about: "PawSplurge è una piccola boutique online di oggetti ben pensati per tutti gli animali di famiglia e per le persone che li amano.", f_shop: "Negozio", f_help: "Aiuto", terms: "Condizioni di vendita", returns: "Resi", privacy: "Privacy", contact: "Contatti", qty: "Quantità", back: "Negozio",
      thanks_h: "Grazie per il tuo ordine ♡", thanks_p: "Abbiamo ricevuto il pagamento. A breve riceverai un'email di conferma e un'altra con il tracciamento quando l'ordine verrà spedito.", legal_h: "Informazioni legali", legal_upd: "Ultimo aggiornamento:", legal: "Note legali" }
  };
  var ICON = {
    play: '<svg viewBox="0 0 64 64"><path d="M14 50c10-4 18-14 22-28M36 22c2-8 8-12 14-12-1 8-6 14-14 12zM36 22c-6-3-12-1-15 4 6 3 12 1 15-4z"/></svg>',
    home: '<svg viewBox="0 0 64 64"><path d="M10 40h44v8H10zM14 40c0-10 8-16 18-16s18 6 18 16M18 48v6M46 48v6"/></svg>',
    furniture: '<svg viewBox="0 0 64 64"><path d="M14 14h36M14 30h36M14 46h36M18 14v40M46 14v40"/></svg>',
    walk: '<svg viewBox="0 0 64 64"><rect x="24" y="10" width="16" height="40" rx="6"/><path d="M24 50c0 4 16 4 16 0M28 18h8"/></svg>',
    gifts: '<svg viewBox="0 0 64 64"><rect x="12" y="26" width="40" height="28"/><path d="M8 18h48v8H8zM32 18v36M32 18c-6-10-16-6-10 0M32 18c6-10 16-6 10 0"/></svg>'
  };
  var LANGS = ["en", "es", "fr", "de", "it"], LOCALE = { en: "en-IE", es: "es-ES", fr: "fr-FR", de: "de-DE", it: "it-IT" };
  var L = "en";
  try {
    var saved = localStorage.getItem("ps_lang");
    var nav = (navigator.languages || [navigator.language || "en"]).map(function (x) { return String(x).slice(0, 2).toLowerCase(); });
    L = LANGS.indexOf(saved) > -1 ? saved : (nav.filter(function (x) { return LANGS.indexOf(x) > -1; })[0] || "en");
  } catch (e) {}
  var t = function (k) { return (T[L] && T[L][k]) || T.en[k] || k; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var eur = function (n) { return new Intl.NumberFormat(LOCALE[L], { style: "currency", currency: "EUR" }).format(n); };
  var byId = function (id) { return PS_PRODUCTS.filter(function (p) { return p.id === id; })[0]; };
  PS_CATS = PS_CATS.filter(function (c) { return PS_PRODUCTS.some(function (p) { return p.cat === c.id; }); });
  var catName = function (id) { var c = PS_CATS.filter(function (c) { return c.id === id; })[0]; return c ? c[L] : ""; };
  var pic = function (p, i) {
    var src = p.images && p.images[i || 0];
    return src ? '<img class="img" src="' + esc(src) + '" alt="' + esc(p[L].name) + '" loading="lazy">' : '<div class="ph">' + ICON[p.cat] + '</div>';
  };

  /* cart (per-browser, localStorage) */
  var cart = [];
  try { cart = JSON.parse(localStorage.getItem("ps_cart") || "[]"); } catch (e) {}
  function saveCart() { try { localStorage.setItem("ps_cart", JSON.stringify(cart)); } catch (e) {} renderCart(); }
  var variantOf = function (p, vid) { return (p.variants || []).filter(function (v) { return v.vid === vid; })[0]; };
  var priceOf = function (p, vid) { var v = variantOf(p, vid); return v ? v.price : p.price; };
  var hasRange = function (p) { return (p.variants || []).some(function (v) { return v.price !== p.price; }); };
  function addToCart(id, q, vid) {
    var line = cart.filter(function (l) { return l.id === id && (l.v || "") === (vid || ""); })[0];
    if (line) line.q += q; else cart.push({ id: id, q: q, v: vid || "" });
    saveCart(); openCart(true);
  }
  function openCart(on) { document.body.classList.toggle("open", on); }

  function header() {
    var cats = PS_CATS.map(function (c) { return '<a href="index.html?cat=' + c.id + '#shop">' + esc(c[L]) + '</a>'; }).join("");
    return '<div class="announce">' + t("announce") + '</div>' +
      '<header class="hdr"><div class="wrap top">' +
      '<div class="left"><form class="search" action="index.html" role="search"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="#1e1c1c" stroke-width="1.5"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input name="q" placeholder="' + t("search") + '" aria-label="' + t("search") + '"></form></div>' +
      '<a class="brand" href="index.html"><span>Paw<em>Splurge</em></span><svg class="paw" viewBox="0 0 100 100" aria-hidden="true"><ellipse cx="22" cy="40" rx="10" ry="13"/><ellipse cx="40" cy="22" rx="10" ry="13"/><ellipse cx="60" cy="22" rx="10" ry="13"/><ellipse cx="78" cy="40" rx="10" ry="13"/><path d="M50 46c-14 0-28 18-28 32 0 10 8 14 15 12 6-2 9-4 13-4s7 2 13 4c7 2 15-2 15-12 0-14-14-32-28-32z"/></svg></a>' +
      '<div class="tools"><select class="lang" id="lang" aria-label="Language">' + LANGS.map(function (x) { return '<option value="' + x + '"' + (x === L ? " selected" : "") + '>' + x.toUpperCase() + '</option>'; }).join("") + '</select>' +
      '<button class="icon" id="bag" type="button" aria-label="' + t("cart") + '"><svg viewBox="0 0 24 24"><path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/></svg><span class="count" id="count" hidden></span></button></div>' +
      '</div><div class="navrow"><div class="wrap"><nav class="nav" aria-label="Categories"><a href="index.html#shop">' + t("nav_all") + '</a>' + cats + '</nav></div></div></header>';
  }
  function footer() {
    return '<footer class="site-foot"><div class="wrap"><div class="cols">' +
      '<div><div class="brand" style="font-size:24px"><span>Paw<em>Splurge</em></span><svg class="paw" viewBox="0 0 100 100" aria-hidden="true"><ellipse cx="22" cy="40" rx="10" ry="13"/><ellipse cx="40" cy="22" rx="10" ry="13"/><ellipse cx="60" cy="22" rx="10" ry="13"/><ellipse cx="78" cy="40" rx="10" ry="13"/><path d="M50 46c-14 0-28 18-28 32 0 10 8 14 15 12 6-2 9-4 13-4s7 2 13 4c7 2 15-2 15-12 0-14-14-32-28-32z"/></svg></div><p style="max-width:360px">' + t("f_about") + '</p></div>' +
      '<div><h5>' + t("f_shop") + '</h5>' + PS_CATS.map(function (c) { return '<a href="index.html?cat=' + c.id + '#shop">' + esc(c[L]) + '</a>'; }).join("") + '</div>' +
      '<div><h5>' + t("f_help") + '</h5><a href="legal.html#notice">' + t("legal") + '</a><a href="legal.html#terms">' + t("terms") + '</a><a href="legal.html#returns">' + t("returns") + '</a><a href="legal.html#privacy">' + t("privacy") + '</a><a href="mailto:info@pawsplurge.com">' + t("contact") + '</a></div>' +
      '</div>© ' + new Date().getFullYear() + ' PawSplurge</div></footer>' +
      '<div class="veil" id="veil"></div><aside class="drawer" aria-label="' + t("cart") + '"><header><h2>' + t("cart") + '</h2><button class="icon" id="close" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header><div class="lines" id="lines"></div><footer id="cartfoot"></footer></aside>';
  }
  var BIG = 150; // EU IOSS limit: above this the carrier may charge import VAT on delivery
  function renderCart() {
    var n = cart.reduce(function (a, l) { return a + l.q; }, 0), c = document.getElementById("count");
    if (c) { c.textContent = n; c.hidden = !n; }
    var lines = document.getElementById("lines"), foot = document.getElementById("cartfoot");
    if (!lines) return;
    cart = cart.filter(function (l) { return byId(l.id); });
    if (!cart.length) { lines.innerHTML = '<p class="empty">' + t("empty_cart") + '</p>'; foot.innerHTML = ""; return; }
    var sub = 0;
    lines.innerHTML = cart.map(function (l, i) {
      var p = byId(l.id), pr = priceOf(p, l.v), v = variantOf(p, l.v); sub += pr * l.q;
      return '<div class="line"><div class="box">' + pic(p) + '</div><div><h4>' + esc(p[L].name) + '</h4><small>' + (v ? esc(v[L]) + ' · ' : '') + t("qty") + ': ' + l.q + '</small><br><button class="rm" data-i="' + i + '">✕</button></div><div>' + eur(pr * l.q) + '</div></div>';
    }).join("");
    foot.innerHTML = '<div class="total"><span>' + t("subtotal") + '</span><span>' + eur(sub) + '</span></div><p class="note">' + t("ship_note") + '</p>' +
      (sub > BIG ? '<p class="note big">' + t("big_bag") + '</p>' : '') +
      (window.PS_CHECKOUT_URL
        ? '<p class="note" id="payerr" hidden></p><button class="btn" id="pay" type="button">' + t("checkout") + '</button>'
        : '<p class="note">' + t("soon") + '</p><span class="btn" style="opacity:.35">' + t("checkout") + '</span>');
    if (window.PS_CHECKOUT_URL) document.getElementById("pay").onclick = checkout;
    lines.querySelectorAll(".rm").forEach(function (b) { b.onclick = function () { cart.splice(+b.dataset.i, 1); saveCart(); }; });
  }

  function checkout() {
    var b = document.getElementById("pay"), err = document.getElementById("payerr");
    b.disabled = true; b.style.opacity = ".5"; err.hidden = true;
    fetch(window.PS_CHECKOUT_URL, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lang: L, items: cart.map(function (l) { return { id: l.id, v: l.v, q: l.q }; }) }) })
      .then(function (r) { return r.json().then(function (d) { if (!r.ok || !d.url) throw d; return d; }); })
      .then(function (d) { location.href = d.url; })
      .catch(function () { err.textContent = t("pay_error"); err.hidden = false; b.disabled = false; b.style.opacity = ""; });
  }

  function sizeOf(p, vid) {
    var v = vid ? variantOf(p, vid) : null;
    var s = (v && v.size) || p.size;
    return s ? (typeof s === "string" ? s : (s[L] || s.en)) : "";
  }
  function card(p) {
    return '<a class="prod" href="product.html?id=' + p.id + '"><div class="box">' + pic(p) + (p.isNew ? '<span class="badge">' + t("new_") + '</span>' : '') + '</div>' +
      '<h3>' + esc(p[L].name) + '</h3><div class="meta">' + esc(p[L].short) + (p.sample ? ' · ' + t("sample") : '') + '</div><div class="price">' + (hasRange(p) ? t("from") + ' ' : '') + eur(p.price) + '</div></a>';
  }

  function homePage(root) {
    var qs = new URLSearchParams(location.search), q = (qs.get("q") || "").toLowerCase().trim(), cat = qs.get("cat") || "";
    var list = PS_PRODUCTS.filter(function (p) {
      var hay = (p.en.name + " " + p.es.name + " " + p.en.short + " " + p.es.short).toLowerCase();
      return (!cat || p.cat === cat) && (!q || hay.indexOf(q) > -1);
    });
    var hero = PS_PRODUCTS.filter(function (p) { return p.hero; })[0] || PS_PRODUCTS.filter(function (p) { return p.isNew; })[0] || PS_PRODUCTS[0];
    root.innerHTML =
      '<section class="hero"><div class="txt"><div class="eyebrow">' + t("hero_eyebrow") + '</div><h1>' + t("hero_h") + '</h1><p>' + t("hero_p") + '</p><div><a class="btn" href="#shop">' + t("hero_cta") + '</a></div></div><div class="pic">' + pic(hero) + '</div></section>' +
      '<div class="strip"><div><b>' + t("s1") + '</b>' + t("s1b") + '</div><div><b>' + t("s2") + '</b>' + t("s2b") + '</div><div><b>' + t("s3") + '</b>' + t("s3b") + '</div><div><b>' + t("s4") + '</b>' + t("s4b") + '</div></div>' +
      '<section class="sec wrap"><h2>' + t("cats_h") + '</h2><p class="sub">' + t("cats_p") + '</p><div class="cats">' +
      PS_CATS.map(function (c) { var p = PS_PRODUCTS.filter(function (x) { return x.cat === c.id; })[0]; return '<a class="cat" href="index.html?cat=' + c.id + '#shop"><div class="box">' + (p ? pic(p) : '<div class="ph"></div>') + '</div><span>' + esc(c[L]) + '</span></a>'; }).join("") +
      '</div></section>' +
      '<section class="sec wrap" id="shop" style="padding-top:10px"><h2>' + (cat ? esc(catName(cat)) : t("all_h")) + '</h2><p class="sub">' + list.length + ' ' + t("items") + '</p>' +
      '<div class="bar"><div class="chips"><a class="chip' + (!cat ? ' on' : '') + '" href="index.html' + (q ? '?q=' + encodeURIComponent(q) : '') + '#shop">' + t("nav_all") + '</a>' +
      PS_CATS.map(function (c) { return '<a class="chip' + (cat === c.id ? ' on' : '') + '" href="index.html?cat=' + c.id + '#shop">' + esc(c[L]) + '</a>'; }).join("") + '</div><span>' + (q ? '“' + esc(q) + '”' : '') + '</span></div>' +
      (list.length ? '<div class="grid">' + list.map(card).join("") + '</div>' : '<p class="empty">' + t("none") + '</p>') + '</section>';
    var input = document.querySelector(".search input"); if (input && q) input.value = qs.get("q");
  }

  function productPage(root) {
    var p = byId(new URLSearchParams(location.search).get("id")) || PS_PRODUCTS[0], d = p[L];
    document.title = d.name + " · PawSplurge";
    var imgs = p.images && p.images.length ? p.images : [null, null, null];
    root.innerHTML = '<div class="wrap"><div class="pdp"><div class="gallery"><div class="thumbs">' +
      imgs.map(function (_, i) { return '<button type="button" class="' + (i ? '' : 'on') + '" data-i="' + i + '">' + pic(p, i) + '</button>'; }).join("") +
      '</div><div class="main" id="main">' + pic(p, 0) + '</div></div>' +
      '<div><div class="crumbs"><a href="index.html#shop">' + t("back") + '</a> / <a href="index.html?cat=' + p.cat + '#shop">' + esc(catName(p.cat)) + '</a></div>' +
      '<h1>' + esc(d.name) + '</h1><div class="price" id="price">' + eur(p.price) + '</div><p class="note big" id="bignote"' + (priceOf(p, p.variants && p.variants[0] && p.variants[0].vid) > BIG ? '' : ' hidden') + '>' + t("big_pdp") + '</p><p class="desc">' + esc(d.desc) + '</p>' +
      (p.variants && p.variants.length ? '<div class="opts"><label for="opt">' + t("option") + '</label><select id="opt">' + p.variants.map(function (v) { return '<option value="' + esc(v.vid) + '">' + esc(v[L]) + (hasRange(p) ? ' — ' + eur(v.price) : '') + '</option>'; }).join("") + '</select></div>' : '') +
      '<p class="eta dims" id="dims"' + (sizeOf(p, p.variants && p.variants[0] && p.variants[0].vid) ? '' : ' hidden') + '><b>' + t("dims") + ':</b> <span>' + esc(sizeOf(p, p.variants && p.variants[0] && p.variants[0].vid)) + '</span></p>' +
      (p.days ? '<p class="eta">' + t("eta").replace("{d}", p.days) + '</p>' : '') +
      (p.sample ? '<p class="note" style="color:var(--rose)">' + t("sample") + '</p>' : '') +
      '<div><span class="qty"><button type="button" id="minus">−</button><input id="q" value="1" inputmode="numeric" aria-label="' + t("qty") + '"><button type="button" id="plus">+</button></span><button class="btn add" id="add" type="button">' + t("add") + '</button></div>' +
      '<div class="details"><details open><summary>' + t("d_ship") + '</summary><p>' + t("d_ship_t").replace("{d}", p.days || "7–20") + '</p></details><details><summary>' + t("d_vat") + '</summary><p>' + t("d_vat_t") + '</p></details></div>' +
      '</div></div></div>';
    var qi = document.getElementById("q");
    document.getElementById("minus").onclick = function () { qi.value = Math.max(1, (+qi.value || 1) - 1); };
    document.getElementById("plus").onclick = function () { qi.value = Math.min(10, (+qi.value || 1) + 1); };
    var opt = document.getElementById("opt");
    var showVariant = function () {
      var v = variantOf(p, opt.value);
      document.getElementById("price").textContent = eur(priceOf(p, opt.value));
      document.getElementById("bignote").hidden = !(priceOf(p, opt.value) > BIG);
      var dz = sizeOf(p, opt.value), de = document.getElementById("dims");
      de.hidden = !dz; de.querySelector("span").textContent = dz;
      if (v && v.image) {
        document.getElementById("main").innerHTML = '<img class="img" src="' + esc(v.image) + '" alt="' + esc(d.name + " · " + v[L]) + '">';
        root.querySelectorAll(".thumbs button").forEach(function (x) { x.classList.remove("on"); });
      }
    };
    if (opt) opt.onchange = showVariant;
    document.getElementById("add").onclick = function () { addToCart(p.id, Math.max(1, Math.min(10, +qi.value || 1)), opt ? opt.value : ""); this.textContent = t("added"); };
    root.querySelectorAll(".thumbs button").forEach(function (b) { b.onclick = function () {
      root.querySelectorAll(".thumbs button").forEach(function (x) { x.classList.remove("on"); }); b.classList.add("on");
      document.getElementById("main").innerHTML = pic(p, +b.dataset.i); }; });
  }

  function thanksPage(root) {
    cart = []; saveCart();
    document.title = t("thanks_h") + " · PawSplurge";
    root.innerHTML = '<section class="sec wrap" style="text-align:center;padding:90px 0 110px"><div class="eyebrow">PawSplurge</div><h1 style="margin:10px 0 14px">' + t("thanks_h") + '</h1><p class="sub" style="max-width:520px;margin:0 auto 26px">' + t("thanks_p") + '</p><a class="btn" href="index.html#shop">' + t("back") + '</a></section>';
  }

  function legalPage(root) {
    var Lg = window.PS_LEGAL, B = Lg.business;
    var fill = function (s) { return esc(s).replace(/\{(\w+)\}/g, function (_, k) { return esc(B[k] || ""); }); };
    document.title = t("legal_h") + " · PawSplurge";
    root.innerHTML = '<div class="wrap legal"><h1>' + t("legal_h") + '</h1><nav class="chips">' + Lg.sections.map(function (s) { return '<a class="chip" href="#' + s.id + '">' + esc((s[L] || s.en).h) + '</a>'; }).join("") + '</nav>' +
      Lg.sections.map(function (s) { return '<section id="' + s.id + '"><h2>' + esc((s[L] || s.en).h) + '</h2>' + (s[L] || s.en).p.map(function (p) { return '<p>' + fill(p) + '</p>'; }).join("") + '</section>'; }).join("") +
      '<p class="note">' + t("legal_upd") + ' ' + esc(Lg.updated) + '</p></div>';
    if (location.hash) { var el = document.getElementById(location.hash.slice(1)); if (el) el.scrollIntoView(); }
  }

  function boot() {
    document.documentElement.lang = L;
    document.getElementById("top").innerHTML = header();
    document.getElementById("bottom").innerHTML = footer();
    var root = document.getElementById("page");
    if (root.dataset.page === "product") productPage(root); else if (root.dataset.page === "thanks") thanksPage(root); else if (root.dataset.page === "legal") legalPage(root); else homePage(root);
    document.getElementById("lang").onchange = function () { L = this.value; try { localStorage.setItem("ps_lang", L); } catch (e) {} boot(); };
    document.getElementById("bag").onclick = function () { openCart(true); };
    document.getElementById("close").onclick = document.getElementById("veil").onclick = function () { openCart(false); };
    renderCart();
  }
  boot();
})();
