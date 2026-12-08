"""Zlato po dekádách: nominální změna ceny v USD za 10 let (konec roku proti konci roku), 1906–2025. CZ + SK.

Data: konce roků – Trading Economics (XAUUSD, denní data od 1968, poslední obchodní den roku); do roku 1971 byla cena
zlata v USA určoval stát (20,67 USD za unci, od 31. 1. 1934 35 USD): skok v dekádě 1926–36 je zvýšení úřední ceny v roce 1934, dekády 1906–26 a 1936–66 jsou nulové, protože se úřední cena neměnila.
Poslední období 2016–2025 má devět let (rok 2026 ještě neskončil). Nominální změna = bez očištění o inflaci.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-08-zlato-po-dekadach.py
"""
import csv
import sys

from matplotlib.lines import Line2D  # noqa: F401

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-08-zlato-po-dekadach"
NBSP = " "
r = list(csv.DictReader(open(ZAKLAD + ".csv", encoding="utf-8")))
obdobi = [x["obdobi"] for x in r]
zmeny = [(float(x["cena_do_usd"]) / float(x["cena_od_usd"]) - 1) * 100 for x in r]
od, do = float(r[-1]["cena_od_usd"]), float(r[-1]["cena_do_usd"])
OSA = (-50, 350, 50)
VYSKA_PLOCHY = pg.GRAF_DOLNI_2RADKY - pg.GRAF_HORNI

TEXTY = {
    "cs": ("Zlato rostlo nejvíc v 70. letech a od roku 2016",
           "Změna ceny zlata v USD za dekádu (konec roku proti konci roku).",
           f"Do roku 1971 určoval cenu zlata stát: 20,67{NBSP}USD za unci, v roce 1934 ji zvýšil na 35{NBSP}USD, proto skok "
           f"v letech 1926–36 a nuly v ostatních dekádách do roku 1966. "
           f"Od roku 2016 zdražilo zlato z {pg.cislo(od, 0)} na {pg.cislo(do, 0)}{NBSP}USD, tedy o "
           f"{pg.cislo(zmeny[-1], 0, '%')}. Poslední období má 9{NBSP}let, bez očištění o inflaci.",
           "Graf: Portu, zdroj: Trading Economics, US Treasury", ""),
    "sk": ("Zlato rástlo najviac v 70. rokoch a od roku 2016",
           "Zmena ceny zlata v USD za dekádu (koniec roka oproti koncu roka).",
           f"Do roku 1971 určoval cenu zlata štát: 20,67{NBSP}USD za uncu, v roku 1934 ju zvýšil na 35{NBSP}USD, preto skok "
           f"v rokoch 1926–36 a nuly v ostatných dekádach do roku 1966. "
           f"Od roku 2016 zdražilo zlato z {pg.cislo(od, 0)} na {pg.cislo(do, 0)}{NBSP}USD, teda o "
           f"{pg.cislo(zmeny[-1], 0, '%')}. Posledné obdobie má 9{NBSP}rokov, bez očistenia o infláciu.",
           "Graf: Portu, zdroj: Trading Economics, US Treasury", "-sk"),
}

for jazyk, (nadpis, tucne, sede, zdroj, pripona) in TEXTY.items():
    fig, ax = pg._platno(pg.GRAF_DOLNI_2RADKY, nadpis=nadpis, podnadpis=(tucne, sede))
    pg._osa_y(ax, OSA, "%", 0)
    n = len(zmeny)
    ax.set_xlim(-0.6, n - 0.4)
    ax.bar(range(n), zmeny, width=0.62, color=pg.FIALOVA, zorder=2, linewidth=0)
    odsazeni = 8 / VYSKA_PLOCHY * (OSA[1] - OSA[0])
    for i, h in enumerate(zmeny):
        ax.text(i, h + (odsazeni if h >= 0 else -odsazeni), pg.cislo(h, 1, "%"), ha="center",
                va="bottom" if h >= 0 else "top", fontsize=pg.PISMO_HODNOTA, color=pg.TEXT_TMAVY)
    ax.axhline(0, color=pg.NULOVA_CARA, linewidth=2 * 72 / pg.DPI, zorder=3)
    ax.set_xticks(range(n))
    ax.set_xticklabels([o.replace('–', '–\n') for o in obdobi], fontsize=pg.PISMO_OSA, color=pg.TEXT_SEDY,
                       linespacing=1.3)
    ax.tick_params(axis="x", pad=14 / pg.PT)
    renderer = fig.canvas.get_renderer()
    fig.canvas.draw()
    leva = max(pg.GRAF_LEVA, max(t.get_window_extent(renderer).width for t in ax.get_yticklabels()) + 31)
    pos = ax.get_position()
    ax.set_position([pg._fx(leva), pos.y0, pg._fx(pg.GRAF_PRAVA - leva), pos.height])
    pg._legenda_a_zdroj(fig, [], zdroj)
    pg.uloz(fig, f"{ZAKLAD}{pripona}.png")
