"""Projekce růstu HDP na roky 2026 až 2028 (OECD Economic Outlook, prosinec 2026) – tři panely vodorovných sloupců. Portu design.

Data: převzato 1:1 z předlohy (graf v Portu vzhledu, hodnoty přečtené z popisků), neověřeno proti OECD. Řazeno podle
projekce na rok 2026; G20 a Svět jsou zvýrazněné řádky. Písmo o 2 body větší než dřív (kromě nadpisu), PNG 2740 px na šířku.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-04-oecd-projekce-hdp.py [cs|sk]
"""
import csv
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-04-oecd-projekce-hdp"
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"  # python3 … sk → slovenská verze (soubor …-sk.png)
TEXTY = {
    "cs": {"nadpis": "Projekce růstu HDP na roky 2026 až 2028", "zeme": "zeme_cs",
           "pod1": "Reálný růst HDP, meziročně v %.",
           "pod2": "Reálný růst je očištěný o inflaci, takže ukazuje skutečné zvýšení výkonu ekonomiky. Země jsou "
                   "seřazené podle projekce na rok 2026. Světová ekonomika má podle OECD růst stabilně kolem "
                   "3,2 až 3,3 %.",
           "zdroj": "Graf: Portu, zdroj: OECD Economic Outlook, prosinec 2026"},
    "sk": {"nadpis": "Projekcie rastu HDP na roky 2026 až 2028", "zeme": "zeme_sk",
           "pod1": "Reálny rast HDP, medziročne v %.",
           "pod2": "Reálny rast je očistený o infláciu, takže ukazuje skutočné zvýšenie výkonu ekonomiky. Krajiny sú "
                   "zoradené podľa projekcie na rok 2026. Svetová ekonomika má podľa OECD rásť stabilne okolo "
                   "3,2 až 3,3 %.",
           "zdroj": "Graf: Portu, zdroj: OECD Economic Outlook, december 2026"},
}
T = TEXTY[jazyk]
radky = list(csv.DictReader(open(ZAKLAD + ".csv", encoding="utf-8")))
ROKY = ("2026", "2027", "2028")
BARVY = (pg.FIALOVA, pg.ZELENA, pg.SVETLE_FIALOVA)
VYSKA_RADKU, VYSKA_SLOUPCE = 48, 26
PX_OSA, PX_HODNOTA, PX_LEGENDA, PX_ZDROJ = (f * pg.PT for f in (pg.PISMO_OSA, pg.PISMO_HODNOTA, pg.PISMO_LEGENDA, pg.PISMO_ZDROJ))
W, DPI = pg.SIRKA_PX, pg.DPI
L = pg.GRAF_LEVA - 80                       # levý okraj nadpisu a podnadpisu (stejný jako u grafů)
radky_pod, mezera = pg._zalom_podnadpis((T["pod1"], T["pod2"]), W - 2 * L)
Y_ROKY = 80 + (len(radky_pod) - 1) * pg.PODNADPIS_RADEK_PX + 66
Y_PRVNI = Y_ROKY + 34
Y_DOLE = Y_PRVNI + len(radky) * VYSKA_RADKU
Y_LEGENDA = Y_DOLE + 52
H = Y_LEGENDA + 30
NULA = (352, 700, 1040)                     # x nulové čáry v panelech 2026 / 2027 / 2028
JEDNOTKA = 34                               # px na 1 p. b.

fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor=pg.POZADI)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis("off")


def text(x, y, s, px, barva, font=None, **kw):
    return ax.text(x, y, s, fontsize=px / pg.PT, color=barva, fontproperties=font, **kw)


# nadpis a šedý podnadpis s tučnou první větou jako u ostatních grafů
text(L, 32, T["nadpis"], pg.PISMO_NADPIS * pg.PT, pg.TEXT_TMAVY, va="center")
for k, radek in enumerate(radky_pod):
    x = L
    for slovo, font in radek:
        text(x, 80 + k * pg.PODNADPIS_RADEK_PX, slovo, pg.PISMO_PODNADPIS * pg.PT,
             pg.TEXT_TMAVY if font is pg._TUCNE else pg.TEXT_SEDY, font, va="center_baseline")
        x += pg._sirka_textu(slovo, pg.PISMO_PODNADPIS * pg.PT, font) + mezera

# roky nad panely
for x0, rok, barva in zip(NULA, ROKY, BARVY):
    text(x0 + 130, Y_ROKY, rok, PX_OSA, barva, pg._TUCNE, ha="center", va="center_baseline")

# zvýrazněné řádky (G20, Svět) přes celou šířku, svislé nulové čáry panelů
for i, r in enumerate(radky):
    if r["zvyraznit"] == "1":
        ax.add_patch(Rectangle((L - 6, Y_PRVNI + i * VYSKA_RADKU), W - 2 * L + 12, VYSKA_RADKU,
                               facecolor="#ECEBF8", edgecolor="none", zorder=0))
for x0 in NULA:
    ax.plot([x0, x0], [Y_PRVNI, Y_DOLE], color="#C9CAD3", linewidth=1.5 / pg.PT, zorder=1)

for i, r in enumerate(radky):
    stred = Y_PRVNI + (i + 0.5) * VYSKA_RADKU
    zv = r["zvyraznit"] == "1"
    text(NULA[0] - 112, stred, r[T["zeme"]], PX_OSA, pg.FIALOVA if zv else pg.TEXT_TMAVY,
         pg._TUCNE if zv else None, ha="right", va="center_baseline", zorder=3)
    for x0, rok, barva in zip(NULA, ROKY, BARVY):
        v = float(r["hdp_" + rok])
        delka = abs(v) * JEDNOTKA
        zacatek = x0 - delka if v < 0 else x0
        ax.add_patch(FancyBboxPatch((zacatek, stred - VYSKA_SLOUPCE / 2), max(delka, 2), VYSKA_SLOUPCE,
                                    boxstyle="round,pad=0,rounding_size=3", facecolor=barva, edgecolor="none", zorder=2))
        text(x0 + 10 if v < 0 else x0 + delka + 10, stred, pg.cislo(v, 1, "%"), PX_HODNOTA, pg.TEXT_TMAVY,
             ha="left", va="center_baseline", zorder=3)

# legenda vlevo dole, zdroj vpravo
x = L + 3
for rok, barva in zip(ROKY, BARVY):
    ax.add_patch(FancyBboxPatch((x, Y_LEGENDA - pg.CTVEREC / 2), pg.CTVEREC, pg.CTVEREC,
                                boxstyle="round,pad=0,rounding_size=3", facecolor=barva, edgecolor="none"))
    t = text(x + pg.CTVEREC + 13, Y_LEGENDA, rok, PX_LEGENDA, pg.TEXT_TMAVY, va="center_baseline")
    x += pg.CTVEREC + 13 + t.get_window_extent(renderer=fig.canvas.get_renderer()).width + 37
zdroj = text(W - L, Y_LEGENDA, T["zdroj"], PX_ZDROJ, pg.TEXT_SEDY, ha="right", va="center_baseline")
if x - 37 > W - L - zdroj.get_window_extent(renderer=fig.canvas.get_renderer()).width:
    print("POZOR: legenda a zdroj se překrývají", file=sys.stderr)

fig.savefig(ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png", dpi=DPI * 2, facecolor=pg.POZADI)
