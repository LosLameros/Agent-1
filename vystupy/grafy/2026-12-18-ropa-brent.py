"""Ropa Brent za poslední rok (3. 12. 2025 – 18. 12. 2026), USD za barel, v designu Portu, CZ + SK (bez poznámky pod grafem).

Data: do 4. 12. 2026 Trading Economics (CO1:COM, denní uzavírací ceny, `2026-12-04-ropa-brent.csv`); 7.–17. 12. 2026
Yahoo Finance (BZ=F, uzavírací ceny; shoda s TE na překrývajících se dnech ověřena); 18. 12. 2026 = 88,6 $ podle předlohy
od uživatele (Trading Economics nebyl dostupný). Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-18-ropa-brent.py
"""
import csv
import datetime as dt
import re
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-18-ropa-brent"
NB = pg.NBSP

d, h = [], []
for r in csv.DictReader(open("vystupy/grafy/2026-12-04-ropa-brent.csv", encoding="utf-8")):
    d.append(dt.date.fromisoformat(r["datum"])); h.append(float(r["brent_close_usd"]))
for den, c in [("2026-12-07", 89.89), ("2026-12-08", 90.75), ("2026-12-09", 89.70), ("2026-12-10", 90.18),
               ("2026-12-11", 84.77), ("2026-12-14", 84.78), ("2026-12-15", 83.17), ("2026-12-16", 86.18),
               ("2026-12-17", 89.66), ("2026-12-18", 88.6)]:
    d.append(dt.date.fromisoformat(den)); h.append(c)
with open(ZAKLAD + ".csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["datum", "brent_close_usd"]); w.writerows(zip(d, h))

i_max = max(range(len(h)), key=h.__getitem__)
assert (d[i_max], round(h[i_max], 1)) == (dt.date(2026, 10, 23), 116.7)
mez = min(h[i_max:]); d_mez = d[i_max:][h[i_max:].index(mez)]
assert (d_mez, round(mez, 1)) == (dt.date(2026, 12, 15), 83.2)
pokles = (1 - h[-1] / h[i_max]) * 100  # 24,1 % pod vrcholem


def sp(t):
    return re.sub(r"(?<!\w)([vVoOaAzZkKsSuUiI]) ", "\\1\u00a0", t)


T = {
    "cs": dict(nadpis="Ropa Brent je o čtvrtinu níže než na říjnovém vrcholu", rada="Ropa Brent (cena za barel)",
               pod=("Cena ropy Brent, v dolarech za barel.",
                    "Trh snižuje rizikovou přirážku za Blízký východ. Z říjnového vrcholu 116,7 dolaru ropa klesla a "
                    f"15.{NB}prosince se propadla na 83,2 dolaru, nejníže od srpna. Od té doby se ale vrátila zpět nad 88{NB}dolarů."),
               pripona=""),
    "sk": dict(nadpis="Ropa Brent je o štvrtinu nižšie než na októbrovom vrchole", rada="Ropa Brent (cena za barel)",
               pod=("Cena ropy Brent, v dolároch za barel.",
                    "Trh znižuje rizikovú prirážku za Blízky východ. Z októbrového vrcholu 116,7 dolára ropa klesla a "
                    f"15.{NB}decembra sa prepadla na 83,2 dolára, najnižšie od augusta. Odvtedy sa však vrátila späť nad 88{NB}dolárov."),
               pripona="-sk"),
}
for jz, t in T.items():
    fig = pg.spojnicovy(
        d, {t["rada"]: h}, osa_y=(50, 120, 10), format_x="mesic-kratce", interval_mesicu=2, jazyk=jz,
        rozsah_x=(d[0], d[-1]), popisky_konec=True, mista_konec=1, jednotka_konec="$", vrchol=True, tloustka_cary=2.5,
        zdroj="Graf: Portu, zdroj: Trading Economics", nadpis=t["nadpis"], podnadpis=tuple(sp(x) for x in t["pod"]))
    ax = fig.axes[0]  # popisky osy x jako v předloze: pro 25, úno, dub, čvn, srp, říj, pro 26 (měsíc + rok jen na krajích)
    import matplotlib.dates as mdates
    body = [d[0]] + [dt.date(2026, m, 1) for m in (2, 4, 6, 8, 10, 12)]
    ax.set_xticks(mdates.date2num(body))
    mm = pg.MESICE[jz]
    ax.set_xticklabels([f"{mm[11]} 25"] + [mm[m - 1] for m in (2, 4, 6, 8, 10)] + [f"{mm[11]} 26"])
    print(pg.uloz(fig, f"{ZAKLAD}{t['pripona']}.png", zvetseni=2))
