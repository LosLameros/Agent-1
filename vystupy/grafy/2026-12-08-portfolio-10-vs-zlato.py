"""Portu Portfolio 10 (CZK) a zlato – zhodnocení v % od 8. 12. 2016 do 8. 12. 2026. CZ + SK.

Data: výkonnost modelového portfolia s rizikovým profilem 10 v CZK dodal uživatel (denní hodnoty, 2 609 dnů,
podklad `podklady/portfolio-10/`; 8. 12. 2026 má stejnou hodnotu jako 7. 12., pravděpodobně ještě nedoplněno).
Zlato: Yahoo Finance, COMEX futures GC=F (USD za unci) přepočtené kurzem USD/CZK (Yahoo, USDCZK=X); poslední dny
(od 30. 11. 2026) doplněny z Trading Economics (spot XAUUSD a USDCZK) napojením poměrem na poslední společný den.
Rozdíl futures vs. spot je do 0,5 %. Zlato je v korunách, aby bylo srovnatelné s portfoliem v CZK; v USD je
zhodnocení vyšší (sloupec zlato_usd_pct v CSV). Dny bez obchodování mají poslední známou hodnotu zlata.
Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-08-portfolio-10-vs-zlato.py
"""
import csv
import datetime as dt
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

ZAKLAD = "vystupy/grafy/2026-12-08-portfolio-10-vs-zlato"
NBSP = " "
r = list(csv.DictReader(open(ZAKLAD + ".csv", encoding="utf-8")))
d = [dt.date.fromisoformat(x["datum"]) for x in r]
port = [float(x["portfolio_10_czk_pct"]) for x in r]
zlato = [float(x["zlato_czk_pct"]) for x in r]
zlato_usd = float(r[-1]["zlato_usd_pct"])


def datum(x):
    return f"{x.day}.{NBSP}{x.month}.{NBSP}{x.year}"


imax_p = max(range(len(port)), key=port.__getitem__)
imax_z = max(range(len(zlato)), key=zlato.__getitem__)

TEXTY = {
    "cs": dict(
        nadpis="Portu Portfolio 10 a zlato za posledních 10 let",
        tucne=f"Zhodnocení od {datum(d[0])} v %, zlato v korunách.",
        sede=(f"Portfolio vydělalo {pg.cislo(port[-1], 1, '%')}, zlato {pg.cislo(zlato[-1], 1, '%')} "
              f"(v dolarech {pg.cislo(zlato_usd, 1, '%')}). Maximum mělo portfolio {datum(d[imax_p])} "
              f"({pg.cislo(port[imax_p], 1, '%')}), zlato {datum(d[imax_z])} ({pg.cislo(zlato[imax_z], 1, '%')}). "
              f"Minulé výnosy nejsou zárukou budoucích."),
        rady=("Portfolio 10", "Zlato v CZK"),
        zdroj="Graf: Portu, zdroj: Portu, Yahoo Finance, Trading Economics", pripona="", jazyk="cs"),
    "sk": dict(
        nadpis="Portu Portfólio 10 a zlato za posledných 10 rokov",
        tucne=f"Zhodnotenie od {datum(d[0])} v %, zlato v korunách.",
        sede=(f"Portfólio zarobilo {pg.cislo(port[-1], 1, '%')}, zlato {pg.cislo(zlato[-1], 1, '%')} "
              f"(v dolároch {pg.cislo(zlato_usd, 1, '%')}). Maximum malo portfólio {datum(d[imax_p])} "
              f"({pg.cislo(port[imax_p], 1, '%')}), zlato {datum(d[imax_z])} ({pg.cislo(zlato[imax_z], 1, '%')}). "
              f"Minulé výnosy nie sú zárukou budúcich."),
        rady=("Portfólio 10", "Zlato v CZK"),
        zdroj="Graf: Portu, zdroj: Portu, Yahoo Finance, Trading Economics", pripona="-sk", jazyk="sk"),
}
for t in TEXTY.values():
    fig = pg.spojnicovy(
        d, {t["rady"][0]: port, t["rady"][1]: zlato}, osa_y=(-50, 300, 50), jednotka="%", format_x="%Y", interval_let=1,
        popisky_konec=True, mista_konec=1, jednotka_konec="%", tloustka_cary=2.5, jazyk=t["jazyk"],
        zdroj=t["zdroj"], nadpis=t["nadpis"], podnadpis=(t["tucne"], t["sede"]))
    pg.uloz(fig, f"{ZAKLAD}{t['pripona']}.png", zvetseni=2)
