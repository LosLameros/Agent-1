#!/usr/bin/env python3
"""Týdenní hlídač: vypíše pražské novostavby, které od minula přibyly v katalogu novostavby.ai.

python3 -I nastroje/hlidac-novostaveb.py

Katalog zakazuje hromadné stahování a odvozené databáze (viz jeho llms.txt). Skript proto čte jen
mapu stránek, otevírá pouze nové projekty a pamatuje si jen jejich adresy (podklady/byt/videne-projekty.txt).
Zálohu a doplatek vždy ověř na webu developera.
"""
import html
import re
import sys
import urllib.request
from pathlib import Path

VIDENE = Path(__file__).resolve().parent.parent / "podklady/byt/videne-projekty.txt"
WEB = "https://www.novostavby.ai"
NAJEDNOU = 40


def stahni(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:  # síť a HTTP chyby; projekt se zkusí znovu příště
        return None


def main():
    videne = set(VIDENE.read_text().split())
    slugy = re.findall(r"/projekt/([a-z0-9-]+)", stahni(f"{WEB}/sitemap-projects.xml") or "")
    if not slugy:
        sys.exit("Katalog nevrátil žádný projekt, nejspíš se změnil web. Nic neukládám.")
    nove = sorted(set(slugy) - videne)
    praha = nenacteno = 0
    for slug in nove[:NAJEDNOU]:
        h = stahni(f"{WEB}/projekt/{slug}")
        t = re.sub(r"(?s)<(script|style|svg)[^>]*>.*?</\1>", " ", h or "")
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
        hlava = re.search(r"Nahlásit chybu (.{0,160})", t)
        if not hlava:
            nenacteno += 1
            continue
        videne.add(slug)
        if re.search(r"Praha(?: \d+)? ,", hlava[1]):
            praha += 1
            print(f"NOVÝ PROJEKT | {hlava[1][:110]}\n  {WEB}/projekt/{slug}")
    VIDENE.write_text("\n".join(sorted(videne)) + "\n")
    print(f"Nových adres: {len(nove)}, z toho v Praze: {praha}, nenačteno: {nenacteno}, "
          f"odloženo na příště: {max(0, len(nove) - NAJEDNOU)}")


if __name__ == "__main__":
    main()
