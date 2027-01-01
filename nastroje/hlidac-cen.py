#!/usr/bin/env python3
"""Hlídač cen: změny cen všech bytů 3+kk, 3+1 a 4+kk k prodeji v Praze na Sreality.

python3 -I nastroje/hlidac-cen.py           porovná ceny s minulou kontrolou, vypíše změny a zapíše je
python3 -I nastroje/hlidac-cen.py --pokus   totéž, ale nic neukládá

podklady/byt/ceny.txt       poslední známá cena: "číslo cena" (první řádek je datum kontroly;
                            0 = na dotaz, záporná = sledovaný byt stažený z nabídky)
podklady/byt/sledovane.txt  byty, o kterých se mluvilo s uživatelem: "číslo cesta|popis"
podklady/byt/zmeny-cen.csv  historie všech zjištěných změn
Datum změny je datum kontroly, která ji zjistila; změna proběhla někdy od předchozí kontroly.
"""
import csv
import datetime
import importlib.util
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo

KOREN = Path(__file__).resolve().parent.parent
CENY = KOREN / "podklady/byt/ceny.txt"
SLEDOVANE = KOREN / "podklady/byt/sledovane.txt"
NABIDKA = KOREN / "podklady/byt/nabidka.json"  # jen pro byty-do-tabulky.py, necommituje se
ZMENY = KOREN / "podklady/byt/zmeny-cen.csv"
SLOUPCE = ["zjisteno", "od_kontroly", "cislo", "byt", "stara", "nova", "rozdil", "procent", "metr_stara", "metr_nova", "vlozeno", "upraveno", "dnu_v_nabidce", "odkaz"]
API = (
    "https://www.sreality.cz/api/v1/estates/search?category_main_cb=1&category_type_cb=1"
    "&category_sub_cb=6,7,8&locality_country_id=112&locality_region_id=10&limit=100"
)

_spec = importlib.util.spec_from_file_location("pes", Path(__file__).with_name("hlidaci-pes.py"))
pes = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pes)


def nabidka(navic=""):
    def strana(offset):
        return json.loads(pes.stahni(f"{API}{navic}&offset={offset}"))

    prvni = strana(0)
    celkem = prvni["pagination"]["total"]
    with ThreadPoolExecutor(3) as p:
        dalsi = list(p.map(strana, range(100, celkem, 100)))
    byty = {str(x["hash_id"]): x for d in [prvni, *dalsi] for x in d["results"]}
    if not celkem or len(byty) < celkem * 0.97:
        sys.exit(f"Staženo jen {len(byty)} z {celkem} inzerátů, výsledek by nebyl spolehlivý. Nic neukládám.")
    return byty


def cena(x):
    c = int(x.get("price_czk") or 0)
    return c if c > 1 else 0  # 0 = cena na dotaz


def popis(x):
    l = x["locality"]
    nazev = x["advert_name"].replace("\xa0", " ").replace("Prodej bytu ", "")
    return f"{nazev}, {l.get('street') or 'ulice neuvedena'}, {l.get('district') or ''} {l.get('citypart') or ''}".strip()


def z_detailu(url):
    """Předchozí cena (ukazují ji samy Sreality, bez data), datum vložení a poslední úpravy inzerátu."""
    try:
        h = pes.stahni(url)
    except OSError:
        return 0, "", ""
    najdi = lambda vzor: (re.search(vzor, h) or ["", ""])[1]
    return (int(najdi(r'"priceSummaryOldCzk":(\d+)') or 0),
            najdi(r'"since":"(\d{4}-\d\d-\d\d)'), najdi(r'"edited":"(\d{4}-\d\d-\d\d)'))


def dnu(od, do):
    return (datetime.date.fromisoformat(do) - datetime.date.fromisoformat(od)).days


def adresa(cislo, cesta):
    return f"https://www.sreality.cz/detail/prodej/byt/{cesta}/{cislo}"


def detail(url):
    """Cena inzerátu, který není ve výpisu; None = už neexistuje, 0 = nezjištěno. Cesta v adrese musí sedět, jinak 404."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
            m = re.search(r'"priceSummaryCzk":(\d+)', r.read().decode("utf-8", "replace"))
            return int(m[1]) if m else 0
    except urllib.error.HTTPError as e:
        return None if e.code in (404, 410) else 0
    except OSError:
        return 0


def kc(n):
    return f"{n:,}".replace(",", " ") if n else "na dotaz"


def kdy_text(z):
    if z["od_kontroly"][:2] != "20":
        return f"{z['od_kontroly']}, v nabídce od {z['vlozeno'] or '?'}"
    do = z["upraveno"] if z["od_kontroly"] <= z["upraveno"] <= z["zjisteno"] else z["zjisteno"]
    kdy = do if do == z["od_kontroly"] else f"mezi {z['od_kontroly']} a {do}"
    return f"změna {kdy}, v nabídce od {z['vlozeno'] or '?'}, po {z['dnu_v_nabidce'] if z['dnu_v_nabidce'] != '' else '?'} dnech"


def opakovane(zaznamy):
    """Ze všech změn ceny jednoho bytu: (kolikrát zlevnil, věta o opakovaném zlevnění nebo "")."""
    zaznamy = [z for z in zaznamy if z["rozdil"] not in ("", None)]
    slevy = [i for i, z in enumerate(zaznamy) if int(z["rozdil"]) < 0]
    if len(slevy) < 2:
        return len(slevy), ""
    rada = [int(zaznamy[slevy[0]]["stara"])] + [int(z["nova"]) for z in zaznamy[slevy[0]:]]
    kolik = {2: "podruhé", 3: "potřetí", 4: "počtvrté"}.get(len(slevy), f"už {len(slevy)}×")
    procent = f"{(rada[-1] - rada[0]) / rada[0] * 100:+.1f}".replace(".", ",").replace("-", "−")
    return len(slevy), f"zlevněno {kolik}: {' → '.join(kc(c) for c in rada)}, celkem {procent} %"


def main():
    dnes = datetime.datetime.now(ZoneInfo("Europe/Prague")).date().isoformat()
    radky = CENY.read_text().split("\n")
    minule = radky[0]
    stare = {c: int(k) for c, k in (r.split() for r in radky[1:] if r)}
    sledovane, cesty = {}, {}
    for r in filter(None, SLEDOVANE.read_text().splitlines()):
        c, zbytek = r.split(" ", 1)
        cesty[c], sledovane[c] = zbytek.split("|", 1)
    with ZMENY.open(newline="") as f:
        historie = list(csv.DictReader(f))
    znama_sleva = {(h["cislo"], h["nova"]) for h in historie}
    byty = nabidka()
    pryc = pes.nevhodne(lambda navic: nabidka(navic).values()) | {c for c, x in byty.items() if pes.maly(x)}
    nove = {c: cena(x) for c, x in byty.items()}
    mimo = [c for c in sledovane if c not in nove and stare.get(c, 0) >= 0]
    with ThreadPoolExecutor(3) as p:
        for c, k in zip(mimo, p.map(lambda c: detail(adresa(c, cesty[c])), mimo)):
            if k != 0:
                nove[c] = k if k is not None else -(stare.get(c) or 1)  # záporná = staženo z nabídky
    zmeny, stazene = [], []

    def zapis(c, a, b, od):
        x = byty.get(c)
        zmeny.append({
            "zjisteno": dnes, "od_kontroly": od, "cislo": c, "byt": popis(x) if x else sledovane[c],
            "stara": a, "nova": b, "rozdil": b - a if a and b else "",
            "procent": f"{(b - a) / a * 100:.1f}" if a and b else "",
            "metr_stara": pes.za_metr(a, popis(x) if x else sledovane[c]) or "",
            "metr_nova": pes.za_metr(b, popis(x) if x else sledovane[c]) or "",
            "odkaz": pes.odkaz(x) if x else adresa(c, cesty[c]),
        })

    for c, k in nove.items():
        pred = stare.get(c)
        if k < 0:
            stazene.append(c)
        elif pred not in (None, -1) and abs(pred) != k:  # záporná = vrátil se do nabídky
            zapis(c, abs(pred), k, minule)
    hotove = {z["cislo"] for z in zmeny}
    for c, x in byty.items():
        if x.get("discount_show") and c not in hotove and (c, str(nove[c])) not in znama_sleva:
            puvodni = z_detailu(pes.odkaz(x))[0]
            if puvodni and puvodni != nove[c]:
                zapis(c, puvodni, nove[c], "datum neznámé (údaj Sreality)")

    with ThreadPoolExecutor(3) as p:
        for z, (_, vlozeno, upraveno) in zip(zmeny, p.map(z_detailu, [z["odkaz"] for z in zmeny])):
            # Změna zjištěná mezi kontrolami: nejpozději v den poslední úpravy inzerátu.
            znamy = z["od_kontroly"][:2] == "20"
            kdy = upraveno if znamy and z["od_kontroly"] <= upraveno <= dnes else dnes
            z.update(vlozeno=vlozeno, upraveno=upraveno,
                     dnu_v_nabidce=dnu(vlozeno, kdy) if vlozeno and znamy else "")

    vypsat = [z for z in zmeny if z["cislo"] not in pryc]
    print(f"Zkontrolováno {len(byty)} bytů, minulá kontrola {minule}, změn: {len(vypsat)} "
          f"(vynecháno sídlištních paneláků, družstevních a pod {pes.MIN_M2} m²: {len(zmeny) - len(vypsat)})")
    skupiny = [
        ("ZLEVNĚNÍ – byty, o kterých jsme mluvili", lambda z: z["cislo"] in sledovane and z["rozdil"] != "" and z["rozdil"] < 0),
        ("JINÁ ZMĚNA – byty, o kterých jsme mluvili", lambda z: z["cislo"] in sledovane and not (z["rozdil"] != "" and z["rozdil"] < 0)),
        ("ZLEVNĚNÍ – ostatní", lambda z: z["cislo"] not in sledovane and z["rozdil"] != "" and z["rozdil"] < 0),
        ("ZDRAŽENÍ NEBO CENA NA DOTAZ – ostatní", lambda z: z["cislo"] not in sledovane and not (z["rozdil"] != "" and z["rozdil"] < 0)),
    ]
    for nadpis, patri in skupiny:
        vyber = sorted(filter(patri, vypsat), key=lambda z: float(z["procent"] or 0))
        if vyber:
            print(f"\n{nadpis}")
        for z in vyber:
            o = f"{z['rozdil']:+,}".replace(",", " ") + f" Kč, {z['procent']} %" if z["rozdil"] != "" else "nelze spočítat"
            znovu = opakovane([h for h in historie if h["cislo"] == z["cislo"]] + [z])[1] if z["rozdil"] != "" and z["rozdil"] < 0 else ""
            print(f"- {'ZNOVU ' + znovu + ' | ' if znovu else ''}{z['byt']} | {kc(z['stara'])} -> {kc(z['nova'])} | {o} | za m²: {kc(z['metr_stara'])} -> {kc(z['metr_nova'])}{' (POZOR: nejspíš jen odstupné nebo část ceny)' if 0 < (z['metr_nova'] or 0) < 60_000 else ''} | {kdy_text(z)} | {z['odkaz']}")
    if stazene:
        print("\nSTAŽENO Z NABÍDKY – byty, o kterých jsme mluvili")
        for c in stazene:
            print(f"- {sledovane[c]} | poslední cena {kc(stare.get(c, 0))}")
    if "--pokus" in sys.argv:
        return
    NABIDKA.write_text(json.dumps({"datum": dnes, "byty": byty, "nevhodne": sorted(pryc)}, ensure_ascii=False))
    with ZMENY.open("a", newline="") as f:
        csv.DictWriter(f, SLOUPCE, lineterminator="\n").writerows(zmeny)
    vse = {**stare, **nove}
    CENY.write_text("\n".join([dnes, *(f"{c} {vse[c]}" for c in sorted(vse, key=int))]) + "\n")


if __name__ == "__main__":
    main()
