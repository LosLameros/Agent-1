"""S&P 500 (s reinvestovanými dividendami) a zlato v USD za 100 let: hodnota 100 USD z konce roku 1926. CZ + SK.

Data (podklady v `podklady/zlato-sp500/`):
- S&P 500: do konce roku 1988 Shillerova měsíční data (měsíční průměr indexu + roční dividenda; celkový výnos
  = reinvestované dividendy po 1/12 ročně), od prosince 1988 měsíční uzávěry S&P 500 Total Return (Yahoo Finance,
  ^SP500TR), napojené na Shillerovu řadu v prosinci 1988. Poslední bod 7. 12. 2026: Yahoo (30. 11.) upraveno o pohyb
  indexu SPX z Trading Economics (7. 12.), dividendy za týden se nepočítají.
- Zlato: do ledna 1934 úřední cena 20,67 USD, od února 1934 do prosince 1967 úřední cena 35 USD (cena byla pevně daná
  státem), od roku 1968 měsíční ceny zlata (datasets/gold-prices, průměry měsíců); 30. 11. a 7. 12. 2026 spot XAUUSD
  z Trading Economics.
Logaritmická osa y (jinak by zlato u S&P splynulo s nulou). Ceny v nominálních dolarech bez očištění o inflaci.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-08-sp500-vs-zlato-100-let.py
"""
import csv
import datetime as dt
import json
import math
import sys

import matplotlib.dates as mdates

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

P = "podklady/zlato-sp500/"
ZAKLAD = "vystupy/grafy/2026-12-08-sp500-vs-zlato-100-let"
NBSP = " "
START = dt.date(1926, 12, 1)

# --- S&P 500 total return -------------------------------------------------------
shiller = [r for r in csv.DictReader(open(P + "sp500-shiller-mesicne.csv", encoding="utf-8"))]
tr, prev_p = {}, None
for r in shiller:
    d = dt.date.fromisoformat(r["Date"])
    p = float(r["SP500"])
    if prev_p is not None and d >= START and r["Dividend"]:
        tr[d] = tr[prev_d] * (p + float(r["Dividend"]) / 12) / prev_p if prev_d in tr else None
    if d == START:
        tr[d] = 100.0
    prev_p, prev_d = p, d
yj = json.load(open(P + "yahoo-sp500tr-mesicne.json"))["chart"]["result"][0]
yahoo = {dt.date.fromtimestamp(t).replace(day=1): c for t, c in zip(yj["timestamp"], yj["indicators"]["quote"][0]["close"]) if c}
LINK = dt.date(1988, 12, 1)
faktor = tr[LINK] / yahoo[LINK]
sp = {d: v for d, v in tr.items() if d < LINK}
sp.update({d: c * faktor for d, c in yahoo.items() if d >= LINK})
POSLEDNI = dt.date(2026, 12, 7)
sp_konec_nov = sp[dt.date(2026, 11, 1)]
sp[POSLEDNI] = sp_konec_nov * 7222.5396 / 7344.72658           # SPX 7. 12. / 30. 11. 2026 (Trading Economics)
del sp[dt.date(2026, 11, 1)]
sp[dt.date(2026, 11, 30)] = sp_konec_nov

# --- zlato ----------------------------------------------------------------------
gold_data = {dt.date.fromisoformat(r["Date"] + "-01"): float(r["Price"])
             for r in csv.DictReader(open(P + "zlato-mesicne-datasets.csv", encoding="utf-8"))}
gold = {}
d = START
while d <= dt.date(2026, 10, 1):
    if d < dt.date(1934, 2, 1):
        gold[d] = 20.67
    elif d < dt.date(1968, 1, 1):
        gold[d] = 35.0
    else:
        gold[d] = gold_data[d]
    d = d.replace(year=d.year + (d.month == 12), month=d.month % 12 + 1)
gold[dt.date(2026, 11, 30)] = 3627.0
gold[POSLEDNI] = 3780.72
g_index = {d: v / 20.67 * 100 for d, v in gold.items()}

# jednotná měsíční osa: S&P v prvním dni měsíce (kromě dvou posledních bodů)
datumy = sorted(set(sp) & set(g_index))
spv = [sp[d] for d in datumy]
gv = [g_index[d] for d in datumy]
roky = (POSLEDNI - START).days / 365.25
cagr_sp = (spv[-1] / 100) ** (1 / roky) - 1
cagr_g = (gv[-1] / 100) ** (1 / roky) - 1
with open(ZAKLAD + ".csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["datum", "sp500_total_return_index", "zlato_index", "zlato_usd"])
    for d, a, b in zip(datumy, spv, gv):
        w.writerow([d.isoformat(), round(a, 2), round(b, 2), round(gold[d], 2)])
print("S&P TR", round(spv[-1]), "zlato", round(gv[-1]), "CAGR S&P", round(cagr_sp * 100, 2), "zlato", round(cagr_g * 100, 2),
      "roky", round(roky, 2))


def tis(v):
    return pg.cislo(v, 0).replace(NBSP, NBSP)


TEXTY = {
    "cs": dict(nadpis="Za 100 let S&P 500 s přehledem porazil zlato",
               tucne=f"Hodnota 100{NBSP}USD z konce roku 1926 do 7.{NBSP}12.{NBSP}2026 (logaritmická osa).",
               sede=(f"S&P 500 s reinvestovanými dividendami vzrostl na {tis(spv[-1])}{NBSP}USD "
                     f"({pg.cislo(cagr_sp * 100, 1, '%')} ročně), zlato na {tis(gv[-1])}{NBSP}USD "
                     f"({pg.cislo(cagr_g * 100, 1, '%')} ročně). Do roku 1971 byla cena zlata pevně daná státem. "
                     f"Minulé výnosy nejsou zárukou budoucích."),
               rady=("S&P 500", "Zlato"), konec="USD", zdroj="Graf: Portu, zdroj: Yahoo Finance, Shiller, Trading Economics",
               pripona="", jazyk="cs"),
    "sk": dict(nadpis="Za 100 rokov S&P 500 s prehľadom porazil zlato",
               tucne=f"Hodnota 100{NBSP}USD z konca roka 1926 do 7.{NBSP}12.{NBSP}2026 (logaritmická os).",
               sede=(f"S&P 500 s reinvestovanými dividendami vzrástol na {tis(spv[-1])}{NBSP}USD "
                     f"({pg.cislo(cagr_sp * 100, 1, '%')} ročne), zlato na {tis(gv[-1])}{NBSP}USD "
                     f"({pg.cislo(cagr_g * 100, 1, '%')} ročne). Do roku 1971 bola cena zlata pevne daná štátom. "
                     f"Minulé výnosy nie sú zárukou budúcich."),
               rady=("S&P 500", "Zlato"), konec="USD", zdroj="Graf: Portu, zdroj: Yahoo Finance, Shiller, Trading Economics",
               pripona="-sk", jazyk="sk"),
}

for t in TEXTY.values():
    fig, ax = pg._platno(pg.GRAF_DOLNI_1RADEK, nadpis=t["nadpis"], podnadpis=(t["tucne"], t["sede"]))
    KONEC_MISTO = 230   # px vpravo na koncové popisky
    pos = ax.get_position()
    ax.set_position([pos.x0, pos.y0, pg._fx(pg.GRAF_PRAVA - pg.GRAF_LEVA - KONEC_MISTO), pos.height])
    ax.set_yscale("log")
    horni = 10 ** math.ceil(math.log10(max(spv)))
    ax.set_ylim(30, horni)
    ticks = [10 ** k for k in range(2, int(math.log10(horni)) + 1)]
    ax.set_yticks(ticks)
    ax.set_yticklabels([pg.cislo(v, 0) for v in ticks])
    ax.minorticks_off()
    for tl in ax.get_yticklabels():
        tl.set_horizontalalignment("right")
    ax.tick_params(axis="y", pad=(pg.GRAF_LEVA - pg.POPISKY_Y_PRAVA) / pg.PT)
    renderer = fig.canvas.get_renderer()
    fig.canvas.draw()
    leva = max(pg.GRAF_LEVA, max(tl.get_window_extent(renderer).width for tl in ax.get_yticklabels()) + 31)
    ax.set_position([pg._fx(leva), pos.y0, pg._fx(pg.GRAF_PRAVA - leva - KONEC_MISTO), pos.height])
    ax.plot(datumy, spv, color=pg.FIALOVA, linewidth=3.2 / pg.PT, solid_joinstyle="round", zorder=5)
    ax.plot(datumy, gv, color=pg.ZELENA, linewidth=3.2 / pg.PT, solid_joinstyle="round", zorder=4)
    ax.set_xlim(datumy[0], datumy[-1])
    let = list(range(1930, 2030, 10))
    ax.set_xticks([mdates.date2num(dt.date(y, 1, 1)) for y in let])
    ax.set_xticklabels([str(y) for y in let], fontsize=pg.PISMO_OSA, color=pg.TEXT_SEDY)
    ax.tick_params(axis="x", pad=14 / pg.PT)
    for hodn, barva in ((spv[-1], pg.FIALOVA), (gv[-1], pg.ZELENA)):
        ax.plot([datumy[-1]], [hodn], marker="o", markersize=9 / pg.PT, color=barva, zorder=10, clip_on=False)
        ax.annotate(f"{tis(hodn)}{NBSP}USD", (datumy[-1], hodn), xytext=(14 / pg.PT, -4 / pg.PT), textcoords="offset points",
                    ha="left", va="center", fontsize=pg.PISMO_HODNOTA * 1.1, color=barva, fontproperties=pg._TUCNE,
                    annotation_clip=False)
    pg._legenda_a_zdroj(fig, [(t["rady"][0], pg.FIALOVA), (t["rady"][1], pg.ZELENA)], t["zdroj"])
    pg.uloz(fig, f"{ZAKLAD}{t['pripona']}.png", zvetseni=2)
