# Co jsme se naučili z finálních newsletterů

Tenhle soubor je „paměť stylu“. Monitoring ho čte před psaním odstavců (viz `prompts/monitoring-zprav.md`). Každé pondělí ho aktualizuje pondělní analýza: porovná, co monitoring do karty navrhl (archiv `vystupy/newsletter-uceni/navrhy/`), s tím, co kolegové nakonec odeslali (`vystupy/newsletter-uceni/finalni/`), a zapíše, co se opakuje. Cíl: aby kolegové odstavce museli přepisovat co nejméně.

Pravidla zde **doplňují** pravidla v `prompts/monitoring-zprav.md`, nepřebíjejí je: délka odstavce, žádné „podle…“, odkaz na slovese a čeští zdroje platí vždy.

## Nejdůležitější poučení (shrnutí po #469)

Autor po #469: „Opět jsme hodně předělávali, aby byl newsletter záživnější, poutavější, údernější a aby tam byla nějaká emoce. Byl jsi až moc suchý a korektní.“ Na textu to znamená:

- **Zpráva týdne nesmí chybět.** Smrt Warrena Buffetta (úterý 1. 12.) jsem tři dny nezachytil a odstavec vznikl až na pokyn uživatele. Kolegové z ní udělali nadpis vydání, první větu úvodu i první odstavec.
- **Emoce a nadsázka místo korektního popisu.** Opener je obraz nebo narážka („Huang na grilu“, „Buffettův poslední tanec“), ne popis děje („Huang se hájí před Senátem“, „Zemřel Věštec z Omahy“). Zhruba každý třetí odstavec končí krátkou glosou.
- **Jedno „proč je to zajímavé“ místo výčtu čísel.** Paradox, kontrast s konkurentem, lidský rozměr. Drobné tržní pohyby se škrtají.
- **Poznámky a odkazy kolegů v kartě jsou zadání.** Ke všem pěti (OECD, Euronews ×2, UBS miliardáři, Anthropic v Nasdaq-100) napsali odstavce sami, protože já jsem je ignoroval.
- **Navrhni i úvodní odstavec a nadpis vydání.** Úvod jsem nenavrhl vůbec (viz sekce níže).

## Pravidla naučená z úprav kolegů

(Číslo v závorce = kolik vydání to potvrdilo. Pravidlo se přidá z jednoho rozboru, ale když ho další vydání vyvrátí, zruší se.)

1. **Spisovněji, přesněji a číslicemi (3×).** Kolegové mění hovorové „víc“ na „více“ (7× v #467, Colt CZ v #468, „Rafinerie zaplatí víc“ → „více“ v #469), „kterékoli“ na „kterékoliv“, „Pár z nich“ na „Několik z nich“, „obligací“ na „dluhopisů“, „drží kolem“ na „zůstává kolem“, „podepsat ho prezident“ na „získat prezidentský podpis“, „protože“ občas na „jelikož“ (když je ve větě „protože“ dvakrát blízko sebe). Počty číslicí („v 10 z 12 bodů“, „0,25 procentního bodu“). Zkratky bez vysvětlení škrtají. V obecném textu „AI“ místo „umělé inteligence“ je v pořádku (Bitcoin #469). Pozor: spisovnost platí pro tělo textu, v openeru a pointě je hovorovost žádoucí (pravidlo 4 a 5).
2. **Přesná zaokrouhlení (1×).** „přes 10 %“ → „zhruba 10 %“, „skoro čtvrtinu“ → „více než čtvrtinu“, „skoro 40 %“ → „přes 40 %“. Slovo „přes“ nebo „skoro“ používej jen tehdy, když je to doslova pravda, jinak „zhruba“, „téměř“, „více než“.
3. **Čísla platná v den odeslání, bez dnů v týdnu (3×).** V #467 zlato 3 800 → 3 550, bitcoin 64 → 61 tisíc. V #468 škrtnutý sled denních kurzů, zůstala trvalá kotva („od říjnového maxima ztrácí 38 %“). V #469 bitcoin 52 900 → „až k 51 000“ a týden −12 → −14 %, Brent 92 → 91, Alphabet za týden +6 → +3,9 %. Pryč šly i dny („ve čtvrtek propadla“, „v úterý zemřel“, „v pondělí nejrychleji rostoucím titulem“). Piš jedno číslo, které za týden stále platí (od maxima, týdenní pohyb, „až k“), den v týdnu jen tehdy, když je podstatou zprávy, a v pátek do 11:30 přepočítej týdenní změny.
4. **Opener: obraz, narážka nebo hříčka, 2–3 slova (3×).** #469 jasně: „Huang se hájí před Senátem“ → „**Huang na grilu**“, „Zemřel Věštec z Omahy“ → „**Buffettův poslední tanec**“ (narážka na seriál The Last Dance o Michaelu Jordanovi), „CSG vypadává z indexu“ → „**CSG vystřelila z indexu**“ (hříčka z oboru firmy: zbrojovka „vystřelila“), „Bitcoin padá o desetinu“ → „**Bitcoin padá.**“ (kratší, číslo patří do textu), „Musk nakopl Google“ → „Musk nakopl Alphabet“ (název firmy, ne produktu). Openery kolegů: „Svět odolal šoku“ (OECD), „AI dává i bere“ (přísloví), „Německé Star Wars“ (popkultura), „Třítisícový klub“ (číslo jako klub). Recept, z čeho opener stavět: (a) popkultura, film, seriál, píseň, (b) přísloví nebo ustálené rčení s obměnou, (c) hříčka z oboru nebo jména firmy (zbrojovka vystřelila, ticker ANT → mravenec), (d) hovorový obraz (gril, nakopl, přepočítala se), (e) číslo jako klub, rekord, hranice. Podmínka z #467/#468 dál platí: obraz musí být hned srozumitelný a shrnout odstavec. Neurčité metafory („Hlídač spolkne hlídače“) se přepisují. Prostý opener nech jen u suchých makrodat, tam prošly beze změny („Inflace v eurozóně polevuje“, „Dolar sílí, sazby porostou“).
5. **Pointa, emoce a ironie (3×).** #469: Buffett „**Prostě mecenáš až za hrob.** Přitom jedno z jeho nejslavnějších pravidel znělo: nikdy neprodělat peníze.“; Huang místo „Akcie Nvidie ve čtvrtek ztratily 0,8 %“ → „**Tohle grilování mělo šťávu.**“ (návrat k openeru); Francie + „**Oh là là!**“; Rafinerie „Dopadne prakticky na dvě rafinerie“ → „**A to i přesto, že** daň dopadne prakticky jen na dvě rafinerie“ (ironie v těle). Dřív: „Prostě akciová loupež za bílého dne“ (GTA), „Tomu říkáme exit jak Brno“. Pointa je krátká (2–6 slov), hovorová, klidně citoslovce nebo cizí výraz, nejlépe se vrací k obrazu z openeru. Nikdy to není fakt navíc ani věcný závěr. Píše se zhruba v každém třetím odstavci. Laskavý vtip o odkazu zesnulého je v pořádku („mecenáš až za hrob“), výsměch obětem ne.
6. **Plné věty, krátká souvětí (3×).** „Anthropic prodal akcie za 83 dolarů, nad plánovaným rozpětím…“ → „stanovil cenu jedné akcie na 83 dolarů, což bylo nad…“ (#467); nejasná věta u Colt CZ (#468). #469: dlouhé souvětí u bitcoinu rozdělili („…kvantovým počítačům, a podpořily je Amazon…“ → „…kvantovým počítačům. K výzvě se přidali i Amazon…“), dvojtečku u CSG nahradili tečkou, u Alphabetu navázali podmětem („Musk nakopl Alphabet. Ten si má od SpaceX začít pronajímat…“). Jedna myšlenka = jedna věta, bez dvojteček a vložených výčtů.
7. **Proč je to zajímavé místo výčtu čísel (3×).** Škrtá se: ticker, výčty zemí, předobchodní pohyby (#467/#468); v #469 reakce trhu u OpenAI (futures −2,6 %, CoreWeave, Nvidia, STOXX 600), „Akcie Nvidie ztratily 0,8 %“, „nejrychleji rostoucím titulem Dow Jones“, Morgan Stanley u Alphabetu, „s ročními 10 %“ a předání vedení Abelovi u Buffetta, NSA u bitcoinu. Přidává se: **paradox** („Výprodej u bitcoinu je paradoxní, protože se ho oznámení přímo netýká… Bitcoin ale používá jiné šifrování“), **kontrast s konkurentem** („Zatímco OpenAI se trápí, Anthropic dosahuje na burze nových maxim a už 21. prosince se stane součástí indexu Nasdaq-100“), **velikost a známé značky** (Buffett: „61 let vedl“, „obří akciové portfolio v hodnotě přibližně 300 miliard dolarů“, Apple místo American Expressu), **příčina a protistrana** (#468: „CrowdStrike odepsal 9 %, protože cenovka se zdá trhům vysoká“). Ke každému odstavci si polož otázku „proč by to čtenáře mělo zajímat?“ a odpověď napiš místo posledního čísla.
8. **Délka (3×).** Platí pravidlo autora 80/20: cca 80 % odstavců nejvýše 5,5 řádku (zhruba 550 znaků), čím kratší, tím lépe; cca 20 % do 6,5 řádku (zhruba 650 znaků). Finále #469: 14 zpráv má 348–649 znaků, průměr zhruba 475. Nad 600 jsou jen dvě: příběh týdne (Buffett 649) a odstavec s vysvětlením paradoxu (Bitcoin 620). #467/#468: finální odstavce 370–575, Huang 651.
9. **Témata, která jsem minul (3×), a poznámky kolegů jako zadání.** #467: inflace v EU, exportní licence na čipy, UniCredit–Commerzbank, výsledky Nvidie. #469: **smrt Warrena Buffetta** (zpráva týdne, minul jsem ji 3 dny), výhled OECD (růst světa 2,9 → 3,2 %), zpráva WEF o pracovních místech (89 milionů do 2032), německá vesmírná obrana (6,7 mld. eur), UBS: 3 302 dolarových miliardářů, Anthropic v Nasdaq-100. Pět z šesti posledních bylo v kartě jako poznámka nebo odkaz od kolegů (slovenské jednořádkové poznámky, odkazy na Euronews), a já k nim odstavec nenapsal. Pravidlo: (a) každá poznámka nebo odkaz kolegy v kartě je zadání, napiš k němu odstavec, (b) v každém běhu si polož otázku „o čem tento týden mluví každý investor?“ a hlídej úmrtí a odchody legend (investoři, šéfové velkých firem, centrální bankéři), (c) velké výhledy institucí (OECD, MMF, WEF, Světová banka) a statistiky bohatství (UBS, Forbes) vždy projdou.
10. **Související příběhy slučuj (2×).** #468: palivo a aerolinky v jednom odstavci. #469: poznámka kolegů o Anthropicu v Nasdaq-100 skončila jako kontrastní věta v odstavci o OpenAI. Tržní recap minulého týdne nepiš, ten je v úvodu.
11. **Makro: stejný styl jako zbytek (2×).** #468: krátký název a důsledek pro sazby. #469: moje krátké openery makra prošly beze změny („Inflace v eurozóně polevuje“, „Dolar sílí, sazby porostou“, „Francie dostala varování“ + pointa „Oh là là!“). Pozor na pořadí: kolegové makro **nedali do prvních 5 odstavců**. Pořadí bylo úvod → Buffett → Huang → OECD → WEF → inflace v eurozóně (6.) → bitcoin → Fed (8.). Přednost má příběh týdne a velké globální výhledy (viz návrh pro uživatele v historii).
12. **Jména, časy, zdroje, konzistence (1×).** **Zesnulá osoba: minulý čas.** „Jedno z jeho nejslavnějších pravidel **zní**“ → „**znělo**“; „vedl“, „rozdal“, ne „vede“. Neuváděj dny v týdnu („V úterý ve věku 96 let“ → „Ve věku 96 let“) ani zdroj oznámení („oznámila jeho firma“) a nástupce („Vedení předal Abelovi“) škrtají: u úmrtí je to vedlejší. Svůj text ověřuj proti realitě: slovo „založil“ u Berkshire Hathaway bylo chybné (Buffett firmu, původně textilku, od roku 1965 vedl a vybudoval), kolegové ho opravili na „**61 let vedl**“. Jmenné reference: u Buffetta „Buffett“ ve druhé větě znovu jako podmět („Za života Buffett rozdal“) a „ty zbylé“ místo „zbylé“. Gramatika: „akcie se zhodnocovaly přibližně **o** 20 % ročně“ (mně chybělo „o“). Číslo, které jsem uživateli ve chatu dodal jako ověřené (portfolio zhruba 300 miliard dolarů, z výkazu 13F), převzali do textu doslova, takže ověřené číslo s přívlastkem „obří“ funguje. Při dodávání čísel do odstavce vždy napiš, co číslo měří (13F = jen americké akcie ke konci září). **Grafy v kartě:** u tří grafů (Berkshire, OECD, inflace) kolegové v komentářích žádají v podnadpisech „v procentech“ slovy místo „v %“ a bez čárky před jednotkou („od konce roku 1964 v procentech“), a ověření, zda je za čárkou mezera. Platí pro `portu-grafy`. Pozor také na rok začátku grafu: obrázek Berkshire měl v podnadpisu 1984, komentář mluví o 1964, před použitím roku ověřit v datech. Známé osobnosti po prvním zmínění bez křestních jmen a bez funkcí: „Senátorka Elizabeth Warrenová“ → „Senátorka Warrenová“, „republikán John Kennedy“ → „republikán Kennedy“, „Donald Trump“ → „Trump“. Firma v openeru i textu stejně (Alphabet), produkt jménem produktu (Google, vyhledávání). Žádné „napsal Wall Street Journal“: tuto větu o zdroji (moje porušení tvrdého pravidla) kolegové škrtli.

## Nadpis vydání a úvodní odstavec

**Nadpis (#469).** Finále: „**Buffettův poslední tanec**“ (navrhl uživatel, schválili Raška i Pokorný). Mé návrhy začínaly „Zemřel Věštec z Omahy / Týden bez Buffetta“. Pravidla:
- První návrh v řádku je ten nejsilnější: zpráva týdne + emoce + narážka (popkultura, sport, film). Další návrhy pokrývají jiná témata.
- Ideálně 2–4 slova, obraz místo popisu („Huang na grilu“ místo „Huangova grilovačka v Senátu“).
- Funguje i popkultura u věcných témat („Německé Star Wars“, „Paříž, máme problém“).

**Úvodní odstavec (#469, napsali kolegové, já ho nenavrhl).** Finále (394 znaků):
> „Tento týden poznamenal odchod legendy. Zemřel Warren Buffett, investor, podle kterého se řídily celé generace. Trhy mezitím řešily hlavně silný dolar a rostoucí výnosy dluhopisů, protože americká ekonomika je stále natolik silná, že Fed nejspíš znovu zvedne sazby. Bitcoin se naopak propadl na nejnižší úroveň za více než dva roky. A tentokrát ho srazila zpráva, která se ho vlastně ani netýká.“

Stavba: (1) jedna krátká věta s emocí a náladou týdne, (2) příběh týdne s lidským rozměrem, (3) hlavní tržní téma s příčinou (jedno souvětí), (4) druhé téma, (5) **lákavá poslední věta**, která naťukne zajímavost z některého odstavce a nevysvětlí ji. Bez openeru, bez odkazů a skoro bez čísel. 350–450 znaků. Úvod se týká celého týdne, ne jen pátku.

**Co nového v Portu (#469).** Kolegové napsali sami z podkladu v Slacku (Július Bartók: KUBO knihy, „textaci nechám na vás“) a doplnili nová ETF. Úpravy podkladu: „Investoři“ → „**Investující**“ (genderově neutrálně), „naleznete“ → „najdete“, „nově naleznete KUBO knihy“ → „nově přibyly KUBO knihy“. Když v Slacku nebo v kartě takový podklad je, připrav i tento odstavec (viz `monitoring-zprav.md`).

## Typy zpráv, které se do vydání dostávají (hledej podobné)

Podle #467–#469 (doplňuje se každé pondělí, viz rozbor). Vybírej zprávy těchto typů, v tomto pořadí důležitosti:

1. **Zpráva a příběh týdne s lidským rozměrem** (smrt Buffetta, Huang před Senátem, návrat Huanga, Anthropic po IPO): jde na začátek, kolegové ho dolaďují a dávají mu nejvíc emocí.
2. **Velké výhledy a žebříčky institucí** (OECD: růst světa 3,2 %, WEF: 89 milionů pracovních míst a AI, UBS: 3 302 miliardářů): vždy projdou, s pointou nebo obrazem v openeru.
3. **Obchody a převzetí velkých firem a IPO** (CrowdStrike–Zscaler, Expedia–Kiwi.com, UniCredit–Commerzbank).
4. **Makro a centrální banky** (Fed a dolar, inflace v eurozóně, rating Francie, ECB, ČNB): krátký opener, důsledek pro sazby.
5. **Regulace, geopolitika a obrana s dopadem na firmy** (cla, exportní licence na čipy, německá vesmírná obrana 6,7 mld. eur, volby ve Španělsku, mimořádná daň rafinerií).
6. **AI byznys a jeho rivalita** (OpenAI pod cílem vs. Anthropic na maximech, Alphabet a SpaceX, kvantové šifrování a bitcoin): s vysvětlením, proč je to paradox nebo zlom.
7. **České tituly a čeští podnikatelé** (CSG, Colt CZ, Kiwi.com, Orlen Unipetrol).
8. **Rekordy a popkultura s číslem** (GTA, Muskovy dárky dětem, „Třítisícový klub“): krátké, lehké, s pointou.

Vypadávají: souhrny pádů a růstů trhu z minulého týdne, regionální burzy bez příběhu, druhý odstavec k tématu, které už v kartě je, a vedlejší tržní reakce (futures, jednotlivé akcie „před otevřením“).

## Příklady před/po (nejpoučnější úpravy)

**Opener a pointa (Huang, #469)**
- Moje: „Huang se hájí před Senátem. … republikán John Kennedy se ptal, zda má věřit jeho naivitě kvůli poměru s Alicí Huangovou. Donald Trump chce přísné vyšetřování… Akcie Nvidie ve čtvrtek ztratily 0,8 %.“
- Finále: „Huang na grilu. … republikán Kennedy se ptal, zda má věřit, že byl v poměru s Alicí Huangovou opravdu tak naivní. Trump chce přísné vyšetřování… Tohle grilování mělo šťávu.“

**Paradox místo dovětku (Bitcoin, #469)**
- Moje: „Bitcoin padá o desetinu. … se ve čtvrtek propadla k 52 900 dolarům… Úřady reagují na oznámení Anthropicu… NSA ale dodala, že pokrok nepředstavuje bezprostřední hrozbu.“
- Finále: „Bitcoin padá. … se propadla až k 51 000 dolarů… Výprodej u bitcoinu je paradoxní, protože se ho oznámení přímo netýká. Objev může zasáhnout nový typ šifrování, které má teprve chránit před kvantovými počítači, Bitcoin ale používá jiné.“

**Velikost, emoce a glosa (Buffett, #469)** (moje věta „Z textilky vybudoval koncern s tržní hodnotou 1,2 bilionu dolarů, jehož portfolio sahá od pojišťoven a železnic po Coca-Colu…“ prošla beze změny, kolegové jen doplnili „obří“, hodnotu portfolia a Apple)
- Moje (po pokynu uživatele): „Zemřel Věštec z Omahy. V úterý ve věku 96 let zemřel… který založil společnost Berkshire Hathaway. Z textilky vybudoval koncern s tržní hodnotou 1,2 bilionu dolarů, jehož portfolio sahá od pojišťoven a železnic po Coca-Colu a American Express. … s ročními 10 %. … Jedno z jeho nejslavnějších pravidel zní: nikdy neprodělat peníze.“
- Finále: „Buffettův poslední tanec. Ve věku 96 let zemřel… který 61 let vedl společnost Berkshire Hathaway. … jehož obří akciové portfolio v hodnotě přibližně 300 miliard dolarů sahá od pojišťoven a železnic po Coca-Colu a Apple. … Prostě mecenáš až za hrob. Přitom jedno z jeho nejslavnějších pravidel znělo: nikdy neprodělat peníze.“

**Kontrast místo reakce trhu (OpenAI, #469)**
- Moje: „…pod interním cílem na čtvrté čtvrtletí, napsal Wall Street Journal. … Futures na Nasdaq před otevřením trhu klesaly o 2,6 %, akcie CoreWeavu o 7,5 % a Nvidie o 4 %. Evropský index STOXX 600 po šesti dnech růstu klesl.“
- Finále: „…pod interním cílem na čtvrté čtvrtletí. … Zatímco OpenAI se trápí, Anthropic dosahuje na burze nových maxim a už 21. prosince se stane součástí indexu Nasdaq-100.“

**Struktura věty (Anthropic IPO, #467)**
- Moje: „Anthropic prodal akcie za 83 dolarů, nad plánovaným rozpětím 70–78 dolarů, a získal přes 81 miliard dolarů.“
- Finále: „Anthropic při svém vstupu na burzu stanovil cenu jedné akcie na 83 dolarů, což bylo nad očekávaným rozmezím 70–78 dolarů. Získal tak přes 81 miliard dolarů…“

**Perspektiva místo čísla navíc (SpaceX, #468)**
- Moje: „Stát přitom na takový účet dává jednorázově jen 1 000 dolarů. Účtů je už téměř 70 milionů.“
- Finále: „Na jedno dítě tak připadnou akcie zhruba za 255 dolarů… Od Muska to není žádná závratná štědrost. S majetkem kolem 820 miliard dolarů ho takový dárek vyjde zhruba na 2 % jmění.“

## Historie analýz

| Vydání | Návrhů | Beze změny | Drobné úpravy | Přepsáno | Vyřazeno | Poznámka |
|---|---|---|---|---|---|---|
| 2026-11-20 (#467) | 9 | 1 | 6 | 2 | 0 | První rozbor, zpětně z uloženého přepisu session; archiv jen od 19. 11. |
| 2026-11-27 (#468) | 16 témat | 0 | 6 | 7 | 3 | Skript hlásí 9 „vyřazeno“, ruční kontrola jich našla jen 3 (Černý pátek, Soul, Norse sloučeno do easyJetu); ostatní kolegové jen přejmenovali a přepsali. Dvě makro odstavce psal hlavní ekonom. |
| 2026-12-04 (#469) | 13 témat | 3 (Fed, eurozóna, Španělsko) | 4 (Francie, ropa, CSG, rafinerie) | 6 (Buffett, Huang, bitcoin, Alphabet, OpenAI, + nadpis) | 0 | Rozbor dělán v pátek hned po odeslání, na pokyn uživatele; páteční ranní stav porovnán ručně. Skript hlásí „vyřazeno“ u Huanga a rafinerií jen kvůli novému openeru. Kolegové dopsali úvod, 4 odstavce (OECD, WEF, německá vesmírná obrana, miliardáři UBS), větu o Anthropicu a Co nového v Portu. Buffett vznikl až na pokyn uživatele. Návrh pro uživatele: pravidlo „makro mezi prvních 5 odstavců“ v `monitoring-zprav.md` kolegové nedodrželi (Fed 8., eurozóna 6.). |

## Jak tento soubor aktualizovat (pondělní analýza)

- Rozbor spusť přes `python3 -I nastroje/newsletter-uceni.py rozbor <datum pátku> <finální text.txt>`. Skript páruje odstavce podle podobnosti těla, takže když kolegové změní opener nebo přestaví odstavec, hlásí „vyřazeno“ i u témat, která ve finále jsou. Vždy to ověř čtením finálního textu.
- Když už je vydání v tabulce (rozbor proběhl dřív, např. v pátek na pokyn uživatele), v pondělí jen zkontroluj, jestli se finální text v kartě mezitím nezměnil, a případné rozdíly doplň.
- Pravidla slučuj, nenarůstej: celkem nejvýš kolem 12 pravidel. Když se pravidlo potvrdí podruhé, zvyš číslo v závorce. Když ho nové vydání vyvrátí (kolegové dělají opak), pravidlo uprav nebo smaž. Pravidlo nezobecňuj z jedné drobnosti, potřebuje jasný vzorec (opakování nebo zřetelný rozdíl).
- Příklady před/po drž na 4–6 nejpoučnějších, starší vyměň za lepší.
- Do tabulky doplň jeden řádek za vydání.
- Nic z tohoto souboru nesmí rozvolnit tvrdá pravidla z `prompts/monitoring-zprav.md` (délka, „podle…“, odkazy, Novinky.cz, Slack kontrola). Když by rozbor naznačoval jejich změnu, napiš to uživateli do odpovědi jako návrh, ne do pravidel.
