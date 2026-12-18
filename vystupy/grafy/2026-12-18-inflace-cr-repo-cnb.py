"""Inflace v Česku a repo sazba ČNB, 1/2016 – 12/2026, v %. Design Portu (jako graf eurozóna + ECB), CZ + SK.

Data: ČSÚ DataStat CEN0101HT02 (meziroční inflace, měsíčně; listopad 2026 = 2,4 %), ČNB historie 2T repo sazby
(sazba platná od data změny; 4,00 % od 6. 11. 2026, ČNB ji 17. 12. 2026 ponechala; poslední bod 31. 12. 2026 jen
prodlužuje platnou sazbu na konec grafu). Podkladová data: `2026-12-10-inflace-a-repo-sazba*.csv`.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-18-inflace-cr-repo-cnb.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-10-inflace-a-repo-sazba"
VYSTUP = "vystupy/grafy/2026-12-18-inflace-cr-repo-cnb"
ZACATEK, KONEC = dt.date(2016, 1, 1), dt.date(2026, 12, 31)
N = pg.NBSP
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"

mesice, inflace = [], []
for r in csv.DictReader(open(ZAKLAD + ".csv", encoding="utf-8")):
    if r["mezirocni_inflace_pct"] and r["mesic"] >= "2016-01":
        y, m = map(int, r["mesic"].split("-"))
        mesice.append(dt.date(y, m, 15)); inflace.append(float(r["mezirocni_inflace_pct"]))
assert (mesice[-1], inflace[-1]) == (dt.date(2026, 11, 15), 2.4)

zmeny = [(dt.date.fromisoformat(r["platna_od"]), float(r["repo_sazba_pct"])) for r in
         csv.DictReader(open(ZAKLAD + "-repo-zmeny.csv", encoding="utf-8"))]
repo_x, repo = [ZACATEK], [[s for d, s in zmeny if d <= ZACATEK][-1]]
for d, s in zmeny:
    if ZACATEK < d <= KONEC:
        repo_x.append(d); repo.append(s)
repo_x.append(KONEC); repo.append(repo[-1])
assert repo[-1] == 4.0
with open(VYSTUP + ".csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["mesic", "mezirocni_inflace_pct"])
    w.writerows((d.strftime("%Y-%m"), v) for d, v in zip(mesice, inflace))
i_max = max(range(len(inflace)), key=inflace.__getitem__)
assert (mesice[i_max], inflace[i_max]) == (dt.date(2022, 9, 15), 18.0)

TEXTY = {
    "cs": {"nadpis": "Inflace v Česku a repo sazba ČNB", "inflace": "Meziroční inflace", "repo": "Repo sazba ČNB",
           "pod1": f"Meziroční inflace a dvoutýdenní repo sazba ČNB v{N}%.",
           "pod2": f"Inflace v listopadu zůstala na 2,4{N}%. ČNB 17.{N}12. ponechala repo sazbu na 4{N}%, kam ji zvýšila v listopadu.",
           "vrchol": "září 2022"},
    "sk": {"nadpis": "Inflácia v Česku a repo sadzba ČNB", "inflace": "Medziročná inflácia", "repo": "Repo sadzba ČNB",
           "pod1": f"Medziročná inflácia a dvojtýždňová repo sadzba ČNB v{N}%.",
           "pod2": f"Inflácia v novembri zostala na 2,4{N}%. ČNB 17.{N}12. ponechala repo sadzbu na 4{N}%, kam ju zvýšila v novembri.",
           "vrchol": "september 2022"},
}[jazyk]

pg.PISMO_LEGENDA *= 0.92
pg.PISMO_ZDROJ *= 0.92
fig = pg.spojnicovy(
    mesice, {TEXTY["inflace"]: inflace, TEXTY["repo"]: (repo_x, repo)},
    osa_y=(0, 20, 4), jednotka="%", format_x="%Y", rozsah_x=(ZACATEK, KONEC), schody=(TEXTY["repo"],),
    barvy=[pg.ZELENA, pg.FIALOVA], tloustka_cary=3, zdroj="Graf: Portu, zdroj: ČSÚ, ČNB, Trading Economics",
    nadpis=TEXTY["nadpis"], podnadpis=(TEXTY["pod1"], TEXTY["pod2"]), jazyk=jazyk)
ax = fig.axes[0]
pos = ax.get_position()
ax.set_position([pos.x0, pos.y0, pos.width - pg._fx(190), pos.height])


def koncovy(x, y, hodnota, mista, barva):
    ax.plot([x], [y], marker="o", markersize=9 / pg.PT, color=barva, zorder=10, clip_on=False)
    ax.annotate(pg.cislo(hodnota, mista, "%"), (x, y), xytext=(14 / pg.PT, -4 / pg.PT), textcoords="offset points",
                ha="left", va="center", fontsize=pg.PISMO_HODNOTA * 1.1, color=barva, fontproperties=pg._TUCNE,
                annotation_clip=False)


koncovy(mesice[-1], inflace[-1], inflace[-1], 1, pg.ZELENA)
koncovy(repo_x[-1], repo[-1], repo[-1], 0, pg.FIALOVA)
x, y = mesice[i_max], inflace[i_max]
ax.plot([x], [y], marker="o", markersize=9 / pg.PT, color=pg.ZELENA, zorder=10)
ax.annotate(pg.cislo(y, 0, "%"), (x, y), xytext=(-14 / pg.PT, 0), textcoords="offset points", ha="right", va="center",
            fontsize=pg.PISMO_HODNOTA * 1.1, color=pg.ZELENA, fontproperties=pg._TUCNE)
ax.annotate(TEXTY["vrchol"], (x, y), xytext=(-(14 + 80) / pg.PT, 0), textcoords="offset points", ha="right",
            va="center", fontsize=pg.PISMO_HODNOTA * 0.95, color=pg.TEXT_SEDY)
print(pg.uloz(fig, VYSTUP + ("" if jazyk == "cs" else "-sk") + ".png", zvetseni=2))
