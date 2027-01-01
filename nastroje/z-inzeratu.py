#!/usr/bin/env python3
"""Co se o bytu dá vyčíst z textu inzerátu: mezonet, WC zvlášť, průchod kuchyní nebo obývákem, průchozí pokoj.

Výsledek drží podklady/byt/z-inzeratu.txt ("číslo značky"), každý inzerát se čte jen jednou.
Značky: m mezonet, w WC zvlášť, k přes kuchyň, o přes obývák, p průchozí pokoj, - nic z toho text neuvádí.
"""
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


def doplnit(ceny, byty, chtene, strop):
    """Dočte nejvýš `strop` dosud nečtených inzerátů a vrátí {číslo: značky}."""
    soubor = ceny.KOREN / "podklady/byt/z-inzeratu.txt"
    zname = dict(r.split() for r in soubor.read_text().splitlines()) if soubor.exists() else {}

    def jeden(c):
        try:
            html = ceny.pes.stahni(ceny.pes.odkaz(byty[c]))
            stav = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)[1])
            dotazy = stav["props"]["pageProps"]["dehydratedState"]["queries"]
            return c, znacky(next(q["state"]["data"] for q in dotazy
                                  if isinstance(q["state"]["data"], dict) and "params" in q["state"]["data"]))
        except Exception:  # stažený nebo nečitelný inzerát se zkusí zítra znovu
            return c, None

    chybi = [c for c in chtene if c not in zname]
    with ThreadPoolExecutor(3) as e:
        nove = {c: z for c, z in e.map(jeden, chybi[:strop]) if z}
    zname.update(nove)
    soubor.write_text("".join(f"{c} {z}\n" for c, z in sorted(zname.items()) if c in byty))
    print(f"Z inzerátů přečteno {len(nove)}, zbývá {len(chybi) - len(nove)}")
    return zname
