#!/usr/bin/env python3
"""Co se o bytu dá vyčíst z textu inzerátu: mezonet, WC zvlášť, průchod kuchyní nebo obývákem, průchozí pokoj.

Výsledek drží podklady/byt/z-inzeratu.txt ("číslo značky vloženo otisk"), každý inzerát se čte jen jednou.
Značky: m mezonet, w WC zvlášť, k přes kuchyň, o přes obývák, p průchozí pokoj, - nic z toho text neuvádí.
"""
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor

SLOVA = {"m": "mezonet", "w": "WC zvlášť", "k": "do pokoje nebo koupelny přes kuchyň",
         "o": "do pokoje nebo koupelny přes obývák", "p": "průchozí pokoj"}
WC = r"(?:wc|toalet\w*|záchod\w*)"
ZVLAST = r"(?:samostatn\w+|oddělen\w+|zvlášť|separátn\w+)"
MISTNOST = r"(?:ložnic\w*|pokoj\w*|koupeln\w*)"
VSTUP = r"(?:přístupn\w+|přístup|vstup\w*|vchod\w*|průchod\w*)"


def znacky(data):
    text = re.sub(r"\s+", " ", data.get("description") or "").lower()
    trida = (data["params"].get("flatClass") or {}).get("value")
    z = ""
    if trida == 1 or trida != 4 and re.search(r"(?:tento|nabízíme|prodej\w*|novostavb\w+) (?:\w+ ){0,2}mezonet|mezonetov(?:ý|ého) byt", text):
        z += "m"
    if re.search(rf"{ZVLAST},? (?:\w+ )?{WC}\b|\b{WC}(?: \([^)]*\))?(?: je| jsou)?(?: pak| také| zcela)? {ZVLAST}|koupeln\w* a {WC} (?:jsou )?(?:zvlášť|odděl\w+|samostatn\w+)"
                 rf"|{WC} a koupeln\w* (?:jsou )?(?:zvlášť|odděl\w+|samostatn\w+)", text):
        z += "w"
    for znak, kudy in (("k", r"kuchyn\w*|kuchyň\w*"), ("o", r"obýva\w+|obytn\w+")):
        if re.search(rf"{MISTNOST}(?:(?!balk|teras|lodži|šatn|komor|předzahr)[^.;]){{0,40}}{VSTUP} (?:\w+ )?(?:z|ze|přes|skrz) (?:{kudy})|(?:{kudy})[^.;,]{{0,30}}(?:se vstupem|s průchodem|je vstup) do {MISTNOST}", text):
            z += znak
    if re.search(r"(?<!ne)průchozí(?:m|ch|ho)? (?:\w+ )?(?:pokoj|ložnic)|(?:pokoj\w*|ložnic\w*) (?:je|jsou) průchozí", text):
        z += "p"
    return z or "-"


def otisk(byt, data):
    """Otisk bytu (ulice, dispozice, plocha, patro) na poznání téhož bytu pod jiným číslem; "-" když chybí údaj."""
    l, patro = byt["locality"], data["params"].get("floorNumber")
    if not l.get("street") or patro is None:
        return "-"
    klic = f"{l.get('citypart')}|{l['street']}|{byt['advert_name']}|{patro}"
    return hashlib.sha1(klic.encode()).hexdigest()[:12]


def doplnit(ceny, byty, chtene, strop):
    """Dočte nejvýš `strop` dosud nečtených inzerátů a vrátí {číslo: (značky, vloženo, otisk)} a čísla nově čtených.

    Stažené inzeráty v souboru zůstávají, aby se poznal byt vložený znovu pod jiným číslem.
    """
    soubor = ceny.KOREN / "podklady/byt/z-inzeratu.txt"
    zname = {}
    for r in soubor.read_text().splitlines() if soubor.exists() else []:
        c, *zbytek = r.split()
        zname[c] = tuple(zbytek + ["?", "-"][len(zbytek) - 1:])

    def jeden(c):
        try:
            html = ceny.pes.stahni(ceny.pes.odkaz(byty[c]))
            stav = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)[1])
            data = next(q["state"]["data"] for q in stav["props"]["pageProps"]["dehydratedState"]["queries"]
                        if isinstance(q["state"]["data"], dict) and "params" in q["state"]["data"])
            z = zname[c][0] if c in zname else znacky(data)  # ručně opravené značky se nepřepisují
            return c, (z, (data["params"].get("since") or "-")[:10], otisk(byty[c], data))
        except Exception:  # stažený nebo nečitelný inzerát se zkusí zítra znovu
            return c, None

    chybi = [c for c in chtene if c not in zname or zname[c][1] == "?"]
    with ThreadPoolExecutor(3) as e:
        nove = {c: z for c, z in e.map(jeden, chybi[:strop]) if z}
    zname.update(nove)
    soubor.write_text("".join(f"{c} {' '.join(z)}\n" for c, z in sorted(zname.items())))
    print(f"Z inzerátů přečteno {len(nove)}, zbývá {len(chybi) - len(nove)}")
    return zname, set(nove)
