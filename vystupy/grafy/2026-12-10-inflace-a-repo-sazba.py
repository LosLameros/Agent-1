"""Vývoj meziroční inflace ČR a dvoutýdenní repo sazby ČNB (1/2000 – 11/2026), data k 10. 12. 2026.

Data: ČSÚ DataStat, výběr CEN0101HT02 (přírůstek indexu spotřebitelských cen ke stejnému
měsíci předchozího roku, ukazatel 6134J05); ČNB, historie 2T repo sazby
(https://www.cnb.cz/cs/casto-kladene-dotazy/.galleries/vyvoj_repo_historie.txt).
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-10-inflace-a-repo-sazba.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZACATEK, KONEC = dt.date(2000, 1, 1), dt.date(2026, 12, 10)
ZAKLAD = "vystupy/grafy/2026-12-10-inflace-a-repo-sazba"

inflace_x, inflace = [], []
with open(ZAKLAD + ".csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["mezirocni_inflace_pct"]:
            r_, m_ = map(int, r["mesic"].split("-"))
            inflace_x.append(dt.date(r_, m_, 15))
            inflace.append(float(r["mezirocni_inflace_pct"]))

repo_x, repo = [], []
with open(ZAKLAD + "-repo-zmeny.csv", encoding="utf-8") as f:
    zmeny = [(dt.date.fromisoformat(r["platna_od"]), float(r["repo_sazba_pct"])) for r in csv.DictReader(f)]
platna = [s for d, s in zmeny if d <= ZACATEK][-1]
repo_x, repo = [ZACATEK], [platna]
for d, s in zmeny:
    if ZACATEK < d <= KONEC:
        repo_x.append(d)
        repo.append(s)
repo_x.append(KONEC)
repo.append(repo[-1])

TEXTY = {
    "cs": {"inflace": "Meziroční inflace", "repo": "2T repo sazba ČNB",
           "nadpis": "Vývoj meziroční inflace a dvoutýdenní reposazby ČNB"},
    "sk": {"inflace": "Medziročná inflácia", "repo": "2T repo sadzba ČNB",
           "nadpis": "Vývoj medziročnej inflácie a dvojtýždňovej repo sadzby ČNB"},
}
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"  # python3 … sk → slovenská verze (soubor …-sk.png)
T = TEXTY[jazyk]

fig = pg.spojnicovy(
    inflace_x,
    {T["inflace"]: (inflace_x, inflace), T["repo"]: (repo_x, repo)},
    osa_y=(-2, 20, 2), jednotka="%", barvy=[pg.ZELENA, pg.FIALOVA],
    format_x="%Y", interval_let=2, rozsah_x=(ZACATEK, KONEC),
    schody=(T["repo"],), popisky_konec=True,
    zdroj="Graf: Portu, zdroj: ČSÚ, ČNB",
    nadpis=None,  # bez nadpisu v obrázku (nadpis dává web)
)
pg.uloz(fig, ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png")
