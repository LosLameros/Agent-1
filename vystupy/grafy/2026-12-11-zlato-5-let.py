"""Zlato: cena za posledních 5 let – denní uzavírací ceny v USD za trojskou unci, 10. 12. 2021 – 10. 12. 2026.

Data: Trading Economics (XAUUSD:CUR, spot, denní Close); 11. 12. 2026 se nepoužívá, protože den ještě neskončil.
Vzor: nový design Portu (examples/grafy/vzor-take-two.png) s předlohou od uživatele – zlatá čára (barva zlata
jako v předloze, odchylka od fialové), výplň pod čarou, maximum a poslední hodnota s datem.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-11-zlato-5-let.py [cs|sk]
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-11-zlato-5-let"
ZLATA = "#C9A227"

datumy, ceny = [], []
with open(ZAKLAD + ".csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        datumy.append(dt.date.fromisoformat(r["datum"]))
        ceny.append(float(r["zlato_usd_close"]))

i_max = max(range(len(ceny)), key=ceny.__getitem__)
rust = (ceny[-1] / ceny[0] - 1) * 100
od_max = (1 - ceny[-1] / ceny[i_max]) * 100
d = datumy[i_max]
datum = f"{d.day}. {d.month}. {d.year}"

TEXTY = {
    "cs": {"nadpis": "Zlato: cena za posledních 5 let", "rada": "Zlato (USD/unce)",
           "uvod": "Denní uzavírací ceny v USD za trojskou unci.",
           "text": f"Za posledních 5 let zlato podražilo o {pg.cislo(rust, 1, '%')}. Od maxima "
                   f"{pg.cislo(ceny[i_max], 0, '$')} z {datum} je níže o {pg.cislo(od_max, 1, '%')}."},
    "sk": {"nadpis": "Zlato: cena za posledných 5 rokov", "rada": "Zlato (USD/unca)",
           "uvod": "Denné záverečné ceny v USD za trójsku uncu.",
           "text": f"Za posledných 5 rokov zlato podražilo o {pg.cislo(rust, 1, '%')}. Od maxima "
                   f"{pg.cislo(ceny[i_max], 0, '$')} z {datum} je nižšie o {pg.cislo(od_max, 1, '%')}."},
}
jazyk = sys.argv[1] if len(sys.argv) > 1 else "cs"
T = TEXTY[jazyk]

fig = pg.spojnicovy(
    datumy, {T["rada"]: ceny},
    osa_y=(0, 6000, 1000), jednotka="", format_x="%Y", rozsah_x=(datumy[0], datumy[-1]),
    barvy=[ZLATA], popisky_konec=True, vrchol=True, mista_konec=0, jednotka_konec="$", tloustka_cary=2.5,
    jazyk=jazyk, zdroj="Graf: Portu, zdroj: Trading Economics",
    nadpis=T["nadpis"], podnadpis=(T["uvod"], T["text"]),
)
pg.uloz(fig, ZAKLAD + ("" if jazyk == "cs" else "-" + jazyk) + ".png", zvetseni=2)
