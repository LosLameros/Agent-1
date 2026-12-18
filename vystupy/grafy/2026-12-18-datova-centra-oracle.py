"""Dva grafy v jednotném vzhledu Portu (bez poznámky pod grafem), CZ + SK:
1) Plynové elektrárny pro datová centra v USA vs. emise zemí (Environmental Integrity Project, EDGAR),
2) Čtvrtletní tržby Oracle z cloudové infrastruktury (OCI) s očekáváním analytiků.
Čísla převzata z předloh od uživatele. Spouštěj z kořene repozitáře: python3 vystupy/grafy/2026-12-18-datova-centra-oracle.py
"""
import csv
import re
import sys

sys.path.insert(0, "nastroje")
import portu_grafy as pg  # noqa: E402

Z = "vystupy/grafy/2026-12-18-"
NB = pg.NBSP
FIOLA = pg.FIALOVA


def sp(text):
    """Jednopísmenné předložky a spojky (v, o, a, z, k, s, u, i) pevnou mezerou k dalšímu slovu – žádné osamělé „v“ na konci řádku."""
    return re.sub(r"(?<!\w)([vVoOaAzZkKsSuUiI]) ", "\\1\u00a0", text)

# ---- 1) Elektrárny pro datová centra ---------------------------------------------------------------
HODNOTY = [864, 768, 674, 348, 100, 39]
with open(Z + "elektrarny-datova-centra.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["zeme", "emise_mt_co2"])
    w.writerows(zip(["Plánované elektrárny pro DC v USA", "Kanada", "Německo", "Polsko", "Česko", "Slovensko"], HODNOTY))

EL = {
    "cs": dict(
        nadpis="Elektrárny pro datová centra by vypustily více než Německo",
        podnadpis=("Roční emise skleníkových plynů, v milionech tun CO₂.",
                   f"V USA je naplánováno nejméně 130 nových plynových elektráren, které mají napájet datová centra. Pokud by "
                   f"běžely naplno, vypustily by 864{NB}milionů tun ročně, tedy více než Německo i Kanada. Od dubna jejich "
                   f"počet stoupl ze 74 na 130 (o 76{NB}%)."),
        kat=["Plánované plynové elektrárny\npro datová centra v USA", "Kanada", "Německo", "Polsko", "Česko", "Slovensko"],
        leg=[("Plánované elektrárny", FIOLA), ("Celé země (2024)", pg.ZELENA)],
        zdroj="Graf: Portu, zdroje: EIP, EDGAR", pripona=""),
    "sk": dict(
        nadpis="Elektrárne pre dátové centrá by vypustili viac ako Nemecko",
        podnadpis=("Ročné emisie skleníkových plynov, v miliónoch ton CO₂.",
                   f"V USA je naplánovaných najmenej 130 nových plynových elektrární, ktoré majú napájať dátové centrá. Ak by "
                   f"bežali naplno, vypustili by 864{NB}miliónov ton ročne, teda viac ako Nemecko aj Kanada. Od apríla ich "
                   f"počet stúpol zo 74 na 130 (o 76{NB}%)."),
        kat=["Plánované plynové elektrárne\npre dátové centrá v USA", "Kanada", "Nemecko", "Poľsko", "Česko", "Slovensko"],
        leg=[("Plánované elektrárne", FIOLA), ("Celé krajiny (2024)", pg.ZELENA)],
        zdroj="Graf: Portu, zdroje: EIP, EDGAR", pripona="-sk"),
}
for t in EL.values():
    fig = pg.vodorovny(t["kat"], HODNOTY, osa_x=(0, 1000, 250), jednotka="", mista=0, zdroj=t["zdroj"],
                       barvy_sloupcu=[FIOLA] + [pg.ZELENA] * 5, nadpis=t["nadpis"], podnadpis=tuple(sp(x) for x in t["podnadpis"]),
                       legenda=t["leg"], zvyraznit=(4, 5), bez_osy=True, levy_okraj=400)
    print(pg.uloz(fig, f"{Z}elektrarny-datova-centra{t['pripona']}.png", zvetseni=2))

# ---- 2) Oracle OCI -----------------------------------------------------------------------------------
TRZBY = [3.3, 4.1, 4.9, 5.8, 7.4, 10.0]
CS_M = ["srp 25", "lis 25", "úno 26", "kvě 26", "srp 26", "lis 26"]
SK_M = ["aug 25", "nov 25", "feb 26", "máj 26", "aug 26", "nov 26"]
with open(Z + "oracle-oci.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["mesic_konce_ctvrtleti", "trzby_oci_mld_usd"]); w.writerows(zip(CS_M, TRZBY))
    w.writerow(["ocekavani_analytiku_lis_26", 9.1])
OR = {
    "cs": dict(
        nadpis="Oracle poprvé překonal 10 miliard dolarů z cloudu", mesice=CS_M, rada="Tržby z cloudové infrastruktury (OCI)",
        podnadpis=("Čtvrtletní tržby Oracle z cloudové infrastruktury, v miliardách dolarů.",
                   f"Jde o pronájem výpočetního výkonu v datových centrech, dnes hlavně pro umělou inteligenci. Tržby meziročně "
                   f"vzrostly o 146{NB}%, poprvé přesáhly 10{NB}miliard a překonaly očekávání analytiků 9,1{NB}miliardy. Růst "
                   f"zrychluje třetí čtvrtletí po sobě."),
        cil="očekávání 9,1", zdroj="Graf: Portu, zdroj: Oracle", pripona=""),
    "sk": dict(
        nadpis="Oracle prvýkrát prekonal 10 miliárd dolárov z cloudu", mesice=SK_M, rada="Tržby z cloudovej infraštruktúry (OCI)",
        podnadpis=("Štvrťročné tržby Oracle z cloudovej infraštruktúry, v miliardách dolárov.",
                   f"Ide o prenájom výpočtového výkonu v dátových centrách, dnes hlavne pre umelú inteligenciu. Tržby medziročne "
                   f"vzrástli o 146{NB}%, prvýkrát presiahli 10{NB}miliárd a prekonali očakávania analytikov 9,1{NB}miliardy. "
                   f"Rast zrýchľuje tretí štvrťrok po sebe."),
        cil="očakávanie 9,1", zdroj="Graf: Portu, zdroj: Oracle", pripona="-sk"),
}
for t in OR.values():
    fig = pg.sloupcovy(t["mesice"], {t["rada"]: TRZBY}, osa_y=(0, 12, 2), jednotka="", mista=1, zdroj=t["zdroj"],
                       barvy=[FIOLA], nadpis=t["nadpis"], podnadpis=tuple(sp(x) for x in t["podnadpis"]), cil=(5, 9.1, t["cil"]))
    print(pg.uloz(fig, f"{Z}oracle-oci{t['pripona']}.png", zvetseni=2))
