#!/usr/bin/env python3
"""Kontrola akciového výhledu podle prompts/akciovy-vyhled.md.

Použití: python3 -I nastroje/kontrola-vyhledu.py <soubor.md|txt>
Kontroluje jen text nad prvním oddělovačem '---'. Při chybě skončí kódem 1.
"""
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
text = re.split(r"(?m)^---\s*$", text)[0].strip()
odstavce = [o for o in re.split(r"\n\s*\n|\n", text) if o.strip()]
vety = re.split(r"(?<=[.!?])\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])", " ".join(odstavce))
chyby, varovani = [], []

OBRATY = (r"podle (mě|mého|mne)|dle (mě|mého|mne)|můj názor|mého názoru|z mého pohledu|za mě\b|"
          r"osobně|\bmyslím\b|domnívám se|mi (přijde|přijdou|připadá|připadají)|mám za to")
FIRMY = (r"nvidi|micron|sandisk|microsoft|alphabet|google|amazon|\bmet[ay]\b|apple|tesl[ay]|oracl|broadcom|"
         r"openai|anthropic|spacex|nscale|coreweave|\btsmc\b|samsung|hynix|\basml\b|čez|komerční bank|monet[ay]|"
         r"erste|goldman|j\.?p\.? ?morgan|amundi|morgan stanley|citi\b|huang|altman|musk")
PROGNOZA = r"\bporost|čekám|\bpočítám s|jednocifern|dvoucifern|optimistick|pesimistick"

for i, o in enumerate(odstavce, 1):
    for m in re.finditer(OBRATY, o, re.I):
        chyby.append(f"odst. {i}: zakázaný obrat „{m.group(0)}“")
    for m in re.finditer(FIRMY, o, re.I):
        chyby.append(f"odst. {i}: jméno firmy nebo osoby „{m.group(0)}“")
    if re.match(r"\s*(#|[-*•] |\d+[.)] |\*\*)", o):
        chyby.append(f"odst. {i}: nadpis, odrážka nebo tučný úvod")
    if re.search(r" [–—-] ", o):
        chyby.append(f"odst. {i}: pomlčka jako interpunkce")
for m in re.finditer(PROGNOZA, odstavce[0], re.I):
    chyby.append(f"odst. 1: prognóza bez zdůvodnění („{m.group(0)}“), patří až za argumenty")
slov = len(text.split())
if not 650 <= slov <= 850:
    varovani.append(f"délka {slov} slov (cíl 700 až 800)")
if not re.search(r"zisk", text) or not re.search(r"Evrop", text) or not re.search(r"[Rr]ozvíjející", text):
    chyby.append("chybí výhled zisků, Evropa nebo rozvíjející se trhy")
for v in vety:
    if len(v.split()) > 32:
        varovani.append(f"dlouhá věta ({len(v.split())} slov): {v[:70]}…")

print(f"{slov} slov, {len(odstavce)} odstavců")
for x in chyby:
    print("CHYBA:", x)
for x in varovani:
    print("POZOR:", x)
print("V pořádku." if not chyby else f"Chyb: {len(chyby)}")
sys.exit(1 if chyby else 0)
