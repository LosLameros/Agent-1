"""Vývoj modelových Portfolií od Portu od začátku roku 2026 (Portfolio 1, 5 a 10, v CZK), 31. 12. 2025 – 16. 12. 2026. CZ + SK.

Data: výkonnost modelových portfolií v CZK dodal uživatel (denní kumulativní zhodnocení v %), podklad
`podklady/portfolia/cz-model-portfolia-1-5-10-2026.csv`. Poslední dodaný den 17. 12. 2026 má u všech tří portfolií
stejné hodnoty jako 16. 12. (pravděpodobně ještě nedoplněno), proto graf končí 16. 12. 2026.
Styl podle předlohy od uživatele: šedý podnadpis bez tučného úvodu, osa −5 až 20 %, měsíční popisky osy bez roku,
barevné koncové popisky, zdroj „Graf: Portu“ a poznámka o výkonnosti klientských portfolií pod grafem.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-17-vyvoj-modelovych-portfolii.py
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-17-vyvoj-modelovych-portfolii"
KONEC = dt.date(2026, 12, 16)
TMAVA = "#1B1340"  # tmavě modrá první řady podle předlohy
NBSP = " "

d, p1, p5, p10 = [], [], [], []
for r in csv.DictReader(open("podklady/portfolia/cz-model-portfolia-1-5-10-2026.csv", encoding="utf-8")):
    datum = dt.date.fromisoformat(r["datum"])
    if datum <= KONEC:
        d.append(datum)
        p1.append(float(r["portfolio_1_pct"]))
        p5.append(float(r["portfolio_5_pct"]))
        p10.append(float(r["portfolio_10_pct"]))

with open(ZAKLAD + ".csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["datum", "portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct"])
    w.writerows(zip(d, p1, p5, p10))


def datum(x):
    return f"{x.day}.{NBSP}{x.month}.{NBSP}{x.year}"


TEXTY = {
    "cs": dict(
        nadpis="Vývoj modelových Portfolií od Portu od začátku roku",
        podnadpis=f"Zhodnocení v CZK od {datum(d[0])} do {datum(d[-1])}, v %",
        rady=("Portfolio 1", "Portfolio 5", "Portfolio 10"),
        poznamka="* Výkonnost portfolií našich klientů se od těch modelových může lišit. Závisí na přesném začátku "
                 "investování, vkladech a výběrech peněz, obchodních dnech a poplatcích za správu. Výkonnost "
                 "zobrazená v grafu je po započtení poplatku ve výši 1 % ročně.",
        pripona="", jazyk="cs"),
    "sk": dict(
        nadpis="Vývoj modelových Portfólií od Portu od začiatku roka",
        podnadpis=f"Zhodnotenie v CZK od {datum(d[0])} do {datum(d[-1])}, v %",
        rady=("Portfólio 1", "Portfólio 5", "Portfólio 10"),
        poznamka="* Výkonnosť portfólií našich klientov sa môže od tých modelových líšiť. Závisí od presného začiatku "
                 "investovania, vkladov a výberov peňazí, obchodných dní a poplatkov za správu. Výkonnosť "
                 "v grafe je po zarátaní poplatku vo výške 1 % ročne.",
        pripona="-sk", jazyk="sk"),
}
for t in TEXTY.values():
    fig = pg.spojnicovy(
        d, dict(zip(t["rady"], (p1, p5, p10))), osa_y=(-5, 20, 5), jednotka="%", format_x="mesic-kratce",
        interval_mesicu=1, rozsah_x=(d[0], d[-1]), barvy=[TMAVA, pg.ZELENA, pg.FIALOVA], popisky_konec=True,
        mista_konec=1, jednotka_konec="%", tloustka_cary=2.5, jazyk=t["jazyk"], zdroj="Graf: Portu",
        nadpis=t["nadpis"], podnadpis=t["podnadpis"], poznamka=t["poznamka"])
    pg.uloz(fig, f"{ZAKLAD}{t['pripona']}.png", zvetseni=2)
