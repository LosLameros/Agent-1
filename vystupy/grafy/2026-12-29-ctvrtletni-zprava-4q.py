"""Dva doplňkové grafy k čtvrtletní zprávě za 4Q 2026 (předběžně, zavírací ceny k 28. 12. 2026).

Po 31. 12. stačí skript spustit znovu: stáhne nová data z Yahoo Finance a překreslí oba grafy.
Finální verzi v sazbě lze udělat z Bloombergu, řady a období jsou níže.
Spuštění: python3 vystupy/grafy/2026-12-29-ctvrtletni-zprava-4q.py
"""
import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(KOREN, "nastroje"))
import portu_grafy as pg  # noqa: E402

KONEC = dt.date(2026, 12, 31)
CIL = os.path.join(KOREN, "vystupy", "grafy")


def rada(symbol):
    p1 = int(dt.datetime(2025, 12, 28).timestamp())
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}"
           f"?period1={p1}&period2={int(time.time()) + 86400}&interval=1d")
    r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
    r = r["chart"]["result"][0]
    posun = r["meta"].get("gmtoffset", 0)
    dnes = dt.datetime.now(dt.timezone.utc).date()
    data = [((dt.datetime.fromtimestamp(t + posun, dt.timezone.utc)).date(), c)
            for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c is not None]
    return [(d, c) for d, c in data if d <= KONEC and d < dnes]  # jen dokončené dny


def rok(symbol):
    d = rada(symbol)
    zaklad = [c for x, c in d if x <= dt.date(2025, 12, 31)][-1]
    return (d[-1][1] / zaklad - 1) * 100, d[-1][0]


# 1) Vítězové a poražení roku 2026
POLOZKY = [("Ropa Brent", "BZ=F"), ("Korea (KOSPI)", "^KS11"), ("Japonsko (Nikkei)", "^N225"),
           ("Evropa (STOXX 600)", "^STOXX"), ("USA (S&P 500)", "^GSPC"),
           ("Hongkong (Hang Seng)", "^HSI"), ("Zlato", "GC=F"), ("Stříbro", "SI=F"), ("Bitcoin", "BTC-USD")]
vysl = sorted([(n, *rok(s)) for n, s in POLOZKY], key=lambda r: -r[1])
fig = pg.vodorovny([v[0] for v in vysl], [round(v[1], 1) for v in vysl], osa_x=(-60, 60, 20), mista=0,
                   barvy_sloupcu=[pg.ZELENA if v[1] >= 0 else pg.FIALOVA for v in vysl],
                   zdroj="Graf: Portu, zdroj: Yahoo Finance")
pg.uloz(fig, os.path.join(CIL, "2026-12-29-vitezove-a-porazeni-2026.png"))
with open(os.path.join(CIL, "2026-12-29-vitezove-a-porazeni-2026.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["aktivum", "zmena_2026_v_procentech", "k_datu"])
    w.writerows([(n, round(z, 1), d) for n, z, d in vysl])

# 2) S&P 500 v roce 2026 s hlavními událostmi
sp = [(d, c) for d, c in rada("^GSPC") if d >= dt.date(2025, 12, 31)]
podle = dict(sp)
fig = pg.spojnicovy([d for d, _ in sp], {"Index S&P 500": [c for _, c in sp]}, osa_y=(5500, 8500, 500),
                    format_x="mesic", interval_mesicu=2, mista_osa=0, popisky_konec=True, mista_konec=0,
                    zdroj="Graf: Portu, zdroj: Yahoo Finance",
                    anotace=[(dt.date(2026, 2, 27), podle[dt.date(2026, 2, 27)], "Útok na Írán", "nad"),
                             (dt.date(2026, 3, 30), podle[dt.date(2026, 3, 30)], "Dno po ropném šoku", "pod"),
                             (dt.date(2026, 10, 6), podle[dt.date(2026, 10, 6)], "Rekord", "nad"),
                             (dt.date(2026, 11, 20), podle[dt.date(2026, 11, 20)], "Výprodej kvůli AI", "pod")])
pg.uloz(fig, os.path.join(CIL, "2026-12-29-sp500-v-roce-2026.png"))
with open(os.path.join(CIL, "2026-12-29-sp500-v-roce-2026.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["datum", "sp500_zaver"])
    w.writerows([(d, round(c, 2)) for d, c in sp])
print(vysl, sp[-1])
