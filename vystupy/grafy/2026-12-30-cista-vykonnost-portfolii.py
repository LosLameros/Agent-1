"""Čistá výkonnost modelových portfolií Portu (1, 5, 10; CZK) do prezentace, jen CZ, bez nadpisu (nadpis je ve snímku).

1) „-2026“: od 31. 12. 2025, přepočteno z kumulativní řady jako (1+x)/(1+základ)−1; 2) „-2018“: kumulativně od 1. 1. 2018.
Data: `podklady/portfolia/cz-model-portfolia-1-5-10-k-2026-12-30.csv` z XLSX od uživatele (PortuCZK_ModelPortfolios_43.xlsx,
list Cumulative return). Řádek 30. 12. je jen kopie 29. 12. (den ještě není doplněný), proto grafy končí 29. 12. 2026.
Výstup: PNG 5480 px na šířku a SVG (vektor). Spouštěj z kořene: python3 vystupy/grafy/2026-12-30-cista-vykonnost-portfolii.py
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import matplotlib  # noqa: E402
import portu_grafy as pg  # noqa: E402

matplotlib.rcParams["svg.fonttype"] = "path"  # písmo v křivkách, SVG vypadá všude stejně

ZAKLAD = "vystupy/grafy/2026-12-30-cista-vykonnost-portfolii"
KONEC, START_YTD = dt.date(2026, 12, 29), dt.date(2025, 12, 31)
KLICE = ("portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct")

data = [(dt.date.fromisoformat(r["datum"]), [float(r[k]) for k in KLICE])
        for r in csv.DictReader(open("podklady/portfolia/cz-model-portfolia-1-5-10-k-2026-12-30.csv", encoding="utf-8"))]
data = [x for x in data if x[0] <= KONEC]
z = dict(data)[START_YTD]
ytd = [(d, [((1 + a / 100) / (1 + b / 100) - 1) * 100 for a, b in zip(v, z)]) for d, v in data if d >= START_YTD]

for nazev, serie, osa, kw in (("2026", ytd, (-5, 20, 5), dict(format_x="mesic-kratce", interval_mesicu=1)),
                              ("2018", data, (-40, 140, 20), dict(format_x="%Y", interval_let=1))):
    with open(f"{ZAKLAD}-{nazev}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["datum", *KLICE])
        w.writerows([d.isoformat()] + [round(x, 4) for x in v] for d, v in serie)
    d = [x for x, _ in serie]
    rady = {f"Portfolio {p}": [v[i] for _, v in serie] for i, p in enumerate((1, 5, 10))}
    print(nazev, {k: round(v[-1], 2) for k, v in rady.items()})
    for pripona in ("png", "svg"):
        fig = pg.spojnicovy(d, rady, osa_y=osa, jednotka="%", rozsah_x=(d[0], d[-1]), popisky_konec=True, mista_konec=1,
                            barvy=[pg.SVETLE_FIALOVA, pg.FIALOVA, pg.ZELENA], jednotka_konec="%", tloustka_cary=2.5,
                            zdroj="", **kw)
        pg.uloz(fig, f"{ZAKLAD}-{nazev}.{pripona}", zvetseni=4)
