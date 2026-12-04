"""Berkshire Hathaway vs. S&P 500 za 60 let (1965–2025): zhodnocení od září 1964 v %, jako v grafu od roku 1985. Nový design Portu.

Data: oficiální tabulka „Berkshire's Performance vs. the S&P 500“ z výročního dopisu akcionářům Berkshire Hathaway za rok
2025 (28. 2. 2026): roční změna tržní hodnoty akcie Berkshire a indexu S&P 500 včetně dividend, 1965–2025
(1965 a 1966 roky končící 30. 9., 1967 patnáct měsíců do 31. 12., dále kalendářní roky). Dopis uvádí celkové zhodnocení
1964–2025 6 099 294 % (Berkshire) a 46 061 % (S&P 500 s dividendami), průměrně 19,7 % a 10,5 % ročně.
Součin zaokrouhlených ročních čísel se od těchto součtů liší o 0,2 % (Berkshire) a 1,5 % (S&P 500); křivky jsou proto
rovnoměrně vyrovnané tak, aby končily přesně na součtech z dopisu (úprava < 0,03 procentního bodu ročně).
Lineární osa v % (na přání, stejně jako v grafu od roku 1985): S&P 500 je při 6 099 294 % u Berkshire na ose sotva
vidět (46 061 %), proto má koncový popisek.
Do roku 2026 graf nesahá – dopis (a jeho tabulka) končí rokem 2025.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-04-berkshire-60-let.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-04-berkshire-60-let"
CELKEM_BRK, CELKEM_SP = 60993.94, 461.61     # násobky z dopisu: 6 099 294 % a 46 061 % → 1 + zhodnocení / 100
ROCNE_BRK, ROCNE_SP = 19.7, 10.5             # průměrné roční zhodnocení 1965–2025 podle dopisu
START = 1.0                                  # základ: 30. 9. 1964 (konec období před prvním rokem tabulky) = násobek 1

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
N = "\u00a0"
TEXTY = {
    "cs": {"nadpis": "Berkshire Hathaway nechala trh za 60 let daleko za sebou",
           "pod1": f"Zhodnocení akcie Berkshire Hathaway a indexu S&P 500 (s dividendami) od září 1964, v{N}%.",
           "pod2": f"Za 60 let vzrostla hodnota akcií Berkshire o 6{N}099{N}294{N}%, index S&P 500 o 46{N}061{N}%. "
                   f"Průměrné roční zhodnocení: Berkshire 19,7{N}%, index 10,5{N}%."},
    "sk": {"nadpis": "Berkshire Hathaway nechala trh za 60 rokov ďaleko za sebou",
           "pod1": f"Zhodnotenie akcie Berkshire Hathaway a indexu S&P 500 (s dividendami) od septembra 1964, v{N}%.",
           "pod2": f"Za 60 rokov vzrástla hodnota akcií Berkshire o 6{N}099{N}294{N}%, index S&P 500 o 46{N}061{N}%. "
                   f"Priemerné ročné zhodnotenie: Berkshire 19,7{N}%, index 10,5{N}%."},
}
T = TEXTY[jazyk]
brk_pct = [(h - 1) * 100 for h in brk]   # zhodnocení v % od 30. 9. 1964
sp_pct = [(h - 1) * 100 for h in sp]

fig = pg.spojnicovy(
    datumy, {"Berkshire Hathaway": brk_pct, "S&P 500": sp_pct},
    osa_y=(0, 7_000_000, 1_000_000), jednotka="%", format_x="%Y", interval_let=10,
    rozsah_x=(datumy[0], datumy[-1]), popisky_konec=True, mista_konec=0, tloustka_cary=3,
    zdroj="Graf: Portu, zdroj: Berkshire Hathaway",
    nadpis=T["nadpis"], podnadpis=(T["pod1"], T["pod2"]), jazyk=jazyk,
)
pg.uloz(fig, ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png", zvetseni=2)
