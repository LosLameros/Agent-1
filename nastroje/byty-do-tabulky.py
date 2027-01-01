#!/usr/bin/env python3
"""Tabulka všech bytů 3+kk, 3+1 a 4+kk v Praze pro Google Sheet uživatele.

python3 -I nastroje/byty-do-tabulky.py   (po hlidac-cen.py, který uloží nabidka.json)

Výstup vystupy/byt/byty.xlsx má listy Podle mých podmínek, Všechny byty, Zlevněné, Probírané byty a Vysvětlivky.
Paneláky na sídlištích a družstevní byty se vynechávají. Listy Facebook a Moje poznámky žijí jen v Google Sheetu,
zapisují se ručně a skript je nevytváří.
"""
import csv
import datetime
import importlib.util
import json
import math
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter



def _nacti(soubor):
    spec = importlib.util.spec_from_file_location(soubor, Path(__file__).with_name(soubor + ".py"))
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


ceny = _nacti("hlidac-cen")
inzeraty = _nacti("z-inzeratu")
VYSTUP = ceny.KOREN / "vystupy/byt/byty.xlsx"

SLOUPCE = [  # název, šířka, formát
    ("Stav", 13, None), ("Dispozice", 10, None), ("m²", 7, "0"), ("Praha", 10, '"Praha "0'),
    ("Čtvrť", 18, None), ("Ulice", 24, None), ("Cena", 14, "#,##0"), ("Cena předtím", 14, "#,##0"),
    ("Cena potom", 14, "#,##0"), ("Sleva Kč", 13, "#,##0"), ("Sleva %", 9, "0.0%"), ("Kč za m²", 11, "#,##0"),
    ("Kdy zlevněno", 20, None), ("Dnů do zlevnění", 11, "0"), ("Inzerováno od", 13, 'd". "m". "yyyy'), ("Dnů v nabídce", 10, "0"), ("Stavba", 9, None), ("Stav domu", 14, None),
    ("Metro (m)", 10, "#,##0"), ("Od centra (km)", 10, "0.0"), ("Poznámka", 44, None), ("Zdroj", 10, None),
    ("Inzerát", 14, "0"), ("Hodnocení", 11, None), ("Moje poznámka", 38, None),
]
STAV_DOMU = {"projekt": "5", "ve výstavbě": "4", "novostavba": "6", "po rekonstrukci": "9", "před rekonstrukcí": "8"}
NEPOSTAVENE = ("projekt", "ve výstavbě")
PISMO = "Arial"
VYSVETLIVKY = [
    ("Aktualizováno", None),
    ("Co tu je", "Byty 3+kk, 3+1 a 4+kk od 65 m² k prodeji v Praze na Sreality. Nabídka a ceny se stahují jednou denně ráno."),
    ("Cena", "Aktuální cena z inzerátu. Prázdná znamená cenu na dotaz."),
    ("Stav", "Zlevněno 2× a víc znamená opakovanou slevu. Celá řada cen je v poznámce."),
    ("Cena předtím, Cena potom", "Vyplněné jen u bytů, které zlevnily. Při opakované slevě platí pro tu poslední."),
    ("Kdy zlevněno", "Ceny se sledují od 29. 12. 2026. U starších slev Sreality ukazují předchozí cenu bez data."),
    ("Dnů do zlevnění", "Počet dnů od vložení inzerátu do zlevnění. Když makléř inzerát vloží znovu, počítá se od začátku."),
    ("Inzerováno od, Dnů v nabídce", "Datum vložení tohoto inzerátu podle Sreality. Makléř ho může stáhnout a vložit znovu, pak začíná od nuly."),
    ("Poznámka: nejspíš vložený znovu", "Byl tu starší inzerát na byt ve stejné ulici se stejnou plochou, dispozicí a patrem. Hlídá se od 1. 1. 2027, starší opětovná vložení se nepoznají. U novostaveb se neurčuje."),
    ("Kč za m²", "Cena dělená plochou z inzerátu. Někteří makléři do plochy počítají i lodžii nebo sklep."),
    ("Poznámka: nejspíš jen odstupné", "Cena pod 60 000 Kč za m². V inzerátu je nejspíš jen část ceny, typicky u družstevních bytů."),
    ("Metro, Od centra", "Metro je vzdálenost podle Sreality. Od centra je vzdušná vzdálenost od Václavského náměstí."),
    ("List Facebook", "Facebook zakazuje automatické čtení skupin. Byty odtud se zapisují ručně, tento list se denně nepřepisuje."),
    ("Vynechané byty", "Paneláky na sídlištích (např. Stodůlky, Chodov) a družstevní byty a byty pod 65 m². Cihlové a starší domy a panelové domy v běžné zástavbě zůstávají. Sídliště se odhaduje podle čtvrti a ulice."),
    ("Poznámka: okolí sídliště", "Dům není v inzerátu uvedený jako panelový, ale kolem panelové byty jsou. Typ stavby uvádí makléř, občas chybně, proto ho ověř na fotkách."),
    ("Stav domu", "Projekt a ve výstavbě jsou domy, které ještě nestojí nebo nejsou dokončené. Prázdné znamená běžný starší dům."),
    ("Podle mých podmínek", "Automaticky hlídané: 3+kk, 3+1 nebo 4+kk, od 65 m², celá Praha, do 15 mil. Kč, ne panelák na sídlišti, ne družstevní, ne jen odstupné."),
    ("Podmínky k ověření na plánku a fotkách", "Každý pokoj neprůchozí a s oknem, kuchyň přístupná jen z chodby."),
    ("Poznámka: mezonet, WC zvlášť, přes kuchyň, přes obývák, průchozí pokoj", "Vyčtené z textu inzerátu, nejsou to podmínky. Když tam poznámka není, makléř to jen neuvedl: dispozici ověř na plánku."),
    ("List Moje poznámky", "Sem napiš číslo inzerátu, hodnocení a poznámku. Objeví se u bytu v listech Podle mých podmínek a Probírané byty. Denně se nepřepisuje."),
    ("Ostatní listy", "Přepisují se každé ráno, vlastní poznámky do nich nepiš."),
]


def datum(text):
    d = datetime.date.fromisoformat(text)
    return f"{d.day}. {d.month}. {d.year}"


def vlozeno(cislo, znacky):
    od = znacky.get(cislo, ("", "?"))[1]
    return datetime.date.fromisoformat(od) if od[:2] == "20" else None


def jine_inzeraty(byty, znacky, stav_domu, ceny_znama):
    """{číslo: poznámka} u bytů, které mají starší inzerát se stejným otiskem. U novostaveb se nehádá, byty jsou si podobné."""
    podle = {}
    for c, (_, od, otisk) in znacky.items():
        if otisk != "-" and od[:2] == "20":
            podle.setdefault(otisk, []).append((od, c))
    vysledek = {}
    for c in byty:
        _, od, otisk = znacky.get(c, ("", "?", "-"))
        if stav_domu.get(c) in ("novostavba", *NEPOSTAVENE) or otisk == "-":
            continue
        starsi = sorted(t for t in podle.get(otisk, []) if t[1] != c and t[0] < od)
        if not starsi:
            continue
        prvni, cislo = starsi[0]
        if all(i in byty for _, i in starsi):
            vysledek[c] = f"nejspíš tentýž byt je i v inzerátu {cislo} od {datum(prvni)}"
        else:
            kolik = abs(int(ceny_znama.get(cislo, 0)))
            vysledek[c] = f"nejspíš vložený znovu, poprvé od {datum(prvni)}" + (f" za {ceny.kc(kolik)} Kč" if kolik > 1 else "")
    return vysledek


def radek(x, cislo, zmeny, panel, cihla, stav_domu, probirane, panelaky, znacky, drive):
    l = x["locality"]
    m2 = re.search(r"(\d+)\s*m²", x["advert_name"])
    praha = re.search(r"Praha (\d+)", l.get("district") or "")
    cena = ceny.cena(x)
    metr = ceny.pes.za_metr(cena, x["advert_name"])
    pozn = []
    zmena = zmeny[-1] if zmeny else None
    sleva = zmena if zmena and zmena["rozdil"] and int(zmena["rozdil"]) < 0 and int(zmena["nova"]) == cena else None
    if zmena and not sleva and zmena["rozdil"] and int(zmena["nova"]) == cena:
        pozn.append(f"zdraženo z {ceny.kc(int(zmena['stara']))} Kč")
    pocet, znovu = ceny.opakovane(zmeny) if sleva else (0, "")
    if znovu:
        pozn.append(znovu)
    if not cena:
        pozn.append("cena na dotaz")
    if 0 < metr < 60_000:
        pozn.append("nejspíš jen odstupné")
    if cislo in panel and stav_domu.get(cislo) not in ("novostavba", *NEPOSTAVENE):
        pozn.append("panel mimo sídliště, ověř na fotkách")
    elif stav_domu.get(cislo) not in ("novostavba", *NEPOSTAVENE) and l.get("gps_lat") and sum(
            math.dist((l["gps_lat"] * 111.2, l["gps_lon"] * 71.5), m) < 0.3 for m in panelaky) >= 3:
        pozn.append("okolí sídliště, ověř, že to není panel")
    pozn += [slovo for znak, slovo in inzeraty.SLOVA.items() if znak in znacky.get(cislo, ("",))[0]]
    if cislo in drive:
        pozn.append(drive[cislo])
    if cislo in probirane:
        pozn.append("probírali jsme")
    kdy = ""
    if sleva:
        if sleva["od_kontroly"][:2] != "20":
            kdy = "před 29. 12. 2026" if sleva["zjisteno"] <= "2027-01-01" else f"před {datum(sleva['zjisteno'])}"
        else:
            do = sleva["upraveno"] if sleva["od_kontroly"] <= sleva["upraveno"] <= sleva["zjisteno"] else sleva["zjisteno"]
            kdy = datum(do) if do == sleva["od_kontroly"] else f"do {datum(do)}"
            if datetime.date.fromisoformat(sleva["zjisteno"]) - datetime.date.fromisoformat(sleva["od_kontroly"]) <= datetime.timedelta(1):
                kdy = datum(do)
    return [
        ("zlevněno" if pocet < 2 else f"zlevněno {pocet}×") if sleva else "v nabídce", x["category_sub_cb"]["name"], int(m2[1]) if m2 else None,
        int(praha[1]) if praha else None, l.get("citypart"), l.get("street"), cena or None,
        int(sleva["stara"]) if sleva else None, int(sleva["nova"]) if sleva else None, None, None, None,
        kdy or None, int(sleva["dnu_v_nabidce"]) if sleva and sleva["dnu_v_nabidce"] else None,
        vlozeno(cislo, znacky), None,
        "panel" if cislo in panel else "cihla" if cislo in cihla else "jiná",
        stav_domu.get(cislo),
        x.get("poi_metro_distance") or None, round(ceny.pes.od_centra(x), 1) if l.get("gps_lat") else None,
        ", ".join(pozn) or None, "Sreality", ceny.pes.odkaz(x), None, None,
    ]


def list_bytu(wb, nazev, radky, barva, poznamky=False):
    ws = wb.create_sheet(nazev)
    ws.sheet_properties.tabColor = barva
    ws.append([s[0] for s in SLOUPCE])
    for c in ws[1]:
        c.font = Font(name=PISMO, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F3A5F")
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    zelena = PatternFill("solid", fgColor="E3F4E6")
    for n, r in enumerate(radky, 2):
        r = list(r)
        r[9] = f"=I{n}-H{n}" if r[7] else None
        r[10] = f"=J{n}/H{n}" if r[7] else None
        r[15] = f"=TODAY()-O{n}" if r[14] and r[0] != "stažen z nabídky" else None
        r[11] = f"=G{n}/C{n}" if r[6] and r[2] else None
        if poznamky:  # INDIRECT přežije zkopírování listu do jiného Sheetu
            for i, sloupec in ((23, 2), (24, 3)):
                r[i] = f"=IFERROR(VLOOKUP(W{n},INDIRECT(\"'Moje poznámky'!A2:C1000\"),{sloupec},FALSE),\"\")"
        for i, v in enumerate(r, 1):
            c = ws.cell(n, i, v)
            c.font = Font(name=PISMO, size=10)
            if SLOUPCE[i - 1][2]:
                c.number_format = SLOUPCE[i - 1][2]
            if r[7]:
                c.fill = zelena
        if r[22]:
            ws.cell(n, 23).hyperlink = r[22]
            ws.cell(n, 23).value = int(r[22].rsplit("/", 1)[1])
            ws.cell(n, 23).font = Font(name=PISMO, size=10, color="1155CC", underline="single")
    for i, s in enumerate(SLOUPCE, 1):
        ws.column_dimensions[get_column_letter(i)].width = s[1]
    ws.row_dimensions[1].height = 32
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(SLOUPCE))}{max(2, len(radky) + 1)}"


def v_podminkach(x):
    """Cena do 15 mil. a ne jen odstupné; paneláky, družstevní a malé byty jsou v tu chvíli už vyřazené."""
    return 0 < ceny.cena(x) <= ceny.pes.CENA_DO and ceny.pes.za_metr(ceny.cena(x), x["advert_name"]) >= 60_000


def main():
    d = json.loads(ceny.NABIDKA.read_text())
    byty = d["byty"]
    sledovane = dict(r.split(" ", 1) for r in ceny.SLEDOVANE.read_text().splitlines() if r)
    posledni = {}
    with ceny.ZMENY.open(newline="") as f:
        for z in csv.DictReader(f):
            posledni.setdefault(z["cislo"], []).append(z)
    pryc = set(d["nevhodne"])
    panel, cihla = (set(ceny.nabidka(q)) for q in ("&building_type=5", "&building_type=2"))
    stav_domu = {c: nazev for nazev, k in STAV_DOMU.items() for c in ceny.nabidka(f"&building_condition={k}")}
    panelaky = [(x["locality"]["gps_lat"] * 111.2, x["locality"]["gps_lon"] * 71.5) for c, x in byty.items()
                if c in panel and x["locality"].get("gps_lat")]
    byty = {c: x for c, x in byty.items() if c not in pryc}
    dulezite = [c for c, x in byty.items() if c in sledovane or v_podminkach(x)]
    poradi = {c: i for i, c in enumerate(dulezite)}
    znacky, prectene = inzeraty.doplnit(ceny, byty, sorted(byty, key=lambda c: poradi.get(c, 10**6)), 150)
    znama = dict(r.split() for r in ceny.CENY.read_text().split("\n")[1:] if r)
    drive = jine_inzeraty(byty, znacky, stav_domu, znama)
    radky = {c: radek(x, c, posledni.get(c), panel, cihla, stav_domu, sledovane, panelaky, znacky, drive) for c, x in byty.items()}
    podle_ceny = lambda r: (r[3] or 99, r[6] or 10**12)
    probirane = []
    for c, zbytek in sledovane.items():
        if c in radky:
            probirane.append(radky[c])
            continue
        cesta, popis = zbytek.split("|", 1)
        nazev, ulice, misto = (popis.split(", ") + ["", ""])[:3]
        k = int(znama.get(c, 0))
        m = re.match(r"Praha (\d+) ?(.*)", misto)
        probirane.append([
            "stažen z nabídky" if k < 0 else "v nabídce", nazev.split()[0], int(re.search(r"(\d+) m²", nazev)[1]),
            int(m[1]) if m else None, m[2] if m else None, ulice, abs(k) if abs(k) > 1 else None,
            None, None, None, None, None, None, None, vlozeno(c, znacky), None, None, None, None, None,
            "poslední známá cena" if k < 0 else None, "Sreality", None if k < 0 else ceny.adresa(c, cesta), None, None,
        ])
    wb = Workbook()
    wb.remove(wb.active)
    podminky = [radky[c] for c, x in byty.items() if v_podminkach(x)]
    list_bytu(wb, "Podle mých podmínek", sorted(podminky, key=lambda r: r[19] or 99), "7B3FA0", True)
    list_bytu(wb, "Všechny byty", sorted(radky.values(), key=podle_ceny), "1F3A5F")
    zlevnene = [r for r in radky.values() if r[7]]
    list_bytu(wb, "Zlevněné", sorted(zlevnene, key=lambda r: r[8] / r[7]), "2E8B57")
    list_bytu(wb, "Probírané byty", sorted(probirane, key=podle_ceny), "D98E04", True)
    ws = wb.create_sheet("Vysvětlivky")
    for n, (a, b) in enumerate(VYSVETLIVKY, 1):
        ws.cell(n, 1, a).font = Font(name=PISMO, size=10, bold=True)
        c = ws.cell(n, 2, b or f"{datum(d['datum'])}, {len(radky)} bytů v nabídce")
        c.font = Font(name=PISMO, size=10)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 32, 90
    VYSTUP.parent.mkdir(parents=True, exist_ok=True)
    wb.save(VYSTUP)
    znovu = [c for c in prectene if "znovu" in drive.get(c, "")]
    if znovu:
        print("VLOŽENÉ ZNOVU (nový inzerát na byt, který už v nabídce byl)")
        for c in znovu:
            print(f"- {ceny.popis(byty[c])} | teď {ceny.kc(ceny.cena(byty[c]))} | {drive[c]} | {ceny.pes.odkaz(byty[c])}")
    print(f"{VYSTUP}: {len(radky)} bytů, zlevněných {len(zlevnene)}, probíraných {len(probirane)}, "
          f"podle podmínek {len(podminky)}, vynecháno {len(d['byty']) - len(byty)}, "
          f"nedokončených {sum(r[17] in NEPOSTAVENE for r in radky.values())}")


if __name__ == "__main__":
    main()
