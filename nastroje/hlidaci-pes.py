#!/usr/bin/env python3
"""Hlídací pes: nové byty 3+kk, 3+1 a 4+kk k prodeji v Praze 1–8 do 15 mil. Kč na Sreality.

python3 -I nastroje/hlidaci-pes.py          vypíše nové a zapamatuje je
python3 -I nastroje/hlidaci-pes.py --start  jen zapamatuje vše, co je v nabídce teď
Viděné inzeráty drží v podklady/byt/videne.txt. Když soubor chybí, vypíše inzeráty od včerejška.
"""
import http.client
import json
import math
import re
import sys
import time
import urllib.request
from pathlib import Path

VIDENE = Path(__file__).resolve().parent.parent / "podklady/byt/videne.txt"
CENA_DO = 15_000_000
API = (
    "https://www.sreality.cz/api/v1/estates/search?category_main_cb=1&category_type_cb=1"
    "&category_sub_cb=6,7,8&locality_country_id=112&locality_region_id=10"
    "&locality_district_id=5001,5002,5003,5004,5005,5006,5007,5008"
    f"&price_to={CENA_DO}&limit=100"
)


def stahni(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for pokus in range(4):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except (OSError, http.client.HTTPException):
            if pokus == 3:
                raise
            time.sleep(2 * (pokus + 1))


def vse(navic=""):
    vysledky, offset = [], 0
    while True:
        d = json.loads(stahni(f"{API}&offset={offset}{navic}"))
        davka = d["results"]
        vysledky += davka
        offset += len(davka)
        if not davka or offset >= d["pagination"]["total"]:
            return vysledky


MIN_M2 = 65
# Panelový dům tu obvykle stojí v běžné městské zástavbě, jinde v Praze se bere jako sídliště.
CTVRTI_MIMO_SIDLISTE = {"Nové Město", "Staré Město", "Malá Strana", "Josefov", "Hradčany", "Vyšehrad", "Vinohrady", "Žižkov",
                        "Holešovice", "Smíchov", "Dejvice", "Bubeneč", "Střešovice", "Břevnov", "Vršovice"}
ULICE_SIDLIST = {"Ostromečská", "K lučinám", "Habrová", "Uzbecká", "Taškentská"}  # sídliště uvnitř těchto čtvrtí


def na_sidlisti(x):
    """Odhad podle čtvrti a ulice; pole „umístění objektu“ na Sreality makléři většinou nevyplňují."""
    l = x["locality"]
    return l.get("citypart") not in CTVRTI_MIMO_SIDLISTE or l.get("street") in ULICE_SIDLIST


def maly(x):
    """Byt pod MIN_M2 podle názvu inzerátu; bez uvedené plochy se nevyřazuje."""
    m = re.search(r"(\d+)\s*m²", x["advert_name"])
    return bool(m) and int(m[1]) < MIN_M2


def nevhodne(stahni_vse):
    """Čísla bytů, které uživatel nechce: panelák na sídlišti (ne novostavba) a družstevní byt."""
    panel = {str(x["hash_id"]): x for x in stahni_vse("&building_type=5")}
    nove = {str(x["hash_id"]) for x in stahni_vse("&building_type=5&building_condition=4,5,6")}
    druzstevni = {str(x["hash_id"]) for x in stahni_vse("&ownership=2")}
    if not panel or not druzstevni:
        sys.exit("Sreality nevrátily panelové nebo družstevní byty, filtr se nejspíš změnil. Nic neukládám.")
    return {c for c, x in panel.items() if c not in nove and na_sidlisti(x)} | druzstevni


def odkaz(x):
    l = x["locality"]
    misto = "-".join(l.get(k) or "" for k in ("city_seo_name", "citypart_seo_name", "street_seo_name"))
    return f"https://www.sreality.cz/detail/prodej/byt/{x['category_sub_cb']['name']}/{misto}/{x['hash_id']}"


def stavba(url):
    try:
        m = re.search(r'"buildingType":\{"name":"([^"]*)"', stahni(url))
        return m.group(1) if m else "neuvedeno"
    except (OSError, http.client.HTTPException):
        return "nezjištěno"


def od_centra(x):
    l = x["locality"]
    lat, lon = l.get("gps_lat"), l.get("gps_lon")
    if lat is None or lon is None:
        return 99.0
    # km od Václavského náměstí
    return math.hypot((lat - 50.0813) * 111.2, (lon - 14.4280) * 71.4)


def za_metr(cena, nazev):
    """Cena za m² podle plochy v názvu inzerátu ("3+kk 62 m²"); 0 = nelze spočítat."""
    m = re.search(r"(\d+)\s*m²", nazev)
    return round(cena / int(m[1])) if m and int(m[1]) and cena > 1 else 0


def main():
    start = "--start" in sys.argv
    videne = set(VIDENE.read_text().split()) if VIDENE.exists() else None
    nabidka = vse()
    if not nabidka:
        sys.exit("Sreality nevrátily žádný inzerát, nejspíš se změnil web. Nic neukládám.")
    if start:
        nove = []
    elif videne is None:
        print("POZOR: paměť viděných inzerátů chybí, vypisuji jen inzeráty od včerejška.")
        nove = vse("&advert_age_to=2")
    else:
        nove = [x for x in nabidka if str(x["hash_id"]) not in videne]
    if nove:
        pryc = nevhodne(vse)
        vhodne = [x for x in nove if str(x["hash_id"]) not in pryc and not maly(x)]
    else:
        vhodne = []
    print(f"V nabídce: {len(nabidka)}, nových: {len(vhodne)} (vynecháno sídlištních paneláků, družstevních a pod {MIN_M2} m²: {len(nove) - len(vhodne)})")
    for x in sorted(vhodne, key=od_centra):
        l = x["locality"]
        u = odkaz(x)
        cena = f"{x['price_czk'] / 1e6:.2f} mil." if x.get("price_czk", 0) > 1 else "cena na dotaz"
        metr = za_metr(x.get("price_czk") or 0, x.get("advert_name", ""))
        if metr:
            cena += f" | {metr:,} Kč/m²".replace(",", " ")
            if metr < 60_000:
                cena += " (POZOR: nejspíš jen odstupné nebo část ceny)"
        print(
            f"- {x['category_sub_cb']['name']} | {l.get('district')} {l.get('citypart') or ''}, "
            f"{l.get('street') or 'ulice neuvedena'} | {x.get('advert_name', '').split(' ', 2)[-1]} | "
            f"{cena} | {od_centra(x):.1f} km od centra | stavba: {stavba(u)} | {u}"
        )
    VIDENE.parent.mkdir(parents=True, exist_ok=True)
    ids = (videne or set()) | {str(x["hash_id"]) for x in nabidka}
    VIDENE.write_text("\n".join(sorted(ids)) + "\n")


if __name__ == "__main__":
    main()
