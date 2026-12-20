#!/usr/bin/env python3
"""Build products.js from data/cj_catalog.json (CJ data) and data/store_copy.py (texts).

Price (VAT included) = (CJ variant price + CJ shipping to Spain) in EUR x margin, rounded up to .90.
Only variants priced within 15% of the default one are offered, so the CJ shipping quote still holds.
"""
import json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
from store_copy import COPY  # noqa: E402
from store_copy_i18n import I18N, VARIANT_WORDS, CATS as CAT_I18N  # noqa: E402
LANGS = ("fr", "de", "it")


def vlabel(en, i):
    out = en
    for w in sorted(VARIANT_WORDS, key=len, reverse=True):
        if w in out:
            out = out.replace(w, "\x00%d\x00" % list(VARIANT_WORDS).index(w))
    import re as _re
    return _re.sub(r"\x00(\d+)\x00", lambda m: VARIANT_WORDS[list(VARIANT_WORDS)[int(m.group(1))]][i], out)


USD_EUR = 0.90          # conservative (Dec 2026 ~0.88-0.89)
CATS = ["play", "home", "furniture", "walk", "gifts"]
ES = {"gray": "gris", "grey": "gris", "dark": "oscuro", "light": "claro", "pink": "rosa", "blue": "azul",
      "green": "verde", "black": "negro", "white": "blanco", "red": "rojo", "orange": "naranja", "yellow": "amarillo",
      "purple": "morado", "brown": "marrón", "beige": "beige", "khaki": "caqui", "coffee": "café", "rose": "rosa",
      "sky": "cielo", "olive": "oliva", "mint": "menta", "wood": "madera", "color": "", "style": "modelo",
      "orange blue": "naranja y azul", "yellow green": "amarillo y verde", "picture": "foto", "set": "set"}


def margin(cost):
    if cost < 10:
        return 2.6
    if cost < 25:
        return 2.1
    if cost < 60:
        return 1.8
    return 1.6


def price_of(cost_eur):
    p = max(12.9, cost_eur * margin(cost_eur))
    # Free shipping: about €5 per item is built into the price instead of a €4.90 charge per order.
    return math.ceil(p + 0.1) - 0.10 + 5


# Real measurements (from CJ size charts and product photos). A string is used as is in every
# language (decimal point becomes a comma outside English); a dict gives one text per language.
# "v" maps a variant-label substring to its own measurement.
def _w(en, es, fr, de, it):
    return {"en": en, "es": es, "fr": fr, "de": de, "it": it}


DIMS = {
    "125952": {"all": "50 × 50 × 23 / 60 × 60 × 27 cm", "v": {"60x60x27": "60 × 60 × 27 cm", "50x50x23": "50 × 50 × 23 cm"}},
    "613300": "Ø 15.5 × 5.8 cm · 700 ml",
    "908416": {"all": "Ø 40 / 50 / 60 cm", "v": {"40cm": "Ø 40 cm", "50cm": "Ø 50 cm", "60cm": "Ø 60 cm"}},
    "46A51E": _w("126 cm long · bed 55 cm wide · 27 cm high", "126 cm de largo · cama de 55 cm de ancho · 27 cm de alto",
                 "126 cm de long · lit de 55 cm de large · 27 cm de haut", "126 cm lang · Bett 55 cm breit · 27 cm hoch",
                 "126 cm di lunghezza · letto largo 55 cm · alto 27 cm"),
    "257089": {"all": "68 × 52 × 40 / 82 × 63 × 41 / 114 × 88 × 52 cm",
               "v": {"White-S": "68 × 52 × 40 cm", "White-M": "82 × 63 × 41 cm", "White-L": "114 × 88 × 52 cm"}},
    "368960": {"all": "45 × 30 → 80 × 60 cm", "v": {"-S": "45 × 30 × 6 cm", "-M": "55 × 40 × 7 cm", "-L": "65 × 50 × 8 cm", "-XL": "80 × 60 × 9 cm"}},
    "382336": {"all": "79 × 43 × 37 / 70 × 51 × 36 / 70 × 60 × 30 / 110 × 55 × 42 cm",
               "v": {"Trumpet": "79 × 43 × 37 cm", "Square": "70 × 51 × 36 cm", "Circle": "70 × 60 × 30 cm", "Large": "110 × 55 × 42 cm"}},
    "622720": "60 × 55 × 63 cm",
    "610500": "Ø 40 × 42.5 cm",
    "095936": "55 × 52.5 × 72 cm",
    "864384": _w("255–265 cm high · base 40 × 40 cm", "255–265 cm de alto · base de 40 × 40 cm", "255–265 cm de haut · base 40 × 40 cm",
                 "255–265 cm hoch · Sockel 40 × 40 cm", "alta 255–265 cm · base 40 × 40 cm"),
    "554688": "45 × 16 cm",
    "5CAE33": _w("90 cm long", "90 cm de largo", "90 cm de long", "90 cm lang", "90 cm di lunghezza"),
    "378176": _w("Bed 56.5 × 30 cm", "Cama de 56,5 × 30 cm", "Couchage 56,5 × 30 cm", "Liegefläche 56,5 × 30 cm", "Seduta 56,5 × 30 cm"),
    "520896": "Ø 40 × 22 cm",
    "998464": _w("85 cm high · Ø 30 cm", "85 cm de alto · Ø 30 cm", "85 cm de haut · Ø 30 cm", "85 cm hoch · Ø 30 cm", "alta 85 cm · Ø 30 cm"),
    "427776": "68 × 35 × 33 cm",
    "057728": _w("45 cm high", "45 cm de alto", "45 cm de haut", "45 cm hoch", "alto 45 cm"),
    "570624": "Ø 50 cm",
    "016192": "55 × 32.5 × 13 cm",
    "491712": "47 × 38 × 21 cm",
    "601700": "62 × 38 cm",
    "576896": "52 × 47 × 50 cm",
    "602400": "45 × 26 × 23 cm",
    "226816": {"all": _w("Neck 26.5–55 cm", "Cuello 26,5–55 cm", "Cou 26,5–55 cm", "Hals 26,5–55 cm", "Collo 26,5–55 cm"),
               "v": {"-S": _w("Neck 26.5–36 cm", "Cuello 26,5–36 cm", "Cou 26,5–36 cm", "Hals 26,5–36 cm", "Collo 26,5–36 cm"),
                     "-M": _w("Neck 31–45 cm", "Cuello 31–45 cm", "Cou 31–45 cm", "Hals 31–45 cm", "Collo 31–45 cm"),
                     "-L": _w("Neck 41.5–55 cm", "Cuello 41,5–55 cm", "Cou 41,5–55 cm", "Hals 41,5–55 cm", "Collo 41,5–55 cm")}},
    "157824": {"all": _w("Chest 22–90 cm", "Pecho 22–90 cm", "Poitrail 22–90 cm", "Brust 22–90 cm", "Torace 22–90 cm"),
               "v": {"Strap-S": _w("Neck 19–29 cm · chest 22–35 cm", "Cuello 19–29 cm · pecho 22–35 cm", "Cou 19–29 cm · poitrail 22–35 cm", "Hals 19–29 cm · Brust 22–35 cm", "Collo 19–29 cm · torace 22–35 cm"),
                     "Strap-M": _w("Neck 27–41 cm · chest 31–59 cm", "Cuello 27–41 cm · pecho 31–59 cm", "Cou 27–41 cm · poitrail 31–59 cm", "Hals 27–41 cm · Brust 31–59 cm", "Collo 27–41 cm · torace 31–59 cm"),
                     "Strap-L": _w("Neck 35–55 cm · chest 40–75 cm", "Cuello 35–55 cm · pecho 40–75 cm", "Cou 35–55 cm · poitrail 40–75 cm", "Hals 35–55 cm · Brust 40–75 cm", "Collo 35–55 cm · torace 40–75 cm"),
                     "Strap-XL": _w("Neck 42–70 cm · chest 49–90 cm", "Cuello 42–70 cm · pecho 49–90 cm", "Cou 42–70 cm · poitrail 49–90 cm", "Hals 42–70 cm · Brust 49–90 cm", "Collo 42–70 cm · torace 49–90 cm")}},
    "604000": _w("Open 21 × 23.5 cm · folded 6.7 × 10 cm", "Abierta 21 × 23,5 cm · plegada 6,7 × 10 cm", "Ouverte 21 × 23,5 cm · pliée 6,7 × 10 cm",
                 "Offen 21 × 23,5 cm · gefaltet 6,7 × 10 cm", "Aperto 21 × 23,5 cm · chiuso 6,7 × 10 cm"),
}
# Pieces we can't confirm the size of: kept out of the shop until the supplier gives measurements.
VFREIGHT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "variant_freight.json")))
HIDE = {"202816", "452096", "899136", "628600"}


def _loc(x):
    if isinstance(x, dict):
        return x
    return {lg: (x if lg == "en" else x.replace(".", ",")) for lg in ("en", "es", "fr", "de", "it")}


def dims_of(key, label=None):
    d = DIMS.get(key)
    if d is None:
        return None
    if isinstance(d, dict) and "v" in d:
        if label is None:
            return _loc(d["all"])
        for sub, val in d["v"].items():
            if sub.lower() in label.lower() or (sub.startswith("-") and label.lower().endswith(sub.lower())):
                return _loc(val)
        return None
    return _loc(d) if label is None else None


# Per product (pid suffix): which CJ variants to offer and how to call them.
# keep: substrings of the CJ variant key (others dropped); names: substring -> (en, es).
VARIANTS = {
    "226816": {"sort": ["Black-S", "Black-M", "Black-L", "Orange-S", "Orange-M", "Orange-L", "Army Green-S", "Army Green-M", "Army Green-L"], "base": "Black-M", "keep": ["Black-", "Army Green-", "Orange-"], "vfile": {"Black": 3, "Army Green": 1, "Orange": 2}, "names": {"Black-S": ("Black · S", "Negro · S"), "Black-M": ("Black · M", "Negro · M"), "Black-L": ("Black · L", "Negro · L"), "Army Green-S": ("Olive · S", "Oliva · S"), "Army Green-M": ("Olive · M", "Oliva · M"), "Army Green-L": ("Olive · L", "Oliva · L"), "Orange-S": ("Cognac · S", "Coñac · S"), "Orange-M": ("Cognac · M", "Coñac · M"), "Orange-L": ("Cognac · L", "Coñac · L")}},
    "157824": {"base": "Strap-M", "keep": ["Strap-"], "noimg": ["Strap"], "names": {"Strap-S": ("S", "S"), "Strap-M": ("M", "M"), "Strap-L": ("L", "L"), "Strap-XL": ("XL", "XL")}},
    "604000": {"vfile": {"Leather Brown": 3, "Army Green": 4, "Black": 5}, "names": {"Leather Brown": ("Brown", "Marrón"), "Army Green": ("Olive", "Oliva"), "Black": ("Black", "Negro")}},
    "257089": {"base": "White-S", "keep": ["White-S", "White-M", "White-L"], "anyprice": True, "vfile": {"White-S": 2, "White-M": 3, "White-L": 4}, "names": {"White-S": ("Small", "Pequeña"), "White-M": ("Medium", "Mediana"), "White-L": ("Large", "Grande")}},
    "368960": {"base": "High Grade Gray-S", "keep": ["High Grade Gray-S", "High Grade Gray-M", "High Grade Gray-L", "High Grade Gray-XL", "Kaki Brown-S", "Kaki Brown-M", "Kaki Brown-L", "Kaki Brown-XL"], "sort": ["High Grade Gray-S", "High Grade Gray-M", "High Grade Gray-L", "High Grade Gray-XL", "Kaki Brown-S", "Kaki Brown-M", "Kaki Brown-L", "Kaki Brown-XL"], "anyprice": True, "vfile": {"Gray": 2, "Kaki": 3}, "names": {"High Grade Gray-S": ("Grey · S", "Gris · S"), "High Grade Gray-M": ("Grey · M", "Gris · M"), "High Grade Gray-L": ("Grey · L", "Gris · L"), "High Grade Gray-XL": ("Grey · XL", "Gris · XL"), "Kaki Brown-S": ("Sand · S", "Arena · S"), "Kaki Brown-M": ("Sand · M", "Arena · M"), "Kaki Brown-L": ("Sand · L", "Arena · L"), "Kaki Brown-XL": ("Sand · XL", "Arena · XL")}},
    "576896": {"sort": ["Beige", "Gray", "Yellow"], "base": "Beige", "keep": ["Beige", "Gray", "Yellow"], "vfile": {"Beige": 1, "Gray": 5, "Yellow": 2}, "names": {"Beige": ("Cream", "Crema"), "Gray": ("Grey", "Gris"), "Yellow": ("Mustard", "Mostaza")}},
    "452096": {"names": {"left": ("Left-facing", "Hacia la izquierda"), "right": ("Right-facing", "Hacia la derecha")}},
    "601700": {"base": "62 X38cm", "keep": ["62 X38cm"]},
    "899136": {"keep": ["Grey-flannel", "White-flannel"], "names": {"Grey": ("Grey", "Gris"), "White": ("White", "Blanco")}},
    "622720": {"base": "Pure beige-L", "keep": ["Pure beige-L", "Fruit green-L", "Orange-L"], "names": {"beige": ("Natural", "Natural"), "green": ("Sage", "Salvia"), "Orange": ("Ochre", "Ocre")}},
    "057728": {"keep": ["B"], "names": {"B": ("Natural wood", "Madera natural")}},
    "570624": {"keep": ["C18"]},
    "016192": {"base": "Large Primary", "keep": ["Large Primary"]},
    "095936": {"vfile": {"Beige": 3, "Grey": 1, "Dark brown": 5}, "keep": ["Beige", "Grey", "Dark brown"], "names": {"Beige": ("Cream", "Crema"), "Grey": ("Grey", "Gris"), "Dark brown": ("Rust", "Teja")}},
    "491712": {"keep": ["BGrey Pink", "Bgray blue"], "names": {"Pink": ("Grey & blush", "Gris y rosa empolvado"), "blue": ("Grey & blue", "Gris y azul")}},
    "613300": {"base": "White Ribbon Wooden", "keep": ["White Ribbon Wooden", "Black Belt Wooden", "Khaki With Wooden"], "names": {"White": ("White", "Blanco"), "Black": ("Black", "Negro"), "Khaki": ("Sand", "Arena")}},
    "520896": {"noimg": ["Orange"], "names": {"Orange": ("Honey", "Miel"), "Green": ("Natural", "Natural")}},
    "908416": {"base": "Gray-40cm", "keep": ["Gray-", "Coffee-"], "anyprice": True, "sort": ["Gray-40cm", "Gray-50cm", "Gray-60cm", "Coffee-40cm", "Coffee-50cm", "Coffee-60cm"], "names": {"Gray-40cm": ("Grey · Ø 40 cm", "Gris · Ø 40 cm"), "Gray-50cm": ("Grey · Ø 50 cm", "Gris · Ø 50 cm"), "Gray-60cm": ("Grey · Ø 60 cm", "Gris · Ø 60 cm"), "Coffee-40cm": ("Coffee · Ø 40 cm", "Café · Ø 40 cm"), "Coffee-50cm": ("Coffee · Ø 50 cm", "Café · Ø 50 cm"), "Coffee-60cm": ("Coffee · Ø 60 cm", "Café · Ø 60 cm")}},
    "435584": {"keep": ["Small jumping platform"]},
    "229504": {"keep": ["110cm finished"]},
    "602900": {"keep": ["5XL"], "names": {"Dark Gray": ("Dark grey", "Gris oscuro"), "Light Gray": ("Light grey", "Gris claro"), "Khaki": ("Khaki", "Caqui")}},
    "382336": {"base": "Trumpet", "keep": ["Trumpet", "Square", "Circle", "Large size"], "anyprice": True, "rawprice": True,
               "sort": ["Trumpet", "Square", "Circle", "Large size"], "vfile": {"Trumpet": 2, "Large": 4, "Circle": 6, "Square": 5},
               "names": {"Trumpet": ("Small · 79 × 43 cm", "Pequeño · 79 × 43 cm"), "Square": ("Square · 70 × 51 cm", "Cuadrado · 70 × 51 cm"),
                         "Circle": ("Round · 70 × 60 cm", "Redondo · 70 × 60 cm"), "Large": ("Large · 110 × 55 cm", "Grande · 110 × 55 cm")}},
    "353920": {"keep": ["OPP"], "names": {"Deep Sea Blue": ("Deep blue", "Azul"), "Mint Green": ("Mint", "Menta"), "Sweet Orange Pink": ("Peach", "Melocotón"), "Taro Purple": ("Lilac", "Lila"), "Budding Green": ("Green", "Verde")}},
    "604300": {"names": {"Sparrow": ("Sparrow", "Gorrión"), "Pygmy Flying Squ": ("Flying squirrel", "Ardilla voladora"), "Blue Bird": ("Bluebird", "Pájaro azul"), "Cuckoo": ("Cuckoo", "Cuco")}},
    "503744": {"names": {"Orange": ("Orange", "Naranja"), "Blue": ("Blue", "Azul")}},
    "304000": {"names": {"Lake Blue": ("Blue", "Azul"), "Red": ("Red", "Rojo")}},
    "143424": {"keep": ["Stainless steel"], "names": {"gray": ("Grey", "Gris"), "black": ("Black", "Negro")}},
    "689920": {"names": {"Grey": ("Grey", "Gris"), "pink": ("Pink", "Rosa")}},
    "627600": {"names": {"60x80": ("60 × 80 cm", "60 × 80 cm"), "50x70": ("50 × 70 cm", "50 × 70 cm")}},
    "601200": {"keep": ["Hair Removal Gloves-1"]},
    "558848": {"names": {"Sanhua": ("Calico", "Tricolor"), "Tabby": ("Tabby", "Atigrado"), "Cows": ("Cow", "Vaca"), "Cat": ("Cat", "Gato"), "Dog": ("Dog", "Perro")}},
    "005824": {"names": {"Coffee Puppy": ("Coffee puppy", "Cachorro café"), "Love Puppy": ("Heart puppy", "Cachorro corazón")}},
    "46A51E": {"keep": ["Pink", "Coffee"], "names": {"Pink": ("Pink", "Rosa"), "Matcha": ("Matcha", "Matcha"), "Coffee": ("Coffee", "Café")}},
    "748160": {"names": {"A": ("Black cat", "Gato negro"), "B": ("Dinosaur", "Dinosaurio"), "C": ("Giraffe", "Jirafa")}},
    "121D04": {"names": {"Silver moon ash": ("Silver grey", "Gris plata"), "Blue": ("Blue", "Azul"), "Khaki": ("Khaki", "Caqui"), "Black": ("Black", "Negro"), "Pink": ("Pink", "Rosa")}},
    "427776": {"keep": ["Blue Rabbit", "Beige Rabbit"], "drop": ["Paw"], "names": {"Paw Print Blue": ("Blue paws", "Azul con huellas"), "Paw Print Red": ("Red paws", "Rojo con huellas"), "Beige Lambswool": ("Beige fleece", "Beige borreguito"), "Blue Rabbit": ("Blue", "Azul"), "Beige Rabbit": ("Beige", "Beige")}},
    "707904": {"names": {"1 Style": ("Style 1", "Modelo 1"), "2 Style": ("Style 2", "Modelo 2"), "3 Style": ("Style 3", "Modelo 3")}},
    "428608": {"names": {"1 Style": ("Style 1", "Modelo 1"), "2 Style": ("Style 2", "Modelo 2")}},
    "864384": {"names": {"Style A": ("Style A", "Modelo A"), "Style B": ("Style B", "Modelo B")}},
    "378176": {"names": {"Gray": ("Grey", "Gris"), "Blue": ("Blue", "Azul")}},
}
CLEAN = [r"-?\s*(OPP Bag|Box|PVC Bag) Packag\w*", r"-?\b1\s?PCS?\b", r"\bWith Lanyard\b", r"\bbattery( model)?\b",
         r"-Single traction rope", r"-Average Size", r"Bear Claw Style-", r"\(?Rabbit Plush\)?", r"\bIn Stock\b"]


def clean(s):
    for pat in CLEAN:
        s = re.sub(pat, "", s, flags=re.I)
    s = re.sub(r"(\d+)pcs", r"×\1", s, flags=re.I)
    s = re.sub(r"(\d+)M\b", r"\1 m", s)
    s = re.sub(r"-?(\d+)x(\d+)x(\d+)\s?cm", r" · \1×\2×\3 cm", s, flags=re.I)
    s = re.sub(r"\s*-\s*", " · ", s.strip(" -"))
    s = re.sub(r"\d+(\.\d+)?x\d+(\.\d+)?x\d+cm\s*·\s*", "", s)
    s = re.sub(r"^([A-F]) · (\d+)cm$", r"Style \1 · \2 cm", s)
    s = re.sub(r"(\d+)cm\b", r"\1 cm", s)
    s = re.sub(r"\s+", " ", s).strip(" ·")
    return s[:1].upper() + s[1:]


def label(v):
    s = (v.get("key") or v.get("name") or "").strip()
    s = re.sub(r"\s+", " ", s.replace("_", " "))
    return s[:40]


PHRASES = {"rose red": "fucsia", "sky blue": "azul cielo", "fluorescent yellow": "amarillo flúor", "purplish red": "granate",
           "tiffany blue": "azul turquesa", "light brown": "marrón claro", "light coffee": "café claro", "red plaid": "cuadros rojos",
           "green plaid": "cuadros verdes", "dark blue": "azul oscuro", "dark grey": "gris oscuro", "dark gray": "gris oscuro",
           "light grey": "gris claro", "light gray": "gris claro", "dark green": "verde oscuro"}


def es_label(s):
    out = s
    for en, es in PHRASES.items():
        out = re.sub(r"(?i)\b" + en + r"\b", es, out)
    for en, es in sorted(ES.items(), key=lambda kv: -len(kv[0])):
        out = re.sub(r"(?i)\b" + re.escape(en) + r"\b", es, out)
    out = re.sub(r"\s+", " ", out).strip(" -")
    return out[:1].upper() + out[1:]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]


def days(aging):
    a = [int(x) for x in re.findall(r"\d+", aging or "")] or [7, 15]
    lo, hi = a[0], a[-1]
    return f"{lo + 3}–{hi + 5}"


# Shown first in each category (and the first one is the category's cover photo).
FEATURED = {"home": ["125952", "613300", "908416", "146240"],
            "furniture": ["382336", "622720", "610500", "095936", "864384", "554688"], "walk": ["628600", "602400", "508992"],
            "gifts": ["627800"]}

# Hand-picked photos per product (file numbers in assets/p/<pid>/): only clean, on-brand shots.
# Overrides the image order in store_copy.py.
IMAGES = {"226816": [2, 1, 3], "157824": [4, 2], "604000": [3, 2, 4, 5], "257089": [3, 4, 2, 6], "368960": [2, 3, 4], "576896": [1, 5, 2, 3], "382336": [2, 4, 6, 5, 7], "5CAE33": [1, 2, 3], "864384": [1, 2], "378176": [2, 4], "520896": [2, 3, 4], "610500": [2, 3], "998464": [2, 3, 5], "427776": [1, 2, 4], "202816": [1, 2, 3, 4], "125952": [1, 5], "908416": [1, 4], "146240": [4, 5], "46A51E": [3, 4], "602400": [2, 3, 4], "508992": [2, 3], "628600": [3, 4, 5], "627800": [1, 2, 3, 4, 5], "622720": [1, 2, 4, 5], "554688": [1, 2, 3, 4], "057728": [2, 3, 5], "570624": [3], "016192": [3, 5], "095936": [1, 3, 5], "491712": [2, 1, 4], "613300": [4], "452096": [1, 4], "601700": [2, 3], "899136": [5, 1]}

HERO = "382336"


def main():
    cat_data = json.load(open(os.path.join(ROOT, "data", "cj_catalog.json")))["cats"]
    out, missing = [], []
    for cat in CATS:
        items = cat_data.get(cat, [])
        feat = FEATURED.get(cat, [])
        items = sorted(items, key=lambda p: feat.index(p["pid"][-6:]) if p["pid"][-6:] in feat else 99)
        for n, p in enumerate(items):
            key = p["pid"][-6:]
            if key in HIDE:
                continue
            c = COPY.get(key)
            if not c:
                missing.append((cat, key, p["name_cj"][:50]))
                continue
            name_en, short_en, desc_en, name_es, short_es, desc_es, order = c
            fr = p["freight_to_es"][0]
            ship_usd = fr["price"]
            rule = VARIANTS.get(key, {})
            v0 = next((v for v in p["variants"] if rule.get("base") and rule["base"].lower() in label(v).lower()), p["variants"][0])
            vs = [v for v in p["variants"] if v["price"] and abs(v["price"] - v0["price"]) <= 0.15 * v0["price"]]
            if p.get("variant_pick"):
                vs = [v for v in vs if p["variant_pick"].lower().split("-")[-1] in (v.get("key") or "").lower()] or [v0]
            rule = VARIANTS.get(key, {})
            if rule.get("keep"):
                vs = [v for v in p["variants"] if any(k.lower() in label(v).lower() for k in rule["keep"])
                      and (rule.get("anyprice") or abs(v["price"] - v0["price"]) <= 0.15 * v0["price"])] or [v0]
            if rule.get("drop"):
                vs = [v for v in vs if not any(k.lower() in label(v).lower() for k in rule["drop"])] or [v0]
            if rule.get("sort"):
                vs.sort(key=lambda v: next((i for i, k in enumerate(rule["sort"]) if k.lower() == label(v).lower()), 99))
            variants, seen = [], set()
            for v in vs[:12]:
                raw = label(v)
                en = es = None
                for sub, (e1, e2) in rule.get("names", {}).items():
                    if (sub.lower() in raw.lower()) if len(sub) > 1 else raw.strip().upper() == sub:
                        en, es = e1, e2
                        break
                if en is None:
                    en = clean(raw)
                    es = es_label(en)
                if en.lower() in seen:
                    continue
                seen.add(en.lower())
                cost = (v["price"] + VFREIGHT.get(v["vid"], ship_usd)) * USD_EUR
                vimg = f"assets/p/{p['pid']}/v-{v['vid']}.webp"
                if any(k.lower() in raw.lower() for k in rule.get("noimg", [])):
                    vimg = "-"
                for sub, n in rule.get("vfile", {}).items():
                    if sub.lower() in raw.lower():
                        vimg = f"assets/p/{p['pid']}/{n}.webp"
                variants.append({"vid": v["vid"], "en": en, "es": es, "price": price_of(cost), "size": dims_of(key, raw),
                                 "image": vimg if vimg != "-" and os.path.exists(os.path.join(ROOT, vimg)) else ""})
            if rule.get("anyprice") and not rule.get("rawprice") and len(variants) > 1:
                # Same size costs the same in every colour; a smaller size never costs more than a bigger one.
                sz = lambda v: v["en"].split(" · ")[-1]
                top = {}
                for v in variants:
                    top[sz(v)] = max(top.get(sz(v), 0), v["price"])
                order_sz = list(dict.fromkeys(sz(v) for v in variants))
                for i in range(len(order_sz) - 2, -1, -1):
                    top[order_sz[i]] = min(top[order_sz[i]], top[order_sz[i + 1]])
                for v in variants:
                    v["price"] = top[sz(v)]
            imgs = p["images"]
            order = IMAGES.get(key, order)
            if order:
                imgs = [f"assets/p/{p['pid']}/{i}.webp" for i in order if os.path.exists(os.path.join(ROOT, "assets", "p", p["pid"], f"{i}.webp"))]
            out.append({
                "id": slug(name_en), "cat": cat, "hero": key == HERO, "price": min(v["price"] for v in variants), "isNew": n < 3,
                "images": imgs,
                "en": {"name": name_en, "short": short_en, "desc": desc_en},
                "es": {"name": name_es, "short": short_es, "desc": desc_es},
                "variants": variants if len(variants) > 1 else [],
                "size": dims_of(key),
                "days": days(fr.get("aging")), "link": "",
                "cj": {"pid": p["pid"], "vid": variants[0]["vid"], "from": p["from"], "logistic": fr["name"]},
            })
    if missing:
        print("MISSING COPY:", missing)
    for x in out:
        k = x["cj"]["pid"][-6:]
        for i, lg in enumerate(LANGS):
            t = I18N.get(k, {}).get(lg)
            x[lg] = {"name": t[0], "short": t[1], "desc": t[2]} if t else dict(x["en"])
        for v in x["variants"]:
            for i, lg in enumerate(LANGS):
                v[lg] = vlabel(v["en"], i)
    # The measurement line now shows sizes, so drop them from the subtitle.
    dim_re = re.compile(r"(,\s*)?\b\d[\d.,]*(\s*[×x]\s*\d[\d.,]*){0,2}\s*cm\b(\s*,\s*)?")
    for x in out:
        if not x.get("size"):
            continue
        for lg in ("en", "es") + tuple(LANGS):
            sh = x[lg]["short"]
            new = dim_re.sub(lambda m: ", " if (m.group(1) and m.group(3)) else "", sh).strip(" ,")
            x[lg]["short"] = new[:1].upper() + new[1:] if new else sh
    ids = [x["id"] for x in out]
    assert len(ids) == len(set(ids)), "duplicate ids"
    CAT_ROWS = [("play", "Play", "Juego"), ("home", "Home & Rest", "Casa y descanso"), ("furniture", "Furniture", "Mobiliario"),
                ("walk", "Walk & Travel", "Paseo y viaje"), ("gifts", "For Their Humans", "Para sus humanos")]
    head = ("// PawSplurge catalogue - generated by scripts/make_products.py from CJ data. Edit data/store_copy.py, then re-run.\n"
            "// price: EUR, VAT included (lowest variant). days: estimated business days to deliver.\n"
            "window.PS_CATS = " + json.dumps([dict(id=c, en=e, es=es, **dict(zip(LANGS, CAT_I18N[c]))) for c, e, es in CAT_ROWS],
                                             ensure_ascii=False) + ";\n")
    with open(os.path.join(ROOT, "products.js"), "w") as f:
        f.write(head + "window.PS_PRODUCTS = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
    write_checkout_catalog(out)
    for cat in CATS:
        ps = [x for x in out if x["cat"] == cat]
        print(cat, len(ps), "prices:", sorted(x["price"] for x in ps))


def write_checkout_catalog(out):
    """checkout.json: the prices and CJ ids the checkout worker trusts (never the browser's)."""
    cat = {}
    for p in out:
        vs = p["variants"] or [{"vid": p["cj"]["vid"], "en": "", "es": "", "price": p["price"]}]
        cat[p["id"]] = {
            "en": p["en"]["name"], "es": p["es"]["name"], "fr": p["fr"]["name"], "de": p["de"]["name"], "it": p["it"]["name"],
            "image": p["images"][0] if p["images"] else "",
            "from": p["cj"]["from"], "logistic": p["cj"]["logistic"],
            "single": not p["variants"],
            "variants": {v["vid"]: {"price": v["price"], "en": v.get("en", ""), "es": v.get("es", ""), "fr": v.get("fr", ""), "de": v.get("de", ""), "it": v.get("it", "")} for v in vs},
        }
    with open(os.path.join(ROOT, "checkout.json"), "w") as f:
        json.dump(cat, f, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
