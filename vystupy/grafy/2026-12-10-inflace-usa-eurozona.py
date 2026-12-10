"""Meziroční inflace v USA a eurozóně (12/2016 – 11/2026), data k 10. 12. 2026.

Data: USA – BLS, CPI-U bez sezónního očištění, meziroční změna (do 9/2026 shodné s FRED CPIAUCNS a
Trading Economics); údaj za říjen 2026 BLS nezveřejnil (sběr dat zasáhl shutdown), listopadový údaj
vychází 10. 12. 2026 odpoledne. Eurozóna – Eurostat, HICP (prc_hicp_minr, unit=RCH_A,
coicop18=TOTAL, geo=EA); listopad 2026 je předběžný odhad (flash z 1. 12. 2026).
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-10-inflace-usa-eurozona.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZACATEK, KONEC = dt.date(2016, 12, 1), dt.date(2026, 12, 1)
ZAKLAD = "vystupy/grafy/2026-12-10-inflace-usa-eurozona"

TEXTY = {
    "cs": {"usa": "USA", "ez": "Eurozóna",
           "zdroj": "Eurozóna 11/26 odhad, USA 10/26 bez dat. Graf: Portu, zdroj: BLS, Eurostat"},
    "sk": {"usa": "USA", "ez": "Eurozóna",
           "zdroj": "Eurozóna 11/26 odhad, USA 10/26 bez dát. Graf: Portu, zdroj: BLS, Eurostat"},
}
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"
T = TEXTY[jazyk]

rady = {T["usa"]: ([], []), T["ez"]: ([], [])}
with open(ZAKLAD + ".csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rok, mesic = map(int, r["mesic"].split("-"))
        datum = dt.date(rok, mesic, 15)
        if datum < ZACATEK:
            continue
        for nazev, sloupec in ((T["usa"], "usa_cpi_mezirocne_pct"), (T["ez"], "eurozona_hicp_mezirocne_pct")):
            if r[sloupec]:
                rady[nazev][0].append(datum)
                rady[nazev][1].append(float(r[sloupec]))

fig = pg.spojnicovy(
    rady[T["usa"]][0], rady,
    osa_y=(-2, 12, 2), jednotka="%",
    format_x="%Y", interval_let=2, rozsah_x=(ZACATEK, KONEC), popisky_konec=True,
    zdroj=T["zdroj"],
)
pg.uloz(fig, ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png")
