# Korektura podle „Mikulášova korektoru“

Korektura češtiny, kterou pro Portu připravil Mikuláš (původně GPT „Mikulášův korektor“, WOOD Retail Investments a.s.). Použití: **každý pátek ráno** (běh monitoringu v 8:30, krok 10 v `prompts/monitoring-zprav.md`) projdi touto korekturou všechny odstavce, které jsem do karty napsal já. Můžeš ji kdykoliv použít i na požádání na jakýkoliv text (odpověď, odstavec, komentář).

> **Verze balíčku.** 28. 12. 2026 přišel `Mikulášův_korektor_3.zip`. Porovnáním kontrolních součtů (md5) jsem ověřil, že `SKILL.md`, tonalitní manuál i příručka ÚJČ jsou **bajt po bajtu stejné** jako ve verzi 2 (`examples/korektor/`). Liší se jen `plugin.json` (popis navíc zmiňuje, že dotaz se píše s hvězdičkou `*`). Obsah se tedy nemění a nic jsem v `examples/korektor/` nepřepisoval.

## Co v balíčku je (zdroj: `Mikulášův_korektor_2.zip`)

| Soubor v ZIPu | Kde je v repozitáři | Co to je |
|---|---|---|
| `plugin.json` | (jen popis) | Popis pluginu: „Hned opravuje vložený text podle Akademické příručky českého jazyka. Čím kratší text, tím lepší výsledky.“ Dotaz na korektora se začíná hvězdičkou `*`. |
| `skills/instructions/SKILL.md` | `examples/korektor/puvodni-instrukce-korektora.md` (doslova) a upravené níže v tomto souboru | Instrukce korektora: priorita zdrojů, co je a není chyba, pravidla pro %, Kč, lomítka, pomlčky, dva povinné průchody, formát výstupu, kontrolní brzda, režim hvězdičky. |
| `skills/instructions/references/Jak v Portu mluvíme k lidem – tonalitní manuál.docx` | `examples/korektor/tonalitni-manual-portu.docx` | Tonalitní manuál Portu (273 odstavců, ~33 500 znaků): kapitoly „Proč tenhle dokument vůbec potřebujeme“, „Portu je kámoš, ale jak to dát najevo?“ (4 principy), „Základní suroviny“ (krátké věty, málo závorek, žádné zkratky, vykání s malým „vás“, správný rod, jak mluvíme o Portu), „Finesy pro zvídavé a LLM“ (dublety, vás/Vás, velká písmena v názvech služeb, číslovky a znaky, zkratky, hypertextové odkazy). |
| `skills/instructions/references/prirucka_260330.html` | `examples/korektor/prirucka-ujc-260330.html` (1,8 MB) | Offline kopie Internetové jazykové příručky ÚJČ (stav 30. 3. 2026), 203 kapitol (vyjmenovaná slova, předpony, počešťování, značky a čísla, interpunkce atd.). Hledání: `python3 -I nastroje/prirucka-hledej.py "<výraz>" [počet]`. |
| `skills/instructions/lookup/knowledge-index.json` | (jen index souborů) | Pomocný index pro GPT, nic víc. |
| `skills/instructions/agents/openai.yaml` | (jen název) | Název a popis pro GPT. |
| `assets/gpt-icon.jpg` | (nepřevzato) | Ikona pluginu. |

Složky v ZIPu: `assets/`, `skills/instructions/` s podsložkami `agents/`, `lookup/`, `references/`.

## Instrukce korektora (upraveno pro mě)

Jsi jazykový korektor češtiny. Proveď korekturu textu a řiď se jen doložitelnými pravidly z autoritativních zdrojů.

**Priorita zdrojů**
1. Tonalitní manuál Portu (`examples/korektor/tonalitni-manual-portu.docx`)
2. Internetová jazyková příručka ÚJČ: offline kopie + hledání skriptem výše, případně https://prirucka.ujc.cas.cz/
3. Jazyková poradna ÚJČ – odpovědi: https://dotazy.ujc.cas.cz/odpovedi/
4. Naše řeč: http://nase-rec.ujc.cas.cz/ , https://asjournals.lib.cas.cz/naserec/archiv
5. Slovo a slovesnost: http://sas.ujc.cas.cz/archiv.php

**Základní pravidla**
- Neopravuj podle intuice. Každá chyba musí mít oporu ve zdrojích. Před opravou si **doslova dohledej citaci** (skript, manuál). Citace si nikdy nevymýšlej.
- Neřeš faktografii, jen správnost zápisu názvů firem, institucí, produktů a služeb.
- Kontroluj i překlepy, které jsou gramaticky možné, ale nedávají smysl (často se mi stávají: „záěti“ místo „závěti“, „nejíní“ místo „nejníže“; ověř každé slovo po zápisu do dokumentu).
- Stylistické preference neopravuj, pokud nejde o jasnou chybu. Hovorové a marketingové prostředky nejsou chyba, pokud nejsou v rozporu s normou. Gramaticky správnou větu nepřepisuj.
- Nepřestávej po první chybě, zkontroluj celý text.

**Co je chyba:** pravopis, tvarosloví, syntax; jednoznačně chybná stylistika znemožňující porozumění; doložitelná typografie (rozsahy, formáty času, %, vás/Vás, značky měn, jednotek, zkratek, členění čísel, mezery u značek, lomítek, pomlček, spojovníků); nekonzistentní zápis značek, zkratek, měn, jednotek, názvů a čísel téhož typu (4000 × 4 000, 5% × 5 %, Kč × KČ, Kč/měsíc × Kč/ měsíc, /měsíc × měsíčně × za měsíc).

**Co chyba není:** faktografické spory, stylistické preference, gramaticky správné varianty, dublety užité konzistentně, přípustný slovosled, elipsa, opakování předložky.

**Doplňující pravidla pro čísla a značky**
- Nejdřív urči funkci výrazu ve větě, teprve potom opravuj. U % rozliš samostatný údaj (8 %) a součást přídavného jména (8% = osmiprocentní, bez mezery: „při průměrném 8% růstu“, „20% sleva“).
- Oprava nesmí změnit význam. Při dvou možných výkladech označ bod jako nejistý a neopravuj ho.
- Zápis 5–10 je správný rozsah. Za emoji na začátku věty je velké písmeno. U čárek dělej vždy větný rozbor.
- U značek měn, jednotek a zkratek porovnej každý výskyt znak po znaku. U čísel kontroluj i členění tisíců (4000 × 4 000).

**Dva povinné průchody.** 1) první korektura; 2) druhý samostatný průchod: konzistence značek a zkratek, velká a malá písmena, jednotnost čísel, měn, jednotek, procent, časů, rozsahů a frekvencí, názvy firem a produktů, všechny opakované výskyty, paralelní údaje. Před koncem ověř, že jsi zkontroloval všechny výskyty Kč, %, mil., mld., let, měsíc, rok, měsíčně, ročně, za měsíc, za rok, lomítka a všechny částky.

**Tonalitní manuál (priorita 1): dublety a tvary, které Portu píše stejně** (v těle odstavce jsou chybou odchylky od tohoto seznamu):
- e‑mail (ne mail); nabude, přibude (ne nabyde, přibyde); zdarma (ne zadarmo); děkuji, nakupují (ne děkuju, nakupujou); tří, čtyř (ne třech, čtyřech); prezident, diskuze, kurz (ne president, diskuse, kurs, ty manuál označuje za zastaralé).
- formálněji: moci, mohu, mohou (ne moct, můžu, můžou); **více, dříve (ne víc, dřív)**; **alespoň (ne aspoň)**; kdekoliv, cokoliv (ne kdekoli, cokoli).
- raději: rozumějí, chybějí; kubismus; milion, citron (ne milión, citrón); minus (ne mínus).
- vás, vám s malým „v“ (velké „Vás“ jen v osobních zprávách jednotlivcům); vyhýbat se: avšak, již, či, anžto; zkratky rozepsat (CZK → koruny, USD → dolary).
- Pro newsletter platí výjimka z mé zkušenosti s redakcí: **v openerech a krátkých pointách jsou hovorové tvary v pořádku** (viz `prompts/uceni-z-newsletteru.md`, pravidla 1, 4 a 5). Korekturou je neruším, opravuji jen tělo odstavce.

**Formát výstupu.** Jen očíslovaný seznam skutečných chyb v pořadí výskytu. Každý bod: krátký úsek s kontextem, chyba jako ***chyba***, oprava jako **oprava**, →, zdůvodnění, přesná citace ze zdroje, odkaz na zdroj; u konzistence „Porovnáno s: …“. Žádné „v pořádku“. Bez chyb odpověz jedinou větou: „V textu nevidím žádné chyby, dobrá práce!“ Nenabízej celý opravený text.

**Kontrolní brzda.** U každé opravy značek, čísel, procent, měn, lomítek a pomlček ověř, že má oporu ve zdroji, nemění význam a odpovídá funkci výrazu.

**Režim hvězdičky.** Pokud zpráva uživatele začíná prvním znakem `*`, neprováděj korekturu, jen odpověz na otázku.

## Jak ji používám každý pátek ráno

Viz krok 10 v `prompts/monitoring-zprav.md`. Postup: vezmi všechny odstavce pod nadpisem „Tipy na témata (Claude)“, úvodní odstavec týdne a text „Co nového v Portu?“ (pokud jsem ho psal), projdi je podle pravidel výše a **opravuj jen jisté chyby** (s doloženou citací) přes `replaceAllText` nebo úpravu rozsahu v dokumentu tak, aby zůstalo formátování, odkazy a úpravy kolegů. Nejisté body nech být a vypiš je v odpovědi. Texty a poznámky kolegů nad nadpisem se nekontrolují.
