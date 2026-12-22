"""Akcie Anthropic (Nasdaq: ANT) od IPO 19. 11. 2026 do 16. 12. 2026, zavírací ceny (Yahoo Finance)."""
import csv
import sys
from datetime import datetime, date

import matplotlib.dates as mdates

sys.path.insert(0, "nastroje")
import portu_grafy as pg

with open("vystupy/grafy/2026-12-17-anthropic-akcie.csv", encoding="utf-8") as f:
    radky = list(csv.DictReader(f))
x = [datetime.strptime(r["datum"], "%Y-%m-%d").date() for r in radky]
zavreni = [float(r["zavreni_usd"]) for r in radky]
emisni = [float(r["emisni_cena_usd"]) for r in radky]
cena = dict(zip(x, zavreni))

fig = pg.spojnicovy(
    x,
    {"Akcie Anthropic (ANT), zavírací cena v USD": zavreni, "Emisní cena 83 USD": emisni},
    osa_y=(60, 140, 20), jednotka="", format_x="%-d. %-m.",
    rozsah_x=(date(2026, 11, 17), date(2026, 12, 16)),
    popisky_konec=True, mista_konec=0, jednotka_konec="USD",
    anotace=[
        (date(2026, 11, 24), cena[date(2026, 11, 24)], "Pod emisní cenou", "pod"),
        (date(2026, 11, 30), cena[date(2026, 11, 30)], "+15,9 %", "pod"),
        (date(2026, 12, 7), cena[date(2026, 12, 7)], "−8,2 %", "pod"),
    ],
    zdroj="Graf: Portu, zdroj: Yahoo Finance",
)
ax = fig.axes[0]
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%-d. %-m."))
pg.uloz(fig, "vystupy/grafy/2026-12-17-anthropic-akcie.png")
