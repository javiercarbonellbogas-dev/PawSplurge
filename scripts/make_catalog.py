#!/usr/bin/env python3
"""Build the A4 catalogue canvases (public and private) as Design .dc.html files.

usage: make_catalog.py public|private <out_root> <urls.json>
"""
import datetime, html, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mode, out, urlfile = sys.argv[1], sys.argv[2], sys.argv[3]
PRIVATE = mode == "private"
U = json.load(open(urlfile))
s = open(os.path.join(ROOT, "products.js")).read()
P = json.loads(s[s.index("window.PS_PRODUCTS = ") + 21:].rstrip().rstrip(";"))
cat_data = json.load(open(os.path.join(ROOT, "data", "cj_catalog.json")))["cats"]
byvid = {}
for ps in cat_data.values():
    for p in ps:
        for v in p["variants"]:
            byvid[v["vid"]] = (v["price"], p["freight_to_es"][0]["price"])
RATE = 0.89
W, H = 794, 1123
CATS = [("play", "Juego", "Juguetes que se mueven, pían y esconden premios: para que jueguen aunque no estés."),
        ("home", "Casa y descanso", "Camas, cuevas y rincones donde dormir la siesta como merecen."),
        ("furniture", "Mobiliario", "Piezas de diseño para gatos y perros que parecen un mueble más de casa."),
        ("walk", "Paseo y viaje", "Para salir juntos: correas, mochilas, botellas y asientos de coche."),
        ("gifts", "Para sus humanos", "Lo que hace más fácil (y más bonita) la vida con ellos.")]
ROSE_TXT = "#8a5a64"
ROSE, INK, MUTED, SOFT = "#b5838d", "#1e1c1c", "#6b6262", "#f7f3ef"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">'
SERIF = "'Cormorant Garamond', Georgia, serif"
SANS = "Inter, system-ui, sans-serif"
e = html.escape


def eur(x):
    return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def numbers(i, p):
    pr, vid = p["price"], p["cj"]["vid"]
    if p["variants"]:
        v = min(p["variants"], key=lambda v: v["price"])
        pr, vid = v["price"], v["vid"]
    cu, fu = byvid[vid]
    prod, ship = cu * RATE, fu * RATE
    charged = pr + 4.90
    vat = charged - charged / 1.21
    fee = charged * 0.015 + 0.25
    return dict(price=pr, prod=prod, ship=ship, vat=vat, fee=fee, profit=charged - vat - fee - prod - ship)


def page(title, body):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0;background:#fff}}
a{{color:{ROSE}}}a:hover{{color:#8f5f69}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""


def brand(size):
    return f'<div style="font-family: {SERIF}; font-weight: 600; font-size: {size}px; letter-spacing: 0.01em; color: {INK}; line-height: 1">Paw<em style="color: {ROSE}; font-style: italic; font-weight: 500">Splurge</em></div>'


def footer(n):
    tag = "Uso interno · Confidencial" if PRIVATE else "Precios con IVA incluido"
    return (f'<div style="position: absolute; left: 48px; right: 48px; bottom: 30px; display: flex; justify-content: space-between; align-items: center; '
            f'font-family: {SANS}; font-size: 12px; color: {MUTED}; border-top: 1px solid #e8e0da; padding-top: 10px">'
            f'<span>PawSplurge · {tag}</span><span>{n:02d}</span></div>')


def cover():
    today = datetime.date.today()
    season = "Invierno 2026 – 2027"
    if PRIVATE:
        eyebrow, sub, line = "Catálogo interno", "Precios de coste, envío y margen", "Confidencial: solo para ti. No lo envíes a clientes."
    else:
        eyebrow, sub, line = "Catálogo", "Pequeños lujos para quienes comparten tu casa", "Cosas bonitas y bien pensadas para cualquier animal de la familia, elegidas una a una."
    cats = "".join(f'<span>{e(c[1])}</span>' for c in CATS)
    body = f"""<div style="width: {W}px; height: {H}px; position: relative; overflow: hidden; background: {SOFT}; font-family: {SANS}; color: {INK}">
<img src="/_blob/{U['hero']}" alt="Perro en un sofá de ratán tejido a mano" style="position: absolute; left: 0; top: 0; width: {W}px; height: 660px; object-fit: cover">
<div style="position: absolute; left: 48px; top: 40px; background: rgba(255,255,255,0.92); padding: 12px 18px">{brand(30)}</div>
<div style="position: absolute; left: 64px; right: 64px; top: 704px; display: flex; flex-direction: column; gap: 16px">
<div style="font-size: 12px; letter-spacing: 0.22em; text-transform: uppercase; color: {'#8f3f4d' if PRIVATE else ROSE_TXT}; font-weight: 600">{eyebrow} · {season}</div>
<h1 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 52px; line-height: 1.05; text-wrap: balance">{e(sub)}</h1>
<p style="margin: 0; font-size: 15px; line-height: 1.6; color: {MUTED}; max-width: 520px">{e(line)}</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px 22px; margin-top: 18px; font-size: 12px; letter-spacing: 0.14em; text-transform: uppercase; color: {INK}">{cats}</div>
</div>
<div style="position: absolute; left: 64px; right: 64px; bottom: 40px; display: flex; justify-content: space-between; font-size: 12px; color: {MUTED}">
<span>pawsplurge.com</span><span>{'Actualizado el ' + today.strftime('%d/%m/%Y') if PRIVATE else 'Envíos a toda Europa · Devoluciones en 14 días'}</span></div>
</div>"""
    return page("Portada", body)


def card(i, p):
    img = U[f"{i:02d}"]
    n = numbers(i, p)
    name, short = p["es"]["name"], p["es"]["short"]
    desde = "desde " if any(v["price"] != p["price"] for v in p["variants"]) else ""
    if not PRIVATE:
        return f"""<div style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
<img src="/_blob/{img}" alt="{e(name)}" style="width: 100%; height: 188px; object-fit: cover; background: {SOFT}; display: block">
<div style="font-size: 13px; font-weight: 600; line-height: 1.3; margin-top: 4px">{e(name)}</div>
<div style="font-size: 12px; color: {MUTED}; line-height: 1.35">{e(short)}</div>
<div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 2px">
<span style="font-family: {SERIF}; font-size: 21px; font-weight: 600">{desde}{eur(n['price'])}</span>
<span style="font-size: 12px; color: {MUTED}">{e(p['days'])} días</span></div>
</div>"""
    rows = [("Precio de venta", eur(n["price"])), ("Envío que paga el cliente", "+ 4,90 €"), ("Producto CJ", "− " + eur(n["prod"])), ("Envío CJ", "− " + eur(n["ship"])),
            ("IVA (precio + envío)", "− " + eur(n["vat"])), ("Comisión Stripe", "− " + eur(n["fee"]))]
    tr = "".join(f'<div style="display: flex; justify-content: space-between"><span style="color: {MUTED}">{a}</span><span>{b}</span></div>' for a, b in rows)
    return f"""<div style="display: flex; flex-direction: column; gap: 5px; min-width: 0">
<img src="/_blob/{img}" alt="{e(name)}" style="width: 100%; height: 110px; object-fit: cover; background: {SOFT}; display: block">
<div style="font-size: 13px; font-weight: 600; line-height: 1.3; margin-top: 3px">{e(name)}</div>
<div style="font-size: 12px; line-height: 16px; display: flex; flex-direction: column">{tr}
<div style="display: flex; justify-content: space-between; border-top: 1px solid #d9cfc8; margin-top: 3px; padding-top: 3px; font-weight: 600"><span>Ganancia</span><span style="color: #2f6b45">{eur(n['profit'])}</span></div></div>
<div style="font-size: 12px; color: {MUTED}">Almacén: {'China' if p['cj']['from'] == 'CN' else ('Alemania' if p['cj']['from'] == 'DE' else p['cj']['from'])} · {e(p['days'])} días</div>
</div>"""


def cat_page(num, cid, cname, intro, items, first, pageno):
    head = (f'<div style="display: flex; flex-direction: column; gap: 6px; margin-bottom: 22px">'
            f'<div style="font-size: 12px; letter-spacing: 0.22em; text-transform: uppercase; color: {ROSE_TXT}; font-weight: 600">{num:02d} · {e(cname)}</div>'
            f'<h2 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 40px; line-height: 1.05">{e(cname)}</h2>'
            f'<p style="margin: 0; font-size: 13px; color: {MUTED}; line-height: 1.5">{e(intro)}</p></div>') if first else (
            f'<div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 22px">'
            f'<h2 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 30px">{e(cname)}</h2>{brand(18)}</div>')
    grid = "".join(card(i, p) for i, p in items)
    body = f"""<div style="width: {W}px; height: {H}px; position: relative; overflow: hidden; background: #fff; font-family: {SANS}; color: {INK}; box-sizing: border-box; padding: 44px 48px 0">
{head}
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: 22px; row-gap: {14 if PRIVATE else 24}px">
{grid}
</div>
{footer(pageno)}
</div>"""
    return page(f"{cname} {'1' if first else '2'}", body)


def back(pageno):
    if PRIVATE:
        sums = []
        for cid, cname, _ in CATS:
            vals = [numbers(i, p)["profit"] for i, p in enumerate(P) if p["cat"] == cid]
            sums.append((cname, min(vals), sum(vals) / len(vals), max(vals)))
        rows = "".join(f'<tr><td style="padding: 9px 0; border-bottom: 1px solid #e8e0da">{e(c)}</td><td style="text-align: right; border-bottom: 1px solid #e8e0da">{eur(a)}</td><td style="text-align: right; border-bottom: 1px solid #e8e0da">{eur(b)}</td><td style="text-align: right; border-bottom: 1px solid #e8e0da">{eur(m)}</td></tr>' for c, a, b, m in sums)
        content = f"""<div style="font-size: 12px; letter-spacing: 0.22em; text-transform: uppercase; color: #8f3f4d; font-weight: 600">Resumen</div>
<h2 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 40px">Cómo se calcula lo que ganas</h2>
<p style="margin: 0; font-size: 14px; line-height: 1.65; color: {INK}">Ganancia por venta = lo que paga el cliente (precio + 4,90 € de envío) − IVA del 21 % − comisión de Stripe (1,5 % + 0,25 €) − lo que cobra CJ (producto + su envío). CJ cobra en dólares; aquí se usa 0,89 € por dólar. Las cifras son de la variante más barata de cada producto.</p>
<table style="width: 100%; border-collapse: collapse; font-size: 14px; margin-top: 8px">
<thead><tr style="text-align: left; color: {MUTED}; font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase"><th style="padding-bottom: 8px; border-bottom: 1px solid {INK}">Sección</th><th style="text-align: right; padding-bottom: 8px; border-bottom: 1px solid {INK}">Mínimo</th><th style="text-align: right; padding-bottom: 8px; border-bottom: 1px solid {INK}">Media</th><th style="text-align: right; padding-bottom: 8px; border-bottom: 1px solid {INK}">Máximo</th></tr></thead>
<tbody>{rows}</tbody></table>
<div style="background: {SOFT}; padding: 20px 22px; font-size: 13px; line-height: 1.6; margin-top: 10px"><b>Todavía no restado:</b> cuota de autónomo e IRPF, devoluciones (normalmente se pierde el envío de CJ) y cambios del dólar. Esto es una orientación, no asesoría fiscal: confírmalo con una gestoría.</div>"""
    else:
        pick = [next(i for i, p in enumerate(P) if p["cat"] == c) for c in ("home", "furniture", "gifts")]
        pick[1] += 1
        strip = "".join(f'<img src="/_blob/{U[f"{i:02d}"]}" alt="{e(P[i]["es"]["name"])}" style="width: 100%; height: 190px; object-fit: cover; display: block">' for i in pick)
        content = f"""<div style="font-size: 12px; letter-spacing: 0.22em; text-transform: uppercase; color: {ROSE_TXT}; font-weight: 600">Cómo comprar</div>
<h2 style="margin: 0; font-family: {SERIF}; font-weight: 500; font-size: 44px; line-height: 1.05">Elegido con mimo, enviado a tu puerta</h2>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 26px 34px; margin-top: 14px; font-size: 14px; line-height: 1.6">
<div><div style="font-weight: 600; margin-bottom: 4px">Envío a toda la UE</div><div style="color: {MUTED}">4,90 € por pedido, con seguimiento. Cada producto indica su plazo de entrega en días hábiles.</div></div>
<div><div style="font-weight: 600; margin-bottom: 4px">Devolución en 14 días</div><div style="color: {MUTED}">Si no os convence, puedes devolverlo en los 14 días siguientes a recibirlo.</div></div>
<div><div style="font-weight: 600; margin-bottom: 4px">Pago seguro</div><div style="color: {MUTED}">Tarjeta, Apple Pay o Google Pay. IVA incluido en todos los precios.</div></div>
<div><div style="font-weight: 600; margin-bottom: 4px">Colores y tallas</div><div style="color: {MUTED}">Cuando aparece «desde», el producto tiene varias opciones. Las verás todas en la web.</div></div>
</div>
<div style="margin-top: 34px; padding-top: 26px; border-top: 1px solid #e8e0da; display: flex; flex-direction: column; gap: 8px; font-size: 15px">
<div style="font-family: {SERIF}; font-size: 28px">pawsplurge.com</div>
<div style="color: {MUTED}">[Tu email de contacto] · [Tu teléfono o WhatsApp]</div></div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-top: 40px">{strip}</div>"""
    body = f"""<div style="width: {W}px; height: {H}px; position: relative; overflow: hidden; background: #fff; font-family: {SANS}; color: {INK}; box-sizing: border-box; padding: 96px 72px 0; display: flex; flex-direction: column; gap: 18px">
{brand(34)}
<div style="height: 40px"></div>
{content}
{footer(pageno)}
</div>"""
    return page("Contraportada", body)


os.makedirs(os.path.join(out, "project"), exist_ok=True)
files = [("Main.dc.html", cover(), "Portada")]
n = 2
for k, (cid, cname, intro) in enumerate(CATS, 1):
    items = [(i, p) for i, p in enumerate(P) if p["cat"] == cid]
    files.append((f"p{n:02d}-{cid}-1.dc.html", cat_page(k, cid, cname, intro, items[:9], True, n), f"{cname} · 1"))
    n += 1
    files.append((f"p{n:02d}-{cid}-2.dc.html", cat_page(k, cid, cname, intro, items[9:], False, n), f"{cname} · 2"))
    n += 1
files.append((f"p{n:02d}-back.dc.html", back(n), "Contraportada"))
boards, order = {}, []
for j, (fn, src, title) in enumerate(files):
    open(os.path.join(out, "project", fn), "w").write(src)
    boards[fn] = {"x": (j % 6) * (W + 80), "y": (j // 6) * (H + 120), "w": W, "h": H, "title": title, "paper": "a4"}
    order.append(fn)
idx = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")},
       "title": "Catálogo interno PawSplurge" if PRIVATE else "Catálogo PawSplurge", "launch": {"view": "canvas"},
       "pages": [], "boards": boards, "order": order, "notes": {}, "designSystems": []}
json.dump(idx, open(os.path.join(out, "project", "canvas.json"), "w"), ensure_ascii=False, indent=1)
print(len(files), "pages")
