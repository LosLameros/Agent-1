#!/usr/bin/env python3
"""Stáhne inzerát ze Sreality: údaje (cena, plocha, popis, parametry) a všechny fotky.

Použití: python3 -I nastroje/sreality-inzerat.py <url> <cílová složka>
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0"}


def stahni(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()


def najdi(uzel):
    """Najde v datech stránky slovník inzerátu (má cenu i fotky)."""
    if isinstance(uzel, dict):
        if "priceCzk" in uzel and "images" in uzel:
            return uzel
        deti = uzel.values()
    elif isinstance(uzel, list):
        deti = uzel
    else:
        return None
    for d in deti:
        nalez = najdi(d)
        if nalez:
            return nalez
    return None


def main():
    url, cil = sys.argv[1], Path(sys.argv[2])
    if urllib.parse.urlparse(url).hostname != "www.sreality.cz":
        sys.exit("Očekávám odkaz na www.sreality.cz")
    html = stahni(urllib.parse.quote(url, safe=":/?=&%+")).decode("utf-8", "replace")
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    inzerat = najdi(json.loads(m.group(1))) if m else None
    if not inzerat:
        sys.exit("Data inzerátu ve stránce nejsou (stažený inzerát, nebo změna webu).")
    cil.mkdir(parents=True, exist_ok=True)
    (cil / "inzerat.json").write_text(
        json.dumps(inzerat, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    fotky = sorted(inzerat.get("images") or [], key=lambda f: f.get("order") or 0)
    ulozeno = 0
    for i, f in enumerate(fotky, 1):
        u = f.get("url") or ""
        host = urllib.parse.urlparse("https:" + u).hostname or ""
        if not host.endswith(".sdn.cz"):
            continue
        ai = "_AI" if f.get("isAiEdited") else ""
        try:
            data = stahni("https:" + u + "?fl=res,1800,1800,1|shr,,20|jpg,80")
        except OSError as e:
            print(f"fotka {i}: nestažena ({e})")
            continue
        (cil / f"foto_{i:02d}{ai}.jpg").write_bytes(data)
        ulozeno += 1
    print(f"cena: {inzerat.get('priceCzk')} Kč, fotek: {ulozeno}/{len(fotky)}, složka: {cil}")


if __name__ == "__main__":
    main()
