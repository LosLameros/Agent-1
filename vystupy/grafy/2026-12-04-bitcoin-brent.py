"""Bitcoin (2 roky) a ropa Brent (1 rok) – denní uzavírací ceny do 4. 12. 2026, nový design Portu, česky i slovensky.

Data: Trading Economics – BTCUSD:CUR (od 3. 12. 2024) a CO1:COM (od 3. 12. 2025). Poslední bod (4. 12. 2026) je cena
z doby stažení během obchodního dne, ne uzavírací, a proto se o kousek liší od hodnot v předlohách (51 188 $ a 90,88 $).
Změny a odstup od maxima se počítají z dat (jako v předlohách: od prvního dne řady).
Předložka „z/ze“ (cs) a „z/zo“ (sk) před datem se volí podle výslovnosti dne („ze 6.“ = ze šestého).
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-04-bitcoin-brent.py [cs|sk]
"""
import csv
import datetime as dt
import sys

import matplotlib.dates as mdates
import matplotlib.ticker as mticker

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-04-"
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"  # python3 … sk → slovenská verze (soubory …-sk.png)
N = " "
# dny, jejichž řadová číslovka začíná na s/š/z/ž/č (cs: čtvrtého, šestého, sedmého, čtrnáctého, šestnáctého, sedmnáctého)
# → před datem „ze“ / „zo“, jinak „z“
DNY_ZE = {4, 6, 7, 14, 16, 17}


def nacti(soubor, sloupec):
    with open(ZAKLAD + soubor + ".csv", encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    return [dt.date.fromisoformat(x["datum"]) for x in r], [float(x[sloupec]) for x in r]


def datum(d):
    return f"{d.day}.{N}{d.month}.{N}{d.year}"


def predlozka(d):
    return ("ze" if jazyk == "cs" else "zo") if d.day in DNY_ZE else "z"


def proc(v):
    return pg.cislo(abs(v), 0, "%")


TEXTY = {
    "cs": {"btc": dict(nadpis="Bitcoin: cena za poslední 2 roky", pod1="Denní uzavírací ceny v USD.", rada="Bitcoin (USD)"),
           "brent": dict(nadpis="Ropa Brent: cena za poslední rok", pod1="Denní uzavírací ceny v USD za barel.",
                         rada="Ropa Brent (USD/barel)")},
    "sk": {"btc": dict(nadpis="Bitcoin: cena za posledné 2 roky", pod1="Denné záverečné ceny v USD.", rada="Bitcoin (USD)"),
           "brent": dict(nadpis="Ropa Brent: cena za posledný rok", pod1="Denné záverečné ceny v USD za barel.",
                         rada="Ropa Brent (USD/barel)")},
}[jazyk]
cesta = lambda nazev: ZAKLAD + nazev + ("" if jazyk == "cs" else "-sk") + ".png"

# --- Bitcoin ---------------------------------------------------------------------------------------------------------
d, c = nacti("bitcoin", "btcusd_close")
i = max(range(len(c)), key=c.__getitem__)
zmena, od_max = (c[-1] / c[0] - 1) * 100, (c[-1] / c[i] - 1) * 100
if jazyk == "cs":
    pod2 = (f"Za poslední 2 roky cena bitcoinu {'klesla' if zmena < 0 else 'vzrostla'} o {proc(zmena)}. Od maxima "
            f"{pg.cislo(c[i], 0, '$')} {predlozka(d[i])}{N}{datum(d[i])} je teď níže o {proc(od_max)}.")
else:
    pod2 = (f"Za posledné 2 roky cena bitcoinu {'klesla' if zmena < 0 else 'vzrástla'} o {proc(zmena)}. Od maxima "
            f"{pg.cislo(c[i], 0, '$')} {predlozka(d[i])}{N}{datum(d[i])} je teraz nižšie o {proc(od_max)}.")
t = TEXTY["btc"]
fig = pg.spojnicovy(
    d, {t["rada"]: c}, osa_y=(0, 140000, 20000), jednotka="", format_x="%Y", rozsah_x=(d[0], d[-1]), popisky_konec=True,
    vrchol=True, mista_konec=0, jednotka_konec="$", tloustka_cary=2.5, zdroj="Graf: Portu, zdroj: Trading Economics",
    nadpis=t["nadpis"], podnadpis=(t["pod1"], pod2), jazyk=jazyk)
pg.uloz(fig, cesta("bitcoin"), zvetseni=2)

# --- Ropa Brent ------------------------------------------------------------------------------------------------------
d, c = nacti("ropa-brent", "brent_close_usd")
i = max(range(len(c)), key=c.__getitem__)
zmena, od_max = (c[-1] / c[0] - 1) * 100, (c[-1] / c[i] - 1) * 100
if jazyk == "cs":
    pod2 = (f"Za poslední rok ropa Brent {'podražila' if zmena > 0 else 'zlevnila'} o {proc(zmena)}. Od letošního maxima "
            f"{pg.cislo(c[i], 2, '$')} je níže o {proc(od_max)}.")
else:
    pod2 = (f"Za posledný rok ropa Brent {'zdražela' if zmena > 0 else 'zlacnela'} o {proc(zmena)}. Od tohtoročného maxima "
            f"{pg.cislo(c[i], 2, '$')} je nižšie o {proc(od_max)}.")
t = TEXTY["brent"]
fig = pg.spojnicovy(
    d, {t["rada"]: c}, osa_y=(0, 140, 20), jednotka="", format_x="mesic", interval_mesicu=1, rozsah_x=(d[0], d[-1]),
    popisky_konec=True, vrchol=True, mista_konec=2, jednotka_konec="$", tloustka_cary=2.5,
    zdroj="Graf: Portu, zdroj: Trading Economics", nadpis=t["nadpis"], podnadpis=(t["pod1"], pod2), jazyk=jazyk)
# osa x: jen zkratka měsíce, rok až u ledna (jako v předloze) – s větším písmem by se „feb 26mar 26“ slévalo
fig.axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(
    lambda v, _: pg.MESICE[jazyk][mdates.num2date(v).month - 1] + (f"{N}{mdates.num2date(v).year}" if mdates.num2date(v).month == 1 else "")))
pg.uloz(fig, cesta("ropa-brent"), zvetseni=2)
