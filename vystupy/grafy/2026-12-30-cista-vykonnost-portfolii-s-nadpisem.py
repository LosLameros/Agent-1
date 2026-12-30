"""Čistá výkonnost portfolií 1, 5 a 10 (CZK) s nadpisem, podnadpisem a poznámkou podle vzoru od uživatele, jen CZ.

Data: CSV vytvořená skriptem 2026-12-30-cista-vykonnost-portfolii.py (do 29. 12. 2026).
Spouštěj z kořene: python3 vystupy/grafy/2026-12-30-cista-vykonnost-portfolii-s-nadpisem.py
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import matplotlib  # noqa: E402
import portu_grafy as pg  # noqa: E402

matplotlib.rcParams["svg.fonttype"] = "path"  # písmo v křivkách, SVG vypadá všude stejně
ZAKLAD = "vystupy/grafy/2026-12-30-cista-vykonnost-portfolii"
TMAVA = "#1B1340"  # tmavá fialová ze vzoru
N = pg.NBSP
POZNAMKA = (f"* Výkonnost portfolií našich klientů se od těch modelových může lišit. Závisí na{N}přesném začátku investování, "
            f"vkladech a{N}výběrech peněz, obchodních dnech a{N}poplatcích za{N}správu. Výkonnost zobrazená v{N}grafu je "
            f"po{N}započtení poplatku ve{N}výši 1{N}%{N}ročně.")

for rok, nadpis, od, osa, kw in (
        ("2026", "Čistá výkonnost portfolií od Portu v roce 2026", "31. 12. 2025", (-5, 20, 5),
         dict(format_x="mesic-kratce", interval_mesicu=1)),
        ("2018", "Čistá výkonnost portfolií od Portu od roku 2018", "31. 12. 2017", (-40, 140, 20),
         dict(format_x="%Y", interval_let=1))):
    r = list(csv.DictReader(open(f"{ZAKLAD}-{rok}.csv", encoding="utf-8")))
    d = [dt.date.fromisoformat(x["datum"]) for x in r]
    rady = {f"Portfolio {p}": [float(x[f"portfolio_{p}_pct"]) for x in r] for p in (1, 5, 10)}
    print(rok, d[0], d[-1], {k: round(v[-1], 2) for k, v in rady.items()})
    for pripona in ("png", "svg"):
        fig = pg.spojnicovy(d, rady, osa_y=osa, jednotka="%", rozsah_x=(d[0], d[-1]), popisky_konec=True, mista_konec=1,
                            konec_tucne=True, barvy=[TMAVA, pg.ZELENA, pg.FIALOVA], jednotka_konec="%",
                            tloustka_cary=3.5 if rok == "2026" else 2.5, zdroj="Graf: Portu", nadpis=nadpis,
                            podnadpis=("", f"Zhodnocení v CZK od {od} do 29. 12. 2026, v %".replace(" ", N)), poznamka=POZNAMKA, **kw)
        pg.uloz(fig, f"{ZAKLAD}-{rok}-s-nadpisem.{pripona}", zvetseni=4)
