# Co jsme se naučili z finálních newsletterů

Tenhle soubor je „paměť stylu“. Monitoring ho čte před psaním odstavců (viz `prompts/monitoring-zprav.md`). Každé pondělí ho aktualizuje pondělní analýza: porovná, co monitoring do karty navrhl (archiv `vystupy/newsletter-uceni/navrhy/`), s tím, co kolegové nakonec odeslali (`vystupy/newsletter-uceni/finalni/`), a zapíše, co se opakuje. Cíl: aby kolegové odstavce museli přepisovat co nejméně.

Pravidla zde **doplňují** pravidla v `prompts/monitoring-zprav.md`, nepřebíjejí je: délka odstavce, žádné „podle…“, odkaz na slovese a čeští zdroje platí vždy.

## Pravidla naučená z úprav kolegů

(Číslo v závorce = kolik vydání to potvrdilo. Pravidlo se přidá z jednoho rozboru, ale když ho další vydání vyvrátí, zruší se.)

1. **Spisovněji, přesněji a číslicemi (2×).** Kolegové mění hovorové „víc“ na „více“ (7× v #467, znovu u Colt CZ v #468), „kterékoli“ na „kterékoliv“, „Pár z nich“ na „Několik z nich“, „Výnosy“ na „Obrat“, „tahá je“ na „tahounem jsou“, „o 34 % víc než v pátek“ na „o 34 % více, než kolik stála před oznámením obchodu“. Počty píšou číslicí („v deseti z 12 bodů“ → „v 10 z 12 bodů“, „čtvrt procentního bodu“ → „0,25 procentního bodu“, „ve 3. čtvrtletí“). Zkratky bez vysvětlení škrtají („jádrová inflace PCE“ → „jádrová inflace“). Piš rovnou „více“, číslice a bez nevysvětlených zkratek.
2. **Přesná zaokrouhlení (1×).** „přes 10 %“ → „zhruba 10 %“, „skoro čtvrtinu“ → „více než čtvrtinu“, „skoro 40 %“ → „přes 40 %“. Slovo „přes“ nebo „skoro“ používej jen tehdy, když je to doslova pravda, jinak „zhruba“, „téměř“, „více než“.
3. **Rychle stárnoucí čísla nahrazuj trvalou kotvou (2×).** V #467 kolegové přepsali ceny podle stavu při odeslání (zlato 3 800 → 3 550 dolarů, bitcoin 64 → 61 tisíc). V #468 pak škrtli sled denních kurzů (Zscaler 229 a CrowdStrike 209 dolarů, Nvidia „do středy odevzdala téměř 10 %“, úterní a středeční zavírací ceny Anthropicu) a nechali jedno trvalé číslo: „od říjnového maxima ztrácí akcie 38 %“, první den 97,17 dolaru, „v úterý klesly pod cenu z IPO“. Piš jedno číslo, které za týden stále platí (od maxima, od IPO, týdenní pohyb), a ceny, které se mění každý den, ověř těsně před zápisem a v pátek obnov.
4. **Opener: prostý, nebo opravdu dobrá hříčka (2×).** V #468 prošla beze změny polovina openerů, všechny prosté a popisné („Stávka na dohled“, „Huawei u poroty neuspěl“, „Rekord nad rekordy“, „Letenky poletí nahoru“, „Kiwi letí k Expedii“, „Colt CZ nabíjí zisk“). Neurčité metafory se opravují buď na prostý opener („Hlídač spolkne hlídače“ → „CrowdStrike kupuje Zscaler“, v #467 „Jestřábi v přesile“ → „Jestřábi zvyšují sazby“), nebo na hříčku z jména či zkratky firmy („Mravenec ztratil dech“ pro Anthropic s tickerem ANT, „Muskovy dárečky“, „Pracuj tvrdě, Jensene“, „Cla jsou zpět!“). Nemáš-li hříčku z jména, názvu nebo čísla, napiš prostý opener ve tvaru firma + sloveso + předmět, ne vlastní metaforu. **Doplněno 4. 12. 2026:** autor chce poutavější, klidně mírně sarkastické nebo vtipné openery i návrhy na nadpis (minimálně 10). Rozpor s pozorováním výše řeš takto: vtip ano, ale konkrétní (jméno, číslo, narážka, kterou čtenář hned pochopí) a opener musí pořád shrnout odstavec.
5. **Pointa je kratší, hovorová a nikdy fakt (2×).** Moje „Klasika: kupuj fámy, prodávej zprávy“ → „Prostě akciová loupež za bílého dne“; „…zjistil, že nejistota je on sám“ → „…s tím to letos vypadá nejistě“; „Pro Brno je to velký exit“ → „Tomu říkáme exit jak Brno“; „po 13 letech čekání nezklamala ani hráče, ani účetní“ → „těch 13 let čekání se zřejmě vyplatilo hráčům i účetním“. Věcné závěry místo pointy (Cla: „v platnost se může dostat až v lednu“, Anthropic: „Kdo upsal akcie v IPO, je teď poprvé v mínusu“) kolegové nahrazují glosou nebo je škrtají. Glosy navíc dopisují sami, často jako návaznost na seriál nebo jiný odstavec („Kdo si myslel, že seriál o clech je u konce…“, u Huawei „doporučujeme kontaktovat mezinárodní linku – Jensena Huanga“). Piš pointu krátkou a hovorovou, nebo žádnou, a nesnaž se o chytrost.
6. **Plné věty místo telegrafických a nejasných (2×).** „Anthropic prodal akcie za 83 dolarů, nad plánovaným rozpětím 70–78 dolarů, a získal přes 81 miliard“ → „stanovil cenu jedné akcie na 83 dolarů, což bylo nad očekávaným rozmezím… Získal tak přes 81 miliard…“. Colt CZ: „Čtvrté čtvrtletí ale podle firmy ovlivní i vývozní licence“ → „Ve čtvrtém čtvrtletí firma čeká velký objem dodávek, jejich načasování ale částečně závisí na tom, kdy dostane vývozní licence.“ Čísla spojuj do souvětí se „což“, „totiž“, „při této ceně“ a „tak“, a každou větu piš tak, aby byla srozumitelná i bez znalosti zdroje.
7. **Škrtají se drobnosti, přidává se příčina a perspektiva (2×).** Pryč šly ticker (v #467), výčet devíti zemí u hybridů, zisk a tržby easyJetu v librách, úspora 500 milionů a podíl zakladatele u Zscaleru, předobchodní pohyby. Přidává se **proč** a **jak to vidí druhá strana**: „CrowdStrike odepsal 9 %, protože cenovka se zdá trhům vysoká“; Anthropic „za poklesem stojí prodej akcií insiderů a obavy z výdajů na AI“; VW „s domácí výrobou přestává být konkurenceschopný kvůli ceně práce“; evropské automobilky mají problém s cenou elektřiny a mzdami; u SpaceX přepočet „na dítě 255 dolarů, asi 2 % Muskova jmění“. Do každého odstavce o firmě nebo pohybu trhu dej příčinu a kontext místo posledního čísla navíc.
8. **Délka (2×, od 4. 12. 2026 platí nové pravidlo autora).** Cca 80 % odstavců maximálně 5,5 řádku (zhruba 550 znaků), čím kratší, tím lépe; jen cca 20 % smí mít až 6,5 řádku (zhruba 650 znaků). Dřívější měření: moje návrhy 478 vs 484 znaků (#467) a 447 vs 486 (#468, 13 dvojic), finální odstavce 370–575 znaků, hlavní příběh týdne (Huang) 651. Cílit tedy ~400–520 znaků, nic neroztahovat vatou, přidat jen příčinu nebo kontext. Podrobně viz `monitoring-zprav.md`, pravidlo „Délka“.
9. **Témata, která jsem minul (1×, #467).** Kolegové do vydání dopsali makro (inflace v EU 4 %), regulaci (americké exportní licence na čipy), bankovní M&A (UniCredit a Commerzbank), výsledky Nvidie a „Bring back Jensen“. V #468 už nic podstatného nedopsali, kromě úvodu týdne a sekce o Portu (to dělají vždy sami). Hlídej dál regulaci čipů a exportní omezení, evropskou inflaci a velké bankovní fúze.
10. **Související příběhy slučuj, zastaralé tržní souhrny nepiš (1×).** Moje dva odstavce o palivu a aerolinkách (easyJet, Norse Atlantic) kolegové spojili do jednoho („Letenky poletí nahoru“, Norse je jedna věta). Odstavce o pádu trhů z minulého týdne („Černý pátek předčasně“, „Soul zatahuje brzdu“) vypadly a nahradil je jejich vlastní úvod týdne. Když už je v kartě odstavec k širšímu tématu, doplň nový fakt do něj (nebo napiš jen tehdy, když jde o samostatnou zprávu), a tržní recap minulého týdne si nechej na úvod, který píšou kolegové.
11. **Makro: stejný styl jako zbytek (1×, autor potvrdil 4. 12. 2026).** V odeslaném vydání mají i makroodstavce krátký název (2–4 slova) a věta se závěrem je až první věta textu: „Dvě tváře ekonomiky. Americká ekonomika je silná, problémem ale zůstává inflace…“, „Španěl u kormidla v ECB. Novým šéfem by měl být…“, „Cla jsou zpět!“. Moji ECB odstavec přepsali tak, že zůstaly dvě věty o nástupci Lagardeové, personální výčet (Knot, Brunnermeier, Boone) šel pryč a přibyl důsledek pro sazby („Prvořadým cílem je nadále snížit inflaci… na prosincovém zasedání by měla depozitní sazba vzrůst na 2,75 %“). Piš makro s důsledkem pro sazby hned za úvodní větou a vynech personální a procedurální detaily. **Platí v monitoringu:** opener je krátký tučný název (2–4 slova), ne celá věta, a odkaz je jen na jednom slovesu (4. 12. autor nechal přepsat Fed, inflaci eurozóny a Francii s dlouhým tučným openerem).

## Typy zpráv, které se do vydání dostávají (hledej podobné)

Podle #467 a #468 (doplňuje se každé pondělí, viz rozbor). Vybírej zprávy těchto typů, v tomto pořadí důležitosti:

1. **Velký příběh týdne a jeho vývoj** (Nvidia a Huang, Anthropic po IPO): odstavec přežije, kolegové ho jen dolaďují a dávají na začátek.
2. **Obchody a převzetí velkých firem** (CrowdStrike–Zscaler, Expedia–Kiwi.com, UniCredit–Commerzbank) a **IPO**: vždy projdou, nejlépe s českou nebo pražskou vazbou.
3. **Makro a centrální banky** (USA, ECB, ČNB, cla): píše je často hlavní ekonom, my doplňujeme to, co nestihl, s důsledkem pro sazby.
4. **Regulace a geopolitika s dopadem na firmy** (cla, hybridy z Číny, exportní licence na čipy, Huawei u soudu).
5. **České tituly a čeští podnikatelé** (Colt CZ, Kiwi.com, ČNB a hypotéky).
6. **Rekordy a popkultura s číslem** (GTA, Muskovy dárky dětem): krátké, lehké, s pointou.
7. **Odvětvová krize s konkrétním viníkem** (palivo a aerolinky): jeden odstavec za téma, související zprávy do něj slučuj.

Vypadávají: souhrny pádů a růstů trhu z minulého týdne, regionální burzy bez příběhu (Soul), druhý odstavec k tématu, které už v kartě je.

## Příklady před/po (nejpoučnější úpravy)

**Pointa (GTA, vydání 467)**
- Moje: „…Analytici přitom za laťku spokojenosti brali 1,9 miliardy. Klasika: kupuj fámy, prodávej zprávy.“
- Finále: „…od začátku roku jsou zhruba o 18 % níž. Prostě akciová loupež za bílého dne.“

**Struktura věty (Anthropic IPO, 467)**
- Moje: „Anthropic prodal akcie za 83 dolarů, nad plánovaným rozpětím 70–78 dolarů, a získal přes 81 miliard dolarů. Překonal tak dosavadní rekord SpaceX.“
- Finále: „Anthropic při svém vstupu na burzu stanovil cenu jedné akcie na 83 dolarů, což bylo nad očekávaným rozmezím 70–78 dolarů. Získal tak přes 81 miliard dolarů a překonal dosavadní rekord SpaceX.“

**Opener a aktualizace čísla (Fed, 467)**
- Moje: „Jestřábi v přesile. … Pár z nich by v prosinci přidal rovnou víc než čtvrt bodu … srazily zlato poprvé od září 2025 pod 3 800 dolarů za unci.“
- Finále: „Jestřábi zvyšují sazby. … Několik z nich by v prosinci přidalo rovnou více než čtvrt bodu … srazily zlato až k 3 550 dolarům za unci, více než třetinu pod lednovým rekordem.“

**Prostý opener a příčina (Zscaler, 468)**
- Moje: „Hlídač spolkne hlídače. … Akcie Zscaleru v pondělí vyskočily o 18 % na 229 dolarů, investoři kupce ale zchladili a CrowdStrike spadl o 9 % na 209 dolarů. Spojením má ročně ušetřit 500 milionů dolarů…“
- Finále: „CrowdStrike kupuje Zscaler. … Akcie Zscaleru v pondělí vyskočily o 18 %, protože jeho akcionáři dostanou za akcii zhruba 260 dolarů… CrowdStrike naopak odepsal 9 %, protože cenovka se zdá trhům vysoká.“

**Nejasná věta (Colt CZ, 468)**
- Moje: „Čtvrté čtvrtletí ale podle firmy ovlivní i vývozní licence.“
- Finále: „Ve čtvrtém čtvrtletí firma čeká velký objem dodávek, jejich načasování ale částečně závisí na tom, kdy dostane vývozní licence.“

**Perspektiva místo čísla navíc (SpaceX, 468)**
- Moje: „Stát přitom na takový účet dává jednorázově jen 1 000 dolarů. Účtů je už téměř 70 milionů.“
- Finále: „Na jedno dítě tak připadnou akcie zhruba za 255 dolarů, tedy asi čtvrtina oproti 1 000 dolarů, které na účet jednorázově vkládá stát. Od Muska to není žádná závratná štědrost. S majetkem kolem 820 miliard dolarů ho takový dárek vyjde zhruba na 2 % jmění.“

## Historie analýz

| Vydání | Návrhů | Beze změny | Drobné úpravy | Přepsáno | Vyřazeno | Poznámka |
|---|---|---|---|---|---|---|
| 2026-11-20 (#467) | 9 | 1 | 6 | 2 | 0 | První rozbor, zpětně z uloženého přepisu session; archiv jen od 19. 11. |
| 2026-11-27 (#468) | 16 témat | 0 | 6 | 7 | 3 | Skript hlásí 9 „vyřazeno“, ruční kontrola jich našla jen 3 (Černý pátek, Soul, Norse sloučeno do easyJetu); ostatní kolegové jen přejmenovali a přepsali. Dvě makro odstavce psal hlavní ekonom. |

## Jak tento soubor aktualizovat (pondělní analýza)

- Rozbor spusť přes `python3 -I nastroje/newsletter-uceni.py rozbor <datum pátku> <finální text.txt>`. Skript páruje odstavce podle podobnosti těla, takže když kolegové změní opener nebo přestaví odstavec, hlásí „vyřazeno“ i u témat, která ve finále jsou. Vždy to ověř čtením finálního textu.
- Pravidla slučuj, nenarůstej: celkem nejvýš kolem 12 pravidel. Když se pravidlo potvrdí podruhé, zvyš číslo v závorce. Když ho nové vydání vyvrátí (kolegové dělají opak), pravidlo uprav nebo smaž. Pravidlo nezobecňuj z jedné drobnosti, potřebuje jasný vzorec (opakování nebo zřetelný rozdíl).
- Příklady před/po drž na 4–6 nejpoučnějších, starší vyměň za lepší.
- Do tabulky doplň jeden řádek za vydání.
- Nic z tohoto souboru nesmí rozvolnit tvrdá pravidla z `prompts/monitoring-zprav.md` (délka, „podle…“, odkazy, Novinky.cz, Slack kontrola). Když by rozbor naznačoval jejich změnu, napiš to uživateli do odpovědi jako návrh, ne do pravidel.
