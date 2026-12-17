"""Čistá výkonnost modelových portfolií Portu (1, 5, 10; CZK) – dva grafy podle přílohy od uživatele, CZ + SK.

1) „v roce 2026“: výkonnost od 31. 12. 2025 (přepočteno z kumulativní řady od 1. 1. 2018 jako (1+x)/(1+základ)−1),
2) „od roku 2018“: kumulativní výkonnost od 1. 1. 2018.
Data: `podklady/portfolia/cz-model-portfolia-1-5-10-2018-2026.csv` (dodal uživatel). Poslední den 17. 12. 2026 je u všech
tří portfolií shodný s 16. 12., proto grafy končí 16. 12. 2026.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-17-cista-vykonnost-portfolii.py
"""
import csv
import datetime as dt
import sys

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-17-cista-vykonnost-portfolii"
KONEC = dt.date(2026, 12, 16)
BARVY = ["#1B1340", "#9B4DB5", pg.ZELENA]  # tmavě modrá, fialová, zelená podle přílohy
SIRKA, VYSKA = 1370, 760  # px při 200 dpi, při zvetseni=2 dvojnásobek

data = [(dt.date.fromisoformat(r["datum"]), [float(r[k]) for k in ("portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct")])
        for r in csv.DictReader(open("podklady/portfolia/cz-model-portfolia-1-5-10-2018-2026.csv", encoding="utf-8"))
        if dt.date.fromisoformat(r["datum"]) <= KONEC]
zaklad_2025 = [v for d, v in data if d == dt.date(2025, 12, 31)][0]


def rebase(v, z):
    return [((1 + a / 100) / (1 + b / 100) - 1) * 100 for a, b in zip(v, z)]


ytd = [(d, rebase(v, zaklad_2025)) for d, v in data if d >= dt.date(2025, 12, 31)]
with open(ZAKLAD + "-2026.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["datum", "portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct"])
    w.writerows([d.isoformat()] + [round(x, 4) for x in v] for d, v in ytd)
with open(ZAKLAD + "-2018.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["datum", "portfolio_1_pct", "portfolio_5_pct", "portfolio_10_pct"])
    w.writerows([d.isoformat()] + v for d, v in data)

TEXTY = {
    "cs": dict(jazyk="cs", pripona="", rady=("Portfolio od Portu 1", "Portfolio od Portu 5", "Portfolio od Portu 10"),
               n2026="Čistá výkonnost portfolií v roce 2026", n2018="Čistá výkonnost portfolií od roku 2018"),
    "sk": dict(jazyk="sk", pripona="-sk", rady=("Portfólio od Portu 1", "Portfólio od Portu 5", "Portfólio od Portu 10"),
               n2026="Čistá výkonnosť portfólií v roku 2026", n2018="Čistá výkonnosť portfólií od roku 2018"),
}


def osa_tvar(ax, dolni, horni, krok, levy, pravy):
    ax.set_ylim(dolni, horni)
    ax.set_xlim(levy, pravy)
    ax.set_yticks(range(int(dolni), int(horni) + 1, krok))
    ax.set_yticklabels([f"{v}{pg.NBSP}%".replace("-", pg.MINUS) for v in range(int(dolni), int(horni) + 1, krok)])
    ax.tick_params(axis="y", length=0, colors=pg.TEXT_SEDY, labelsize=pg.PISMO_OSA, pad=12)
    ax.tick_params(axis="x", length=0, colors=pg.TEXT_SEDY, labelsize=pg.PISMO_OSA, pad=16)
    ax.grid(axis="y", color=pg.MRIZKA, linewidth=1.4 * 72 / pg.DPI * 1.4)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.axhline(0, color="#000000", linewidth=1.6 * 72 / pg.DPI * 1.4, zorder=2)


def graf(rok, t):
    fig = plt.figure(figsize=(SIRKA / pg.DPI, VYSKA / pg.DPI), dpi=pg.DPI, facecolor=pg.POZADI)
    ax = fig.add_axes([150 / SIRKA, 125 / VYSKA, (1180 - 150) / SIRKA, (VYSKA - 125 - 160) / VYSKA])
    if rok == 2026:
        serie, nadpis = ytd, t["n2026"]
        osa_tvar(ax, -5, 20, 5, dt.date(2025, 12, 31), dt.date(2026, 12, 31))
        mesice = [dt.date(2026, m, 1) for m in range(1, 13)]
        ax.set_xticks(mesice)
        ax.set_xticklabels([pg.MESICE[t["jazyk"]][m.month - 1] for m in mesice])
        for tick in ax.xaxis.get_major_ticks():
            tick.tick1line.set_visible(False)
        fig.text(150 / SIRKA, 26 / VYSKA, "2026", fontsize=pg.PISMO_OSA, color=pg.TEXT_SEDY, ha="center", va="center")
    else:
        serie, nadpis = data, t["n2018"]
        osa_tvar(ax, -40, 140, 20, dt.date(2018, 1, 1), KONEC + dt.timedelta(days=10))
        roky = [dt.date(r, 1, 1) for r in range(2018, 2027)]
        ax.set_xticks(roky)
        ax.set_xticklabels([str(r.year) for r in roky])
    xs = [d for d, _ in serie]
    for i, barva in enumerate(BARVY):
        ys = [v[i] for _, v in serie]
        ax.plot(xs, ys, color=barva, linewidth=2.6 * 72 / pg.DPI * 1.4, solid_capstyle="round", zorder=3, clip_on=False)
        ax.annotate(pg.cislo(ys[-1], 1, "%"), (xs[-1], ys[-1]), xytext=(12, 0), textcoords="offset points",
                    color=barva, fontsize=pg.PISMO_LEGENDA, va="center", ha="left", annotation_clip=False)
    fig.text(0.5, 1 - 45 / VYSKA, nadpis, fontproperties=pg._TUCNE, fontsize=pg.PISMO_NADPIS, color=pg.TEXT_TMAVY,
             ha="center", va="center")
    handles = [Line2D([0], [0], color=c, linewidth=2.6 * 72 / pg.DPI * 1.4, solid_capstyle="round") for c in BARVY]
    fig.legend(handles, t["rady"], loc="center", bbox_to_anchor=(0.5, 1 - 100 / VYSKA), ncol=3, frameon=False,
               handlelength=1.1, handletextpad=0.6, columnspacing=2.4, prop={"size": pg.PISMO_LEGENDA},
               labelcolor=pg.TEXT_TMAVY)
    fig.text((SIRKA - 22) / SIRKA, 20 / VYSKA, "Graf: Portu", fontsize=pg.PISMO_ZDROJ, color=pg.TEXT_SEDY, ha="right", va="center")
    return fig


for t in TEXTY.values():
    for rok in (2026, 2018):
        cesta = pg.uloz(graf(rok, t), f"{ZAKLAD}-{rok}{t['pripona']}.png", zvetseni=2)
        print(cesta)
