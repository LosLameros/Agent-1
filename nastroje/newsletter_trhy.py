"""Týdenní tabulka „Přehled trhů“ do newsletteru – česká a slovenská verze z Google Sheetu redakce.

Postup (každý pátek po pokynu uživatele, viz prompt `.claude/agents/Portu grafy.md`, kapitola Týdenní tabulka trhů):
1. Přečti list „Newsletter - analytici“ ze Sheetu NL tabulka (`mcp__Google_Sheets__get_values`, rozsah A1:Z40):
   česká tabulka je blok pod řádkem „Index | Hodnota | Měna | …“ (řádky 3–13), slovenská je druhý blok téhož záhlaví
   níže (od řádku 17). Surové řádky ulož jako JSON (seznam seznamů) a spusť:
       python3 nastroje/newsletter_trhy.py <surova_data.json> <základ-výstupu, např. vystupy/grafy/2026-12-04-newsletter-trhy>
2. Vzniknou: <základ>.csv/.png/.svg (CZ) a <základ>-sk.csv/.png/.svg (SK).

Vzhled 1:1 podle předlohy redakce (viz `vystupy/grafy/2026-11-27-newsletter-trhy.png`): šířka 2000 px, fialová
hlavička 78 px, řádky po ≈ 59,8 px, číselné sloupce na střed, pruhované řádky, ikonky u názvů (Noto Color Emoji),
písmo o 1 bod větší než předloha a záhlaví ještě o 1 bod větší. PNG 2000 px ostře z vektorů + SVG.
"""
import csv
import json
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.rcParams["svg.fonttype"] = "path"  # SVG nezávislé na nainstalovaném písmu
import numpy as np  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
import portu_grafy as pg  # noqa: E402

F = str(Path(__file__).parent / "fonty" / "RethinkSans")
REGULAR = font_manager.FontProperties(fname=F + ".ttf")
SEMIBOLD = font_manager.FontProperties(fname=F + "-SemiBold.ttf")
EMOJI_PISMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

TEXT = "#202020"
SEDA_PRUH = "#F4F4F7"
CARA = "#E3E3E8"
ZAPORNA = "#C8102E"
W, DPI = 2000, 200
PT = DPI / 72
PISMO = 31.5 + 1 * PT
PISMO_HLAVICKA = PISMO + 1 * PT
VYSKA_HL = 78
RADEK = 59.8
SLOUPCE = [0, 388, 808, 1215, 1625, W]

# Slack/Google kódy vlajek ze Sheetu → emoji
VLAJKY = {":us:": "🇺🇸", ":eu:": "🇪🇺", ":jp:": "🇯🇵", ":cn:": "🇨🇳", ":cz:": "🇨🇿", ":sk:": "🇸🇰", ":gb:": "🇬🇧",
          ":de:": "🇩🇪"}
MENY_OPRAVA = {"JPN": "JPY"}  # ve Sheetu bývá chybně JPN

TEXTY = {
    "cs": {"zahlavi": ("Index", "Hodnota", "Měna", "Týdenní změna", "Výnos YTD")},
    "sk": {"zahlavi": ("Index", "Hodnota", "Mena", "Týždenná zmena", "Výnos YTD")},
}
NAZVY_SK = {"Portu Portfolio 10": "Portu Portfólio 10"}


def _cislo(s):
    """'7 406' / '1,5%' / '-1,4%' / '−1,4 %' → float, '/' nebo prázdné → None."""
    s = (s or "").replace(" ", " ").replace("−", "-").replace("%", "").replace(" ", "").replace(",", ".")
    return None if s in ("", "/", "-") else float(s)


def _mista(s):
    s = (s or "").replace(" ", " ").strip()
    return len(s.split(",")[1]) if "," in s else 0


def _radek(r):
    """Jeden řádek tabulky ze Sheetu (A–E) → slovník; ikonka je emoji nebo :kód: na začátku názvu."""
    nazev = r[0].strip()
    ikona = ""
    m = re.match(r"^(:[a-z]+:)\s*(.*)$", nazev)
    if m:
        ikona, nazev = VLAJKY.get(m.group(1), ""), m.group(2)
    else:
        m = re.match(r"^(\S+?)\s*([A-Za-z].*)$", nazev)  # emoji bez mezery i s mezerou
        if m and not m.group(1)[0].isalnum():
            ikona, nazev = m.group(1), m.group(2)
    mena = MENY_OPRAVA.get(r[2].strip(), r[2].strip())
    return {"nazev": nazev, "ikona": ikona, "hodnota": _cislo(r[1]), "mista": _mista(r[1]),
            "mena": "" if mena == "/" else mena, "tydenni_zmena_pct": _cislo(r[3]), "vynos_ytd_pct": _cislo(r[4])}


def rozdel_bloky(surova):
    """Najde bloky začínající řádkem „Index | Hodnota | …“ (první CZ, druhý SK) a vrátí jejich datové řádky."""
    zacatky = [i for i, r in enumerate(surova) if r and r[0].strip() == "Index" and len(r) > 1 and r[1] == "Hodnota"]
    if len(zacatky) < 2:
        raise SystemExit("Ve Sheetu nejsou dva bloky s hlavičkou „Index | Hodnota“ (CZ a SK).")
    bloky = []
    for z in zacatky[:2]:
        radky = []
        for r in surova[z + 1:]:
            if len(r) < 5 or not r[0].strip():
                break
            radky.append(_radek(r))
        bloky.append(radky)
    return bloky


def kontrola(radky, jazyk):
    """Varování na prázdné nebo nesmyslné hodnoty, ať se do newsletteru nedostane #N/A."""
    for r in radky:
        for k in ("tydenni_zmena_pct", "vynos_ytd_pct"):
            if r[k] is None:
                print(f"POZOR [{jazyk}] {r['nazev']}: chybí {k} – doplň ve Sheetu")
        if r["nazev"].startswith("Portu") and r["tydenni_zmena_pct"] is None:
            print(f"POZOR [{jazyk}] chybí výkonnost Portu portfolia")


def uloz_csv(radky, cesta):
    with open(cesta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nazev", "ikona", "hodnota", "mista", "mena", "tydenni_zmena_pct", "vynos_ytd_pct"])
        for r in radky:
            w.writerow([r["nazev"], r["ikona"], "" if r["hodnota"] is None else r["hodnota"], r["mista"], r["mena"],
                        r["tydenni_zmena_pct"], r["vynos_ytd_pct"]])


def emoji_obrazek(znak):
    pismo = ImageFont.truetype(EMOJI_PISMO, 109)
    platno = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(platno).text((10, 10), znak, font=pismo, embedded_color=True)
    return np.asarray(platno.crop(platno.getbbox()))


def vykresli(radky, zaklad, jazyk):
    H = round(VYSKA_HL + RADEK * len(radky))
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")

    def text(x, y, s, barva, font, velikost=None, **kw):
        return ax.text(x, y, s, fontsize=(velikost or PISMO) / PT, color=barva, fontproperties=font, **kw)

    stredy = [(a + b) / 2 for a, b in zip(SLOUPCE[1:], SLOUPCE[2:])]
    ax.add_patch(Rectangle((0, 0), W, VYSKA_HL, facecolor=pg.FIALOVA, edgecolor="none"))
    for x in SLOUPCE[1:-1]:
        ax.plot([x, x], [0, VYSKA_HL], color="white", alpha=0.18, linewidth=1.5 / PT)
    zahlavi = TEXTY[jazyk]["zahlavi"]
    text(20, VYSKA_HL / 2, zahlavi[0], "white", SEMIBOLD, PISMO_HLAVICKA, va="center_baseline")
    for x, nazev in zip(stredy, zahlavi[1:]):
        text(x, VYSKA_HL / 2, nazev, "white", SEMIBOLD, PISMO_HLAVICKA, ha="center", va="center_baseline")

    y = VYSKA_HL
    for i, r in enumerate(radky):
        if i % 2:
            ax.add_patch(Rectangle((0, y), W, RADEK, facecolor=SEDA_PRUH, edgecolor="none", zorder=0))
        ax.plot([0, W], [y + RADEK, y + RADEK], color=CARA, linewidth=1.5 / PT, zorder=1)
        stred = y + RADEK / 2
        if r["ikona"]:
            ikona = emoji_obrazek(r["ikona"])
            POLE, VYSKA_IKONY = 38, 27
            sirka = min(VYSKA_IKONY * ikona.shape[1] / ikona.shape[0], POLE)
            vyska = sirka * ikona.shape[0] / ikona.shape[1]
            x0 = 18 + (POLE - sirka) / 2
            ax.imshow(ikona, extent=(x0, x0 + sirka, stred + 5 + vyska / 2, stred + 5 - vyska / 2), zorder=3,
                      interpolation="lanczos")
        nazev = NAZVY_SK.get(r["nazev"], r["nazev"]) if jazyk == "sk" else r["nazev"]
        text(18 + 38 + 12, stred, nazev, TEXT, SEMIBOLD, va="center_baseline", zorder=2)
        hodnota = pg.cislo(r["hodnota"], r["mista"]) if r["hodnota"] is not None else "/"
        text(stredy[0], stred, hodnota, TEXT, REGULAR, ha="center", va="center_baseline", zorder=2)
        text(stredy[1], stred, r["mena"] or "/", TEXT, REGULAR, ha="center", va="center_baseline", zorder=2)
        for x, klic in ((stredy[2], "tydenni_zmena_pct"), (stredy[3], "vynos_ytd_pct")):
            v = r[klic]
            if v is None:
                text(x, stred, "/", TEXT, REGULAR, ha="center", va="center_baseline", zorder=2)
                continue
            text(x, stred, pg.cislo(v, 1, "%"), ZAPORNA if v < 0 else pg.ZELENA if v > 0 else TEXT, REGULAR,
                 ha="center", va="center_baseline", zorder=2)
        y += RADEK
    fig.savefig(zaklad + ".png", dpi=DPI, facecolor="white")
    fig.savefig(zaklad + ".svg", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    surova = json.load(open(sys.argv[1], encoding="utf-8"))
    zaklad = sys.argv[2]
    cs, sk = rozdel_bloky(surova)
    for radky, jazyk, z in ((cs, "cs", zaklad), (sk, "sk", zaklad + "-sk")):
        kontrola(radky, jazyk)
        uloz_csv(radky, z + ".csv")
        vykresli(radky, z, jazyk)
        print(z + ".png", f"({len(radky)} řádků)")
