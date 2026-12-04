"""Berkshire Hathaway vs. S&P 500 za 60 let (1965–2025): hodnota 1 000 USD investovaných koncem roku 1964. Nový design Portu.

Data: oficiální tabulka „Berkshire's Performance vs. the S&P 500“ z výročního dopisu akcionářům Berkshire Hathaway za rok
2025 (28. 2. 2026): roční změna tržní hodnoty akcie Berkshire a indexu S&P 500 včetně dividend, 1965–2025
(1965 a 1966 roky končící 30. 9., 1967 patnáct měsíců do 31. 12., dále kalendářní roky). Dopis uvádí celkové zhodnocení
1964–2025 6 099 294 % (Berkshire) a 46 061 % (S&P 500 s dividendami), průměrně 19,7 % a 10,5 % ročně.
Součin zaokrouhlených ročních čísel se od těchto součtů liší o 0,2 % (Berkshire) a 1,5 % (S&P 500); křivky jsou proto
rovnoměrně vyrovnané tak, aby končily přesně na součtech z dopisu (úprava < 0,03 procentního bodu ročně).
Logaritmická osa: u 60 let by lineární osa téměř celé období ukázala jako plochou čáru u nuly.
Do roku 2026 graf nesahá – dopis (a jeho tabulka) končí rokem 2025.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-04-berkshire-60-let.py [cs|sk]
"""
import csv
import datetime as dt
import sys

import matplotlib.dates as mdates
import matplotlib.ticker as mticker

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-04-berkshire-60-let"
CELKEM_BRK, CELKEM_SP = 60993.94, 461.61     # násobky z dopisu: 6 099 294 % a 46 061 % → 1 + zhodnocení / 100
ROCNE_BRK, ROCNE_SP = 19.7, 10.5             # průměrné roční zhodnocení 1965–2025 podle dopisu
START = 1000.0                               # investice koncem roku 1964, USD

r = list(csv.DictReader(open(ZAKLAD + ".csv", encoding="utf-8")))
datumy = [dt.date(1964, 9, 30)] + [dt.date.fromisoformat(x["konec_obdobi"]) for x in r]


def rada(klic, celkem):
    soucin = 1.0
    for x in r:
        soucin *= 1 + float(x[klic]) / 100
    uprava = (celkem / soucin) ** (1 / len(r))  # vyrovnání zaokrouhlení
    hodnoty, h = [START], START
    for x in r:
        h *= (1 + float(x[klic]) / 100) * uprava
        hodnoty.append(h)
    return hodnoty


brk = rada("berkshire_zmena_pct", CELKEM_BRK)
sp = rada("sp500_s_dividendami_zmena_pct", CELKEM_SP)
assert abs(brk[-1] / START - CELKEM_BRK) < 1e-6 and abs(sp[-1] / START - CELKEM_SP) < 1e-6

jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"  # python3 … sk → slovenská verze (soubor …-sk.png)
TEXTY = {
    "cs": {"nadpis": "Berkshire Hathaway nechala trh za 60 let daleko za sebou",
           "pod1": "Hodnota 1 000 USD investovaných koncem roku 1964, logaritmická osa.",
           "pod2": "Za 60 let se z nich v akciích Berkshire stalo 61 mil. USD, v indexu S&P 500 (s dividendami) "
                   "462 tis. USD. Průměrné roční zhodnocení: Berkshire 19,7 %, index 10,5 %.",
           "brk": "Berkshire Hathaway (akcie)", "sp": "S&P 500"},
    "sk": {"nadpis": "Berkshire Hathaway nechala trh za 60 rokov ďaleko za sebou",
           "pod1": "Hodnota 1 000 USD investovaných koncom roka 1964, logaritmická os.",
           "pod2": "Za 60 rokov sa z nich v akciách Berkshire stalo 61 mil. USD, v indexe S&P 500 (s dividendami) "
                   "462 tis. USD. Priemerné ročné zhodnotenie: Berkshire 19,7 %, index 10,5 %.",
           "brk": "Berkshire Hathaway (akcie)", "sp": "S&P 500"},
}
T = TEXTY[jazyk]
KONCOVE = {"cs": ("61 mil. $", "462 tis. $"), "sk": ("61 mil. $", "462 tis. $")}[jazyk]

fig, ax = pg._platno(pg.GRAF_DOLNI_1RADEK, nadpis=T["nadpis"], podnadpis=(T["pod1"], T["pod2"]))
ax.set_yscale("log")
ax.set_ylim(1000, 100_000_000)
osa = [10 ** k for k in range(3, 9)]
ax.set_yticks(osa)
ax.yaxis.set_minor_locator(mticker.NullLocator())
ax.set_yticklabels(["1 000 $", "10 000 $", "100 000 $", "1 mil. $", "10 mil. $", "100 mil. $"])
for t in ax.get_yticklabels():
    t.set_horizontalalignment("right")
ax.tick_params(axis="y", pad=(pg.GRAF_LEVA - pg.POPISKY_Y_PRAVA) / pg.PT)

ax.plot(datumy, sp, color=pg.ZELENA, linewidth=3 / pg.PT, solid_joinstyle="round", zorder=3)
ax.plot(datumy, brk, color=pg.FIALOVA, linewidth=3 / pg.PT, solid_joinstyle="round", zorder=4)
ax.axhline(1000, color=pg.ZAKLADNA, linewidth=2 * 72 / pg.DPI, zorder=2)
ax.set_xlim(datumy[0], datumy[-1])
ax.xaxis.set_major_locator(mdates.YearLocator(10))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
for t in ax.get_xticklabels():
    t.set_fontsize(pg.PISMO_OSA)
    t.set_color(pg.TEXT_SEDY)
ax.tick_params(axis="x", pad=29 / pg.PT)

koncove = [ax.annotate(KONCOVE[0], (datumy[-1], brk[-1]), xytext=(12 / pg.PT, 0), textcoords="offset points", ha="left",
                       va="center", fontsize=pg.PISMO_HODNOTA, color=pg.FIALOVA, annotation_clip=False),
           ax.annotate(KONCOVE[1], (datumy[-1], sp[-1]), xytext=(12 / pg.PT, 0), textcoords="offset points", ha="left",
                       va="center", fontsize=pg.PISMO_HODNOTA, color=pg.ZELENA, annotation_clip=False)]

renderer = fig.canvas.get_renderer()
fig.canvas.draw()
leva = max(pg.GRAF_LEVA, max(t.get_window_extent(renderer).width for t in ax.get_yticklabels()) + 31)
prava = pg.GRAF_PRAVA - max(t.get_window_extent(renderer).width for t in koncove) - 22
pos = ax.get_position()
ax.set_position([pg._fx(leva), pos.y0, pg._fx(prava - leva), pos.height])
pg._legenda_a_zdroj(fig, [(T["brk"], pg.FIALOVA), (T["sp"], pg.ZELENA)], "Graf: Portu, zdroj: Berkshire Hathaway")
pg.uloz(fig, ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png", zvetseni=2)
