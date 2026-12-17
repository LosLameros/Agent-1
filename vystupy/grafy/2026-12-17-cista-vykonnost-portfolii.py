"""Čistá výkonnost modelových portfolií Portu (1, 5, 10; CZK) v jednotném vzhledu Portu (podle vzor-take-two.png), CZ + SK.

1) „v roce 2026“: výkonnost od 31. 12. 2025 (přepočteno z kumulativní řady od 1. 1. 2018 jako (1+x)/(1+základ)−1),
2) „od roku 2018“: kumulativní výkonnost od 1. 1. 2018.
Data: `podklady/portfolia/cz-model-portfolia-1-5-10-2018-2026.csv` (dodal uživatel). Poslední den 17. 12. 2026 je u všech
tří portfolií shodný s 16. 12., proto grafy končí 16. 12. 2026.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-17-cista-vykonnost-portfolii.py
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-17-cista-vykonnost-portfolii"
KONEC = dt.date(2026, 12, 16)
BARVY = [pg.SVETLE_FIALOVA, pg.FIALOVA, pg.ZELENA]  # Portfolio 1, 5, 10
NBSP = pg.NBSP

data = [(dt.date.fromisoformat(r["datum"]), [float(r[k]) for k in ("portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct")])
        for r in csv.DictReader(open("podklady/portfolia/cz-model-portfolia-1-5-10-2018-2026.csv", encoding="utf-8"))
        if dt.date.fromisoformat(r["datum"]) <= KONEC]
zaklad_2025 = [v for d, v in data if d == dt.date(2025, 12, 31)][0]


def rebase(v, z):
    return [((1 + a / 100) / (1 + b / 100) - 1) * 100 for a, b in zip(v, z)]


ytd = [(d, rebase(v, zaklad_2025)) for d, v in data if d >= dt.date(2025, 12, 31)]
for nazev, serie in (("2026", ytd), ("2018", data)):
    with open(f"{ZAKLAD}-{nazev}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["datum", "portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct"])
        w.writerows([d.isoformat()] + [round(x, 4) for x in v] for d, v in serie)


def datum(x):
    return f"{x.day}.{NBSP}{x.month}.{NBSP}{x.year}"


def pct(v):
    return pg.cislo(v, 1, "%")


TEXTY = {
    "cs": dict(jazyk="cs", pripona="", rady=("Portfolio 1", "Portfolio 5", "Portfolio 10"),
               n2026="Čistá výkonnost portfolií od Portu v roce 2026", n2018="Čistá výkonnost portfolií od Portu od roku 2018",
               uvod="Zhodnocení modelových portfolií v CZK po poplatcích.",
               vety=lambda od, k: f"Od {od} do {datum(KONEC)} vzrostlo Portfolio 10 o {pct(k[2])}, Portfolio 5 o {pct(k[1])} "
                                  f"a Portfolio 1 o {pct(k[0])}."),
    "sk": dict(jazyk="sk", pripona="-sk", rady=("Portfólio 1", "Portfólio 5", "Portfólio 10"),
               n2026="Čistá výkonnosť portfólií od Portu v roku 2026", n2018="Čistá výkonnosť portfólií od Portu od roku 2018",
               uvod="Zhodnotenie modelových portfólií v CZK po poplatkoch.",
               vety=lambda od, k: f"Od {od} do {datum(KONEC)} vzrástlo Portfólio 10 o {pct(k[2])}, Portfólio 5 o {pct(k[1])} "
                                  f"a Portfólio 1 o {pct(k[0])}."),
}
for t in TEXTY.values():
    for rok, serie, osa, od in ((2026, ytd, (-5, 20, 5), dt.date(2025, 12, 31)), (2018, data, (-40, 140, 20), dt.date(2018, 1, 1))):
        d = [x for x, _ in serie]
        rady = {t["rady"][i]: [v[i] for _, v in serie] for i in range(3)}
        kon = [v[-1] for v in rady.values()]
        kw = dict(format_x="mesic-kratce", interval_mesicu=1) if rok == 2026 else dict(format_x="%Y", interval_let=1)
        fig = pg.spojnicovy(
            d, rady, osa_y=osa, jednotka="%", rozsah_x=(d[0], d[-1]), barvy=BARVY, popisky_konec=True, mista_konec=1,
            jednotka_konec="%", tloustka_cary=2.5, jazyk=t["jazyk"], zdroj="Graf: Portu",
            nadpis=t[f"n{rok}"], podnadpis=(t["uvod"], t["vety"](datum(od), kon)), **kw)
        print(pg.uloz(fig, f"{ZAKLAD}-{rok}{t['pripona']}.png", zvetseni=2))
