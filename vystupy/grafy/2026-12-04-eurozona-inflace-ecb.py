"""Inflace v eurozóně (HICP, meziročně) a depozitní sazba ECB, 1/2016 – 11/2026, v %. Nový design Portu, česky i slovensky.

Data: Trading Economics – ECCPEMUY (meziroční inflace HICP, měsíčně; listopad 2026 = předběžný odhad Eurostatu ze
1. 12. 2026: 3,7 %, říjen 4,0 %) a EUROAREADEPINTRAT (depozitní sazba ECB, schodovitě od data rozhodnutí; poslední bod
30. 11. 2026 jen prodlužuje platnou sazbu na konec grafu). Zavedené barvy: inflace zeleně, sazba fialově (jako vzor inflace).
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-04-eurozona-inflace-ecb.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-04-"
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"  # python3 … sk → slovenská verze (soubor …-sk.png)
N = " "

r = list(csv.DictReader(open(ZAKLAD + "eurozona-inflace.csv", encoding="utf-8")))
mesice = [dt.date.fromisoformat(x["mesic_konec"]) for x in r]
inflace = [float(x["hicp_mezirocne_pct"]) for x in r]
r = list(csv.DictReader(open(ZAKLAD + "ecb-depozitni-sazba.csv", encoding="utf-8")))
dny = [dt.date.fromisoformat(x["datum"]) for x in r]
sazba = [float(x["depozitni_sazba_pct"]) for x in r]
i_max = max(range(len(inflace)), key=inflace.__getitem__)
assert (mesice[-1], inflace[-1], inflace[-2]) == (dt.date(2026, 11, 30), 3.7, 4.0)

TEXTY = {
    "cs": {"nadpis": "Inflace v eurozóně a depozitní sazba ECB",
           "pod1": f"Meziroční inflace (HICP) a depozitní sazba ECB v{N}%, 2016–2026.",
           "pod2": f"Inflace v listopadu podle předběžného odhadu zpomalila na 3,7{N}% z říjnových 4{N}%. Depozitní sazba je "
                   f"po dvou letošních zvýšeních na 2,5{N}%.",
           "inflace": "Inflace", "sazba": "Sazba ECB", "konec_i": "listopad", "konec_s": "sazba",
           "vrchol": "říjen 2022"},
    "sk": {"nadpis": "Inflácia v eurozóne a depozitná sadzba ECB",
           "pod1": f"Medziročná inflácia (HICP) a depozitná sadzba ECB v{N}%, 2016 – 2026.",
           "pod2": f"Inflácia v novembri podľa predbežného odhadu spomalila na 3,7{N}% zo 4{N}% v októbri. Depozitná sadzba "
                   f"je po dvoch tohtoročných zvýšeniach na 2,5{N}%.",
           "inflace": "Inflácia", "sazba": "Sadzba ECB", "konec_i": "november", "konec_s": "sadzba",
           "vrchol": "október 2022"},
}[jazyk]

fig = pg.spojnicovy(
    mesice, {TEXTY["inflace"]: inflace, TEXTY["sazba"]: (dny, sazba)},
    osa_y=(-2, 12, 2), jednotka="%", format_x="%Y", rozsah_x=(dt.date(2016, 1, 1), dt.date(2026, 11, 30)),
    schody=(TEXTY["sazba"],), barvy=[pg.ZELENA, pg.FIALOVA], tloustka_cary=3,
    zdroj="Graf: Portu, zdroj: Eurostat, ECB, Trading Economics",
    nadpis=TEXTY["nadpis"], podnadpis=(TEXTY["pod1"], TEXTY["pod2"]), jazyk=jazyk)
ax = fig.axes[0]
pos = ax.get_position()
ax.set_position([pos.x0, pos.y0, pos.width - pg._fx(190), pos.height])  # místo vpravo na koncové popisky


def popisek(x, y, hodnota, text, barva, dolu=0):
    """Tučná hodnota v barvě řady a pod ní šedě upřesnění (styl vyznačených bodů v novém designu)."""
    ax.plot([x], [y], marker="o", markersize=9 / pg.PT, color=barva, zorder=10, clip_on=False)
    ax.annotate(pg.cislo(hodnota, 1, "%"), (x, y), xytext=(14 / pg.PT, (4 - dolu) / pg.PT), textcoords="offset points",
                ha="left", va="baseline", fontsize=pg.PISMO_HODNOTA * 1.1, color=barva, fontproperties=pg._TUCNE,
                annotation_clip=False)
    ax.annotate(text, (x, y), xytext=(14 / pg.PT, (-22 - dolu) / pg.PT), textcoords="offset points", ha="left",
                va="baseline", fontsize=pg.PISMO_HODNOTA * 0.9, color=pg.TEXT_SEDY, annotation_clip=False)


popisek(mesice[-1], inflace[-1], inflace[-1], TEXTY["konec_i"], pg.ZELENA)
popisek(dny[-1], sazba[-1], sazba[-1], TEXTY["konec_s"], pg.FIALOVA, dolu=8)
# vyznačené maximum inflace: bod, nad ním tučně hodnota a šedě měsíc
ax.plot([mesice[i_max]], [inflace[i_max]], marker="o", markersize=9 / pg.PT, color=pg.ZELENA, zorder=10)
ax.annotate(pg.cislo(inflace[i_max], 1, "%"), (mesice[i_max], inflace[i_max]), xytext=(0, 40 / pg.PT),
            textcoords="offset points", ha="center", va="baseline", fontsize=pg.PISMO_HODNOTA * 1.1, color=pg.ZELENA,
            fontproperties=pg._TUCNE)
ax.annotate(TEXTY["vrchol"], (mesice[i_max], inflace[i_max]), xytext=(0, 18 / pg.PT), textcoords="offset points",
            ha="center", va="baseline", fontsize=pg.PISMO_HODNOTA * 0.9, color=pg.TEXT_SEDY)
pg.uloz(fig, ZAKLAD + "eurozona-inflace-ecb" + ("" if jazyk == "cs" else "-sk") + ".png", zvetseni=2)
