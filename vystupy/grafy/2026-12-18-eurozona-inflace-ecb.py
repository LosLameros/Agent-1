"""Inflace v eurozóně (HICP, meziročně) a depozitní sazba ECB, 1/2016 – 12/2026, v %. Nový design Portu, česky i slovensky.

Data: Trading Economics – ECCPEMUY (meziroční inflace HICP, měsíčně; listopad 2026 = předběžný odhad Eurostatu ze
1. 12. 2026: 3,7 %, říjen 4,0 %) a EUROAREADEPINTRAT (depozitní sazba ECB, schodovitě od data rozhodnutí; zvýšení na 2,75 % 17. 12. 2026;
poslední bod 31. 12. 2026 jen prodlužuje platnou sazbu na konec grafu). Zavedené barvy: inflace zeleně, sazba fialově (jako vzor inflace).
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-18-eurozona-inflace-ecb.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-18-"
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
           "pod1": f"Meziroční inflace (HICP) a depozitní sazba ECB v{N}%.",
           "pod2": f"Inflace v listopadu zpomalila na 3,7{N}%. ECB 17.{N}12. potřetí v letošním roce zvýšila depozitní "
                   f"sazbu, a to na 2,75{N}%.",
           "inflace": "Meziroční inflace", "sazba": "Depozitní sazba ECB", "vrchol": "říjen 2022"},
    "sk": {"nadpis": "Inflácia v eurozóne a depozitná sadzba ECB",
           "pod1": f"Medziročná inflácia (HICP) a depozitná sadzba ECB v{N}%.",
           "pod2": f"Inflácia v novembri spomalila na 3,7{N}%. ECB 17.{N}12. tretíkrát v tomto roku zvýšila depozitnú "
                   f"sadzbu, a to na 2,75{N}%.",
           "inflace": "Medziročná inflácia", "sazba": "Depozitná sadzba ECB", "vrchol": "október 2022"},
}[jazyk]

pg.PISMO_LEGENDA *= 0.92  # delší názvy řad + zdroj se jinak vedle sebe nevejdou
pg.PISMO_ZDROJ *= 0.92
fig = pg.spojnicovy(
    mesice, {TEXTY["inflace"]: inflace, TEXTY["sazba"]: (dny, sazba)},
    osa_y=(-2, 12, 2), jednotka="%", format_x="%Y", rozsah_x=(dt.date(2016, 1, 1), dt.date(2026, 12, 31)),
    schody=(TEXTY["sazba"],), barvy=[pg.ZELENA, pg.FIALOVA], tloustka_cary=3,
    zdroj="Graf: Portu, zdroj: Eurostat, ECB, Trading Economics",
    nadpis=TEXTY["nadpis"], podnadpis=(TEXTY["pod1"], TEXTY["pod2"]), jazyk=jazyk)
ax = fig.axes[0]
pos = ax.get_position()
ax.set_position([pos.x0, pos.y0, pos.width - pg._fx(190), pos.height])  # místo vpravo na koncové popisky


def popisek(x, y, hodnota, mista, barva):
    """Tučná hodnota v barvě řady vpravo od koncového bodu (bez doplňujícího popisku)."""
    ax.plot([x], [y], marker="o", markersize=9 / pg.PT, color=barva, zorder=10, clip_on=False)
    ax.annotate(pg.cislo(hodnota, mista, "%"), (x, y), xytext=(14 / pg.PT, -4 / pg.PT), textcoords="offset points",
                ha="left", va="center", fontsize=pg.PISMO_HODNOTA * 1.1, color=barva, fontproperties=pg._TUCNE,
                annotation_clip=False)


popisek(mesice[-1], inflace[-1], inflace[-1], 1, pg.ZELENA)
popisek(dny[-1], sazba[-1], sazba[-1], 2, pg.FIALOVA)
# vyznačené maximum inflace: bod, vlevo od něj šedě měsíc a tučně hodnota na jednom řádku
x, y = mesice[i_max], inflace[i_max]
ax.plot([x], [y], marker="o", markersize=9 / pg.PT, color=pg.ZELENA, zorder=10)
t = ax.annotate(pg.cislo(y, 1, "%"), (x, y), xytext=(-14 / pg.PT, 0), textcoords="offset points", ha="right",
                va="center", fontsize=pg.PISMO_HODNOTA * 1.1, color=pg.ZELENA, fontproperties=pg._TUCNE)
sirka_px = t.get_window_extent(renderer=fig.canvas.get_renderer()).width / (pg.DPI / 72) * pg.PT / pg.PT
ax.annotate(TEXTY["vrchol"], (x, y), xytext=(-(14 + sirka_px * 0 + 96) / pg.PT * 1.0, 0), textcoords="offset points",
            ha="right", va="center", fontsize=pg.PISMO_HODNOTA * 0.95, color=pg.TEXT_SEDY)
pg.uloz(fig, ZAKLAD + "eurozona-inflace-ecb" + ("" if jazyk == "cs" else "-sk") + ".png", zvetseni=2)
