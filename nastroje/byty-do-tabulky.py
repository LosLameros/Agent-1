#!/usr/bin/env python3
"""Tabulka všech bytů 3+kk, 3+1 a 4+kk v Praze pro Google Sheet uživatele.

python3 -I nastroje/byty-do-tabulky.py   (po hlidac-cen.py, který uloží nabidka.json)

Výstup vystupy/byt/byty.xlsx má listy Všechny byty, Zlevněné, Probírané byty a Vysvětlivky.
List Facebook žije jen v Google Sheetu a zapisuje se ručně, skript ho nevytváří (kromě --facebook pro založení).
"""
import csv
import datetime
import importlib.util
import json
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

_spec = importlib.util.spec_from_file_location("ceny", Path(__file__).with_name("hlidac-cen.py"))
ceny = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ceny)
VYSTUP = ceny.KOREN / "vystupy/byt/byty.xlsx"

SLOUPCE = [  # název, šířka, formát
    ("Stav", 13, None), ("Dispozice", 10, None), ("m²", 7, "0"), ("Praha", 10, '"Praha "0'),
    ("Čtvrť", 18, None), ("Ulice", 24, None), ("Cena", 14, "#,##0"), ("Cena předtím", 14, "#,##0"),
    ("Cena potom", 14, "#,##0"), ("Sleva Kč", 13, "#,##0"), ("Sleva %", 9, "0.0%"), ("Kč za m²", 11, "#,##0"),
    ("Kdy zlevněno", 20, None), ("Dnů do zlevnění", 11, "0"), ("Stavba", 9, None), ("Vlastnictví", 12, None),
    ("Metro (m)", 10, "#,##0"), ("Od centra (km)", 10, "0.0"), ("Poznámka", 38, None), ("Zdroj", 10, None),
    ("Odkaz", 30, None),
]
PISMO = "Arial"
VYSVETLIVKY = [
    ("Aktualizováno", None),
    ("Co tu je", "Všechny byty 3+kk, 3+1 a 4+kk k prodeji v Praze na Sreality. Nabídka a ceny se stahují jednou denně ráno."),
    ("Cena", "Aktuální cena z inzerátu. Prázdná znamená cenu na dotaz."),
    ("Cena předtím, Cena potom", "Vyplněné jen u bytů, které zlevnily."),
    ("Kdy zlevněno", "Ceny se sledují od 29. 12. 2026. U starších slev Sreality ukazují předchozí cenu bez data."),
    ("Dnů do zlevnění", "Počet dnů od vložení inzerátu do zlevnění. Když makléř inzerát vloží znovu, počítá se od začátku."),
    ("Kč za m²", "Cena dělená plochou z inzerátu. Někteří makléři do plochy počítají i lodžii nebo sklep."),
    ("Poznámka: nejspíš jen odstupné", "Cena pod 60 000 Kč za m². V inzerátu je nejspíš jen část ceny, typicky u družstevních bytů."),
    ("Metro, Od centra", "Metro je vzdálenost podle Sreality. Od centra je vzdušná vzdálenost od Václavského náměstí."),
    ("List Facebook", "Facebook zakazuje automatické čtení skupin. Byty odtud se zapisují ručně, tento list se denně nepřepisuje."),
    ("Ostatní listy", "Přepisují se každé ráno, vlastní poznámky do nich nepiš."),
]


def datum(text):
    d = datetime.date.fromisoformat(text)
    return f"{d.day}. {d.month}. {d.year}"


def radek(x, cislo, zmena, panel, cihla, druzstevni, probirane):
    l = x["locality"]
    m2 = re.search(r"(\d+)\s*m²", x["advert_name"])
    praha = re.search(r"Praha (\d+)", l.get("district") or "")
    cena = ceny.cena(x)
    metr = ceny.pes.za_metr(cena, x["advert_name"])
    pozn = []
    sleva = zmena if zmena and zmena["rozdil"] and int(zmena["rozdil"]) < 0 and int(zmena["nova"]) == cena else None
    if zmena and not sleva and zmena["rozdil"] and int(zmena["nova"]) == cena:
        pozn.append(f"zdraženo z {ceny.kc(int(zmena['stara']))} Kč")
    if not cena:
        pozn.append("cena na dotaz")
    if 0 < metr < 60_000:
        pozn.append("nejspíš jen odstupné")
    if cislo in probirane:
        pozn.append("probírali jsme")
    kdy = ""
    if sleva:
        if sleva["od_kontroly"][:2] != "20":
            kdy = "před 29. 12. 2026"
        else:
            do = sleva["upraveno"] if sleva["od_kontroly"] <= sleva["upraveno"] <= sleva["zjisteno"] else sleva["zjisteno"]
            kdy = datum(do) if do == sleva["od_kontroly"] else f"do {datum(do)}"
            if datetime.date.fromisoformat(sleva["zjisteno"]) - datetime.date.fromisoformat(sleva["od_kontroly"]) <= datetime.timedelta(1):
                kdy = datum(do)
    return [
        "zlevněno" if sleva else "v nabídce", x["category_sub_cb"]["name"], int(m2[1]) if m2 else None,
        int(praha[1]) if praha else None, l.get("citypart"), l.get("street"), cena or None,
        int(sleva["stara"]) if sleva else None, int(sleva["nova"]) if sleva else None, None, None, None,
        kdy or None, int(sleva["dnu_v_nabidce"]) if sleva and sleva["dnu_v_nabidce"] else None,
        "panel" if cislo in panel else "cihla" if cislo in cihla else "jiná",
        "družstevní" if cislo in druzstevni else None if druzstevni is None else "osobní",
        x.get("poi_metro_distance") or None, round(ceny.pes.od_centra(x), 1) if l.get("gps_lat") else None,
        ", ".join(pozn) or None, "Sreality", ceny.pes.odkaz(x),
    ]


def list_bytu(wb, nazev, radky, barva):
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
        r[11] = f"=G{n}/C{n}" if r[6] and r[2] else None
        for i, v in enumerate(r, 1):
            c = ws.cell(n, i, v)
            c.font = Font(name=PISMO, size=10)
            if SLOUPCE[i - 1][2]:
                c.number_format = SLOUPCE[i - 1][2]
            if r[7]:
                c.fill = zelena
        if r[20]:
            ws.cell(n, 21).hyperlink = r[20]
            ws.cell(n, 21).value = "Otevřít inzerát"
            ws.cell(n, 21).font = Font(name=PISMO, size=10, color="1155CC", underline="single")
    for i, s in enumerate(SLOUPCE, 1):
        ws.column_dimensions[get_column_letter(i)].width = s[1]
    ws.row_dimensions[1].height = 32
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(SLOUPCE))}{max(2, len(radky) + 1)}"


def main():
    d = json.loads(ceny.NABIDKA.read_text())
    byty = d["byty"]
    sledovane = dict(r.split(" ", 1) for r in ceny.SLEDOVANE.read_text().splitlines() if r)
    posledni = {}
    with ceny.ZMENY.open(newline="") as f:
        for z in csv.DictReader(f):
            posledni[z["cislo"]] = z
    panel, cihla, druzstevni = (set(ceny.nabidka(q)) for q in ("&building_type=5", "&building_type=2", "&ownership=2"))
    radky = {c: radek(x, c, posledni.get(c), panel, cihla, druzstevni, sledovane) for c, x in byty.items()}
    podle_ceny = lambda r: (r[3] or 99, r[6] or 10**12)
    znama = dict(r.split() for r in ceny.CENY.read_text().split("\n")[1:] if r)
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
            None, None, None, None, None, None, None, None, None, None, None,
            "poslední známá cena" if k < 0 else None, "Sreality", None if k < 0 else ceny.adresa(c, cesta),
        ])
    wb = Workbook()
    wb.remove(wb.active)
    list_bytu(wb, "Všechny byty", sorted(radky.values(), key=podle_ceny), "1F3A5F")
    zlevnene = [r for r in radky.values() if r[7]]
    list_bytu(wb, "Zlevněné", sorted(zlevnene, key=lambda r: r[8] / r[7]), "2E8B57")
    list_bytu(wb, "Probírané byty", sorted(probirane, key=podle_ceny), "D98E04")
    if "--facebook" in sys.argv:
        list_bytu(wb, "Facebook", [], "1877F2")
    ws = wb.create_sheet("Vysvětlivky")
    for n, (a, b) in enumerate(VYSVETLIVKY, 1):
        ws.cell(n, 1, a).font = Font(name=PISMO, size=10, bold=True)
        c = ws.cell(n, 2, b or f"{datum(d['datum'])}, {len(radky)} bytů v nabídce")
        c.font = Font(name=PISMO, size=10)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 32, 90
    VYSTUP.parent.mkdir(parents=True, exist_ok=True)
    wb.save(VYSTUP)
    print(f"{VYSTUP}: {len(radky)} bytů, zlevněných {len(zlevnene)}, probíraných {len(probirane)}, "
          f"panel {len(panel)}, cihla {len(cihla)}, družstevní {len(druzstevni)}")


if __name__ == "__main__":
    main()
