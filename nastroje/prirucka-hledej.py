#!/usr/bin/env python3
"""Hledání v offline kopii Internetové jazykové příručky ÚJČ (examples/korektor/prirucka-ujc-260330.html).

Použití: python3 -I nastroje/prirucka-hledej.py "<hledaný výraz>" [počet výsledků]
Vypíše úryvky s okolním textem a název nejbližší kapitoly, aby šlo korektuře doložit pravidlo
doslovnou citací. Výraz se hledá bez ohledu na velikost písmen, nezlomitelné mezery jsou běžné mezery.
"""
import html
import re
import sys
from pathlib import Path

SOUBOR = Path(__file__).resolve().parent.parent / "examples" / "korektor" / "prirucka-ujc-260330.html"


def nacti():
    h = SOUBOR.read_text(encoding="utf-8", errors="replace")
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    kapitoly = [(m.start(), re.sub(r"<[^>]+>", "", m.group(1)).strip()) for m in re.finditer(r"<h2[^>]*>\s*(\d+:.*?)</h2>", h, flags=re.S)]
    text = re.sub(r"<[^>]+>", " ", h)
    return h, text, kapitoly


def cisti(s):
    s = html.unescape(s).replace(" ", " ").replace("⁠", "").replace(" ", " ")
    return re.sub(r"\s+", " ", s)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    hledane = cisti(sys.argv[1]).lower()
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    h, _, kapitoly = nacti()
    # hledáme v textu po kapitolách, aby šlo uvést název kapitoly
    hranice = [k[0] for k in kapitoly] + [len(h)]
    nalezeno = 0
    for i, (pos, nazev) in enumerate(kapitoly):
        text = cisti(re.sub(r"<[^>]+>", " ", h[pos:hranice[i + 1]]))
        nizsi = text.lower()
        start = 0
        while nalezeno < limit:
            j = nizsi.find(hledane, start)
            if j < 0:
                break
            a, b = max(0, j - 200), min(len(text), j + len(hledane) + 300)
            print(f"[{cisti(nazev)}]\n…{text[a:b]}…\n")
            nalezeno += 1
            start = j + 400
        if nalezeno >= limit:
            break
    if nalezeno == 0:
        print("Nenalezeno.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
