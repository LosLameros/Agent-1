#!/usr/bin/env python3
"""Vypíše volná místa z veřejných náborových nástěnek firem (Ashby, Greenhouse).

Použití:
  python3 -I nastroje/volna-mista.py                        # všechny firmy, souhrn
  python3 -I nastroje/volna-mista.py lovable --misto "Stockholm|London"
  python3 -I nastroje/volna-mista.py --nazev "financ|analyst|communicat"

Vzory --misto a --nazev jsou regulární výrazy bez ohledu na velikost písmen.
Další firmu přidej do slovníku FIRMY (název nástěnky je v adrese inzerátu).
"""
import argparse
import collections
import json
import re
import subprocess
import sys

FIRMY = {
    "cognition": ("ashby", "cognition"),
    "lovable": ("ashby", "lovable"),
    "mercor": ("ashby", "mercor"),
    "olix": ("ashby", "olix"),
    "comind": ("ashby", "comind"),
    "scale": ("greenhouse", "scaleai"),
}
ADRESY = {
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{}",
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs",
}


def nacti(system, nastenka):
    r = subprocess.run(
        ["curl", "-sS", "-f", "-m", "40", ADRESY[system].format(nastenka)],
        capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip() or f"curl skončil s kódem {r.returncode}")
    mista = []
    for x in json.loads(r.stdout)["jobs"]:
        if system == "ashby":
            lokality = [x.get("location") or ""]
            lokality += [s.get("location") or "" for s in x.get("secondaryLocations") or []]
            mista.append((x["title"].strip(), lokality, bool(x.get("isRemote")),
                          (x.get("publishedAt") or "")[:10], x["jobUrl"]))
        else:
            lokality = [s.strip() for s in x["location"]["name"].split(";")]
            mista.append((x["title"].strip(), lokality, False,
                          (x.get("updated_at") or "")[:10], x["absolute_url"]))
    return mista


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("firmy", nargs="*", help="výchozí: všechny (" + ", ".join(FIRMY) + ")")
    p.add_argument("--misto")
    p.add_argument("--nazev")
    a = p.parse_args()
    nezname = [f for f in a.firmy if f not in FIRMY]
    if nezname:
        sys.exit("Neznámá firma: " + ", ".join(nezname))
    chyba = False
    for f in a.firmy or FIRMY:
        try:
            mista = nacti(*FIRMY[f])
        except (RuntimeError, KeyError, ValueError) as e:
            print(f"\n## {f}: NEPODAŘILO SE NAČÍST ({e})")
            chyba = True
            continue
        pocty = collections.Counter(l.strip() for m in mista for l in set(m[1]))
        print(f"\n## {f}: {len(mista)} míst | "
              + ", ".join(f"{k} {v}" for k, v in pocty.most_common(8)))
        if not (a.misto or a.nazev):
            continue
        for nazev, lokality, dalku, datum, url in mista:
            kde = " | ".join(lokality) + (" | na dálku" if dalku else "")
            if a.misto and not re.search(a.misto, kde, re.I):
                continue
            if a.nazev and not re.search(a.nazev, nazev, re.I):
                continue
            print(f"- {nazev} [{kde}] {datum} {url}")
    sys.exit(1 if chyba else 0)


if __name__ == "__main__":
    main()
