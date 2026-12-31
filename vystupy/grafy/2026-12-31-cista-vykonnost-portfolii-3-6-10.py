"""Čistá výkonnost portfolií 3, 6 a 10 (CZK) v roce 2026 a od roku 2018 do 30. 12. 2026, s nadpisem podle vzoru, jen CZ.

Data (podklady/portfolia/):
- od 1. 1. 2026 (ten den = 0 %): PortuCZK_ModelPortfolios_44.xlsx, list Cumulative return (soubor počítá od 31. 12. 2025). Řádek 31. 12. je jen kopie
  30. 12. (den ještě není doplněný), proto grafy končí 30. 12.
- od 1. 1. 2018 (ten den = 0 %): soubor _44 historii nemá, řada je z _43 do 29. 12. a den 30. 12. je dopočtený denním výnosem ze souboru _44
  (v _43 je 30. 12. jen kopie 29. 12.).
Spouštěj z kořene: python3 vystupy/grafy/2026-12-31-cista-vykonnost-portfolii-3-6-10.py
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import matplotlib  # noqa: E402
import portu_grafy as pg  # noqa: E402

matplotlib.rcParams["svg.fonttype"] = "path"  # písmo v křivkách, SVG vypadá všude stejně
ZAKLAD = "vystupy/grafy/2026-12-31-cista-vykonnost-portfolii-3-6-10"
KONEC, DEN = dt.date(2026, 12, 30), dt.timedelta(days=1)
PORTFOLIA = (3, 6, 10)
TMAVA = "#1B1340"  # tmavá fialová ze vzoru
N = pg.NBSP
POZNAMKA = (f"* Výkonnost portfolií našich klientů se od těch modelových může lišit. Závisí na{N}přesném začátku investování, "
            f"vkladech a{N}výběrech peněz, obchodních dnech a{N}poplatcích za{N}správu. Výkonnost zobrazená v{N}grafu je "
            f"po{N}započtení poplatku ve{N}výši 1{N}%{N}ročně.")


def nacti(soubor):
    with open(f"podklady/portfolia/{soubor}", encoding="utf-8") as f:
        return {dt.date.fromisoformat(r["datum"]): [float(r[f"portfolio_{p}_pct"]) for p in PORTFOLIA] for r in csv.DictReader(f)}


letos = {d: v for d, v in nacti("cz-model-portfolia-3-6-10-2026-k-2026-12-31.csv").items() if d <= KONEC}
dlouha = {d: v for d, v in nacti("cz-model-portfolia-3-6-10-2018-k-2026-12-30.csv").items() if d < KONEC}
dlouha[KONEC] = [((1 + x / 100) * (1 + b / 100) / (1 + a / 100) - 1) * 100
                 for x, a, b in zip(dlouha[KONEC - DEN], letos[KONEC - DEN], letos[KONEC])]

def od_data(rada, start):
    """Řada od daného dne, ten den = 0 %, aby graf seděl s nadpisem."""
    return {d: [((1 + x / 100) / (1 + z / 100) - 1) * 100 for x, z in zip(v, rada[start])] for d, v in rada.items() if d >= start}


letos, dlouha = od_data(letos, dt.date(2026, 1, 1)), od_data(dlouha, dt.date(2018, 1, 1))

for rok, rada, nadpis, od, osa, kw in (
        ("2026", letos, "Čistá výkonnost portfolií od Portu v roce 2026", "1. 1. 2026", (-5, 20, 5),
         dict(format_x="mesic-kratce", interval_mesicu=1)),
        ("2018", dlouha, "Čistá výkonnost portfolií od Portu od roku 2018", "1. 1. 2018", (-40, 140, 20),
         dict(format_x="%Y", interval_let=1))):
    d = sorted(rada)
    with open(f"{ZAKLAD}-{rok}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["datum", *(f"portfolio_{p}_pct" for p in PORTFOLIA)])
        w.writerows([x.isoformat()] + [round(h, 3) for h in rada[x]] for x in d)
    rady = {f"Portfolio {p}": [rada[x][i] for x in d] for i, p in enumerate(PORTFOLIA)}
    print(rok, d[0], d[-1], {k: (round(v[-1], 3), "min", round(min(v), 2), "max", round(max(v), 2)) for k, v in rady.items()})
    for pripona in ("png", "svg"):
        fig = pg.spojnicovy(d, rady, osa_y=osa, jednotka="%", rozsah_x=(d[0], d[-1]), popisky_konec=True, mista_konec=1,
                            konec_tucne=True, barvy=[TMAVA, pg.ZELENA, pg.FIALOVA], jednotka_konec="%",
                            tloustka_cary=3.5 if rok == "2026" else 2.5, zdroj="Graf: Portu", nadpis=nadpis,
                            podnadpis=("", f"Zhodnocení v CZK od {od} do 30. 12. 2026, v %".replace(" ", N)),
                            poznamka=POZNAMKA, **kw)
        pg.uloz(fig, f"{ZAKLAD}-{rok}.{pripona}", zvetseni=4)
