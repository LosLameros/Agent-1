# Agent-1 — Portu newsletter

Repozitář slouží ke psaní newsletterů pro Portu (česko-slovenská investiční platforma) ve stálém, zavedeném stylu.

## Struktura

- `examples/newsletters/` — archiv 10 vydání (`.docx`), reálné podklady pro styl. Čísla v názvech souborů (443–452) **neodpovídají 1:1** číslu vydání psanému uvnitř dokumentu (např. `446.docx` obsahuje vydání „#445“, `452.docx` obsahuje „#451“). Soubory `444.docx`/`445.docx` a `450.docx`/`451.docx` jsou vzájemné duplicity — reálně jde o 8 unikátních vydání.
- `.claude/agents/portu-newsletter-writer.md` — subagent, který na základě dodaných faktů/zpráv napíše nové vydání v tomto stylu. Použij ho příkazem přes Agent tool (`subagent_type: portu-newsletter-writer`) nebo o něj požádej přímo.
- `.claude/agents/Čtvrtletní zprávy.md` — subagent `ctvrtletni-zpravy`, píše čtvrtletní zprávu „Komentář k vývoji portfolií“ za poslední uzavřené čtvrtletí. Vzorové zprávy (2Q 2025 – 3Q 2026) jsou v `examples/quarterly-reports/`. Grafy za aktuální čtvrtletí patří do `podklady/RRRR-Qn/`, hotové zprávy agent ukládá do `vystupy/ctvrtletni-zpravy/`.
- `.claude/agents/Portu grafy.md` — subagent `portu-grafy`, kreslí grafy libovolného typu a tématu v jednotném vzhledu Portu: oficiální barvy fialová `#4840BB` + zelená `#00AA3C` (https://guidelines.portu.cz/barvy/), písmo Rethink Sans, legenda vlevo dole, zdroj vpravo dole, bez loga. Od 13. 11. 2026 platí nový design podle vzoru `examples/grafy/vzor-take-two.png`: nadpis a šedý podnadpis s tučnou první větou v obrázku, u jedné řady jemná výplň pod čarou a vyznačené maximum a poslední hodnota s datem; tabulky s fialovou hlavičkou, výchozí bez nadpisu v obrázku, s minimálními okraji, větším záhlavím a výstupem 3600 px PNG + SVG (vzor `vystupy/grafy/2026-11-25-slozeni-portfolia.png`). Kreslí přes modul `nastroje/portu_grafy.py` (písmo v `nastroje/fonty/`), výstupy (PNG + CSV + skript) ukládá do `vystupy/grafy/`.
- **Týdenní tabulka trhů do newsletteru (CZ + SK):** každý pátek po pokynu uživatele se čtou data ze Sheetu NL tabulka (list „Newsletter - analytici“, ID `184xlp1LQJake0NkcwIxkdzjUmt3xjek2HBsc5hR-Hdc`) a přes `nastroje/newsletter_trhy.py` se vytvoří česká a slovenská tabulka; obě se pak automaticky nahrají do soukromého Slack kanálu `#newsletter-analytici`; postup v kapitole 5a promptu `.claude/agents/Portu grafy.md`.
- `prompts/clanky-portu.md` — master prompt pro články do Portu Magazínu (vstupní proměnné, rešerše, struktura, styl, produktové napojení, compliance, sebekontrola).

## Styl newsletteru Portu

Vychází z analýzy 8 unikátních vydání (#443–#451, ~1300 slov/vydání). Kompletní pravidla viz system prompt agenta; shrnutí:

- **Formát:** na prvním řádku `Návrhy na nadpis: xxx // xxx // xxx // xxx` (čtyři kandidáti na název vydání), pak `#číslo - opener`, pak odstavec s týdenním shrnutím trhů (nálada týdne jednou větou → konkrétní % pohyby indexů), pak 12–20 samostatných zpráv, sekce „Co nového v Portu?“ na konci, sign-off „Hezký víkend!“.
- **Zprávy:** jedno téma = právě jeden odstavec (nikdy nerozdělovat ani neslučovat). Každý odstavec **max. 700 znaků včetně mezer** (medián v archivu je 554, 92 % odstavců je pod 700).
- **Opener:** úderný nadpis odstavce, ideálně 2–3 slova, **maximálně 4 slova**, ideálně vtipný (hříčka, otázka, narážka) a musí okamžitě shrnout celý odstavec.
- **Věty:** krátké, aktivní rod (trpný rod prakticky nepoužívat), vzorec fakt/číslo → kontext/příčina → důsledek nebo odlehčený komentář.
- **Čísla:** vysoká hustota (cca 1 číslo na 2 věty), vždy v kontextu srovnání (meziročně, „nejvíce od...“, vs. konkurence), ne holá čísla.
- **Tón:** věcný, mírně ironický/vtipný, nikdy bulvární ani vulgární. Žádná přímá investiční doporučení („kupte/prodejte“), žádné emoji, žádný žargon bez vysvětlení v téže větě, žádné dlouhé souvětí.

## Články pro Portu Magazín

Při psaní článků pro Portu Magazín vždy dodržuj strukturu a pravidla ze souboru `prompts/clanky-portu.md`.

## Spolupráce

- Čtvrtletní zprávy existují ve dvou verzích (`.md` a `.docx` ve `vystupy/ctvrtletni-zpravy/`). Každou úpravu textu proveď v `.md` a hned znovu vygeneruj Word přes `node nastroje/zprava-do-wordu.js <md> <podklady/RRRR-Qn> <docx>`, aby byly obě verze vždy stejné.
- Před odesláním čtvrtletní zprávy i každé navržené úpravy (i jen jedné věty) ji zkontroluj podle odborné revize v kapitole 8a promptu `.claude/agents/Čtvrtletní zprávy.md`.
- Připomínka nebo dotaz od uživatele **neznamená automaticky požadavek na změnu**. Uživatel chce kritický názor a samostatný postoj: nejdřív posuď, zda má připomínka pravdu, a obhaj nebo uprav své řešení podle faktů. Měň jen to, co je opravdu potřeba, a když nesouhlasíš, řekni proč.

## Poznámka

Newsletter vždy píšeme v češtině.
