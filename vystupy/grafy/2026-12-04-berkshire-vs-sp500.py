"""Berkshire Hathaway vs. S&P 500 – zhodnocení od konce roku 1984 do 3. 12. 2026, v %. Nový design Portu.

Data: Yahoo Finance, měsíční uzavírací ceny akcie Berkshire Hathaway třídy A (BRK-A, bez dividend, žádné nevyplácí)
a cenového indexu S&P 500 (^GSPC, bez dividend); poslední bod = uzavírací cena 3. 12. 2026. Změna se počítá proti
uzavírací ceně posledního obchodního dne roku 1984 (BRK-A 1 275 USD, S&P 500 167,24 b.). Měsíční body jsou umístěné na
konec měsíce. Výsledek se od předlohy (FactSet, graf z 1. 12. 2026, Berkshire ≈ 66 000 %) mírně liší volbou základny
a dne.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-04-berkshire-vs-sp500.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-04-berkshire-vs-sp500"
with open(ZAKLAD + ".csv", encoding="utf-8") as f:
    r = list(csv.DictReader(f))
datumy = [dt.date.fromisoformat(x["datum"]) for x in r]
brk = [float(x["berkshire_zmena_pct"]) for x in r]
sp = [float(x["sp500_zmena_pct"]) for x in r]
nasobek_brk, nasobek_sp = 1 + brk[-1] / 100, 1 + sp[-1] / 100
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"  # python3 … sk → slovenská verze (soubor …-sk.png)
TEXTY = {
    "cs": {"brk": "Berkshire Hathaway (akcie A)", "nadpis": "Berkshire Hathaway nechala trh daleko za sebou",
           "pod1": "Zhodnocení akcie Berkshire Hathaway a indexu S&P 500 od konce roku 1984, v %.",
           "pod2": f"Akcie Berkshire je dnes {pg.cislo(nasobek_brk, 0)}krát dražší než koncem roku 1984, "
                   f"index S&P 500 {pg.cislo(nasobek_sp, 0)}krát."},
    "sk": {"brk": "Berkshire Hathaway (akcia A)", "nadpis": "Berkshire Hathaway nechala trh ďaleko za sebou",
           "pod1": "Zhodnotenie akcie Berkshire Hathaway a indexu S&P 500 od konca roka 1984, v %.",
           "pod2": f"Akcia Berkshire je dnes {pg.cislo(nasobek_brk, 0)}-krát drahšia ako koncom roka 1984, "
                   f"index S&P 500 je {pg.cislo(nasobek_sp, 0)}-krát vyšší."},
}
T = TEXTY[jazyk]

fig = pg.spojnicovy(
    datumy, {T["brk"]: brk, "S&P 500": sp},
    osa_y=(0, 70000, 10000), jednotka="%", format_x="%Y", interval_let=5,
    rozsah_x=(datumy[0], datumy[-1]), popisky_konec=True, mista_konec=0, tloustka_cary=3,
    zdroj="Graf: Portu, zdroj: Yahoo Finance",
    nadpis=T["nadpis"], podnadpis=(T["pod1"], T["pod2"]), jazyk=jazyk,
)
pg.uloz(fig, ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png", zvetseni=2)
