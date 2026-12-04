# Prompt – článek pro Portu Magazín, typ 2: nová nabídka

Druhý typ článku pro Portu Magazín. Použij ho, když článek oznamuje **novinku v nabídce Portu**: nový instrument (akcie, ETF), sadu nových instrumentů, nový tematický balíček (modelové portfolio) v Portfoliu podle vás, případně novou funkci produktu.

Pro běžné články o trzích, firmách a ekonomice (typ 1) platí `prompts/clanky-portu.md`. Z něj tento prompt přebírá **roli (ROLE A KONTEXT), rešerši (KROK 1), stylistická pravidla (KROK 3) a compliance (KROK 5)**. Liší se struktura, práce s produktem, povinné tabulky a výstup.

**Vzor pro nový tematický balíček nebo investiční strategii v Portfoliu podle vás:** `examples/clanky/2026-11-ceske-dividendy-finalni-verze.md` – finální, redakcí schválená verze článku o balíčku České dividendy a seznam toho, co redakce změnila oproti návrhu agenta. Než začneš psát, přečti si ho celý. Článek o dalším balíčku nebo strategii má vypadat podobně (stavba níže v kapitole VZOR).

**Vzor pro sadu nových instrumentů (ETF a akcie přidané do nabídky):** `examples/clanky/2026-12-nove-instrumenty-finalni-verze.md` – finální verze článku z prosince 2026 a seznam změn, které autor oproti návrhům agenta udělal. Přečti si ho celý, stavba je níže v kapitole VZOR: ČLÁNEK O SADĚ NOVÝCH INSTRUMENTŮ.

## VSTUPNÍ PROMĚNNÉ (vyplň před spuštěním)

- **NOVINKA:** [co přibylo – název instrumentu, tematického balíčku nebo funkce]
- **DRUH:** [nový instrument / sada instrumentů / nový tematický balíček / nová funkce]
- **STAV:** [schváleno ke spuštění k datu X / interní návrh]. Dokud není schváleno, článek nepíše „nově najdete“ ani „spouštíme“ a celý výstup je označený jako návrh ke schválení.
- **DATUM SPUŠTĚNÍ:** [datum]
- **KDE V APLIKACI:** [produkt a postup – Portfolio podle vás, Brokerage režim, DIP…]
- **MINIMÁLNÍ INVESTICE A POPLATKY:** [částka, poplatek produktu, TER instrumentu, akce s datem konce]
- **SROVNÁVACÍ NABÍDKA:** [co podobného už Portu nabízí a s čím čtenář novinku srovná – např. WOOD PX ETF, Portfolio od Portu, jiný tematický balíček]
- **PODKLADY:** [metodika, interní tabulka, tisková zpráva, Q&A]
- **CO NEPSAT:** [interní informace z podkladů, které do článku nepatří]
- **DEADLINE DAT:** [datum, ke kterému platí všechna čísla]

## JAK PORTU MAGAZÍN O NOVINKÁCH PSAL (rozbor 2019–2026)

Rozbor 12 článků: spuštění strategií (2019), Světová špička a Odpovědná budoucnost (2019), 8 nových ETF (2020), Akcie rozvojových zemí (2021), Nově na Portu: české akcie a Pražská špička (2022), VWCE (2023), Nové příležitosti na Portu (2025), Nové názvy produktů (2025), 6 nových ETF (březen 2026), CSG a modelové portfolio Bezpečnost a obrana (únor 2026), 187 nových ETF a akcií (červen 2026), WOOD PX ETF (září 2026).

**Co se opakuje a zachováváme:**

- **Titulek s rámcem novinky:** „Nově na Portu: …“, „Rozšiřujeme nabídku …: …“, „Představení strategie: …“, „X nových ETF na Portu: …“. Za dvojtečkou konkrétně, co přibylo.
- **Perex jednou až dvěma větami** říká, co přibylo a kde to čtenář najde. Konkrétní číslo (počet instrumentů, minimální částka, nákladovost) je výhoda.
- **Hlas:** „my“ za Portu („přidali jsme“, „rozšiřujeme“), vykání čtenáři. Starší články psaly o Portu ve třetí osobě, novější ne.
- **Kostra:** co přibylo → proč a pro koho → co v tom je (složení, parametry) → kde to najdete a za kolik. Článek končí posledním obsahovým odstavcem, žádný blok upozornění za ním nepiš.
- **Blok „Na co si dát po přečtení tohoto článku pozor?“ na konec nikdy nepiš.** Přidává ho automaticky WordPress. Stejně tak nepiš tlačítko „Prozkoumat nabídku“ s výzvou „Investujte podle svých představ“, pokud o něj autor nepožádá.
- **Citace vedení** jen u novinek s externím partnerem (WOOD & Company, burza). U běžného rozšíření nabídky ne.

**Co dřív chybělo a teď to chceme:**

- **Tabulky.** Žádný z článků neměl tabulku: složení strategií bylo v textu nebo na obrázku, TER a tickery chyběly. U tematického balíčku je tabulka složení povinná (viz KROK 3).
- **Srovnání s existující nabídkou.** Čtenář se ptá „čím je to jiné než to, co už máte?“. Starší články to řešily jednou větou nebo vůbec.
- **Rizika v textu, ne jen v patičce.** Většina článků spoléhala na standardní blok. Dobrým vzorem je článek o CSG (únor 2026): konkrétní riziko a věta, že sektorová sázka má být jen doplňkem širšího portfolia.
- **Kde a za kolik.** Minimální investice a poplatky byly zmíněné jen v části článků. Patří do každého.
- **Kontrola čísel.** Ve starších článcích nesedí součty vah (98 %), počty („187 nových“ v titulku, „téměř 200“ v textu) a jsou tam překlepy v názvech firem. Součty a názvy vždy přepočítej a zkontroluj.

**Čemu se vyhnout:** marketingovým superlativům ze starších textů („revoluční“, „ideální řešení“), výzvám s vykřičníkem („Vyzkoušejte … ještě dnes!“) a obecným frázím („může oslovit investory“, „zajímavý doplněk“) bez konkrétního důvodu.

## TERMINOLOGIE PORTU

- Modelová portfolia v Portfoliu podle vás se na webu i v aplikaci jmenují **tematické balíčky** („Nechte se inspirovat tematickým investováním … S tematickými balíčky nemusíte trávit hodiny analyzováním jednotlivých akcií“). V článku piš „tematický balíček“ nebo krátce „balíček“, **nikdy „strategie“**. „Strategie“ je starý název produktu (do roku 2025).
- Produkty: Portfolio podle vás (dřív Strategie a Portu Crypto), Portfolio od Portu (dřív portfolia na míru).

## VZOR: ČLÁNEK O NOVÉM TEMATICKÉM BALÍČKU NEBO STRATEGII

Podle finální verze článku o balíčku České dividendy (listopad 2026). Platí pro každý nový tematický balíček nebo investiční strategii v Portfoliu podle vás.

**Stavba (zhruba 800–1 000 slov včetně tabulek):**

1. **Titulek:** „Název balíčku: nový tematický balíček + čím je zajímavý“ (vzor: „České dividendy: nový tematický balíček českých firem se spolehlivou dividendou“). Autorovi nabídni i 5 atraktivnějších variant (viz KROK 2).
2. **Tučný perex, tři věty, bez samostatného úvodu:** co přibylo a kde („V Portfoliích podle vás přibyla novinka: …“), co v tom čtenář dostane (počet firem nebo instrumentů a 3–4 známá jména), pro koho to je.
3. **Sekce 1 – složení** (nadpis typu „Devět známých firem v jedné investici“): věta „Portfolio tvoří X firem a Y % hotovosti:“, tabulka **Firma | Váha** včetně řádku Hotovost (součet 100 %, bez vah srovnávacího produktu). Pod ní krátce: jaké typy firem v balíčku jsou (např. vysoká dividenda dnes vs. dividenda, která roste), k čemu je hotovost (vklady, výběry, automatická rebalance, připisování dividend) a v jaké měně se nakupuje (např. vše v korunách na pražské burze, výjimka rakouských firem s podílem v % a vazbou na euro).
4. **Sekce 2 – jak jsme vybírali a vážili** (nadpis popisuje princip vah, např. „Zastoupení společností odpovídající dividendovému potenciálu a spolehlivosti výplaty“): jedna věta, z čeho jsme vybírali; podmínky jako číslovaný seznam s tučnou oznamovací větou („Vyplácejí dividendu pravidelně, …“), ne otázky; výjimky dvěma větami (proč tam firma je a proč má menší váhu); jeden odstavec o vahách (podle čeho, strop na firmu, strop na sektor, příklad firmy, kterou strop drží); že složení pravidelně kontrolujeme a při velké změně upravíme, **a že taková změna se týká jen nově založených portfolií**.
5. **Sekce 3 – co balíček přináší, s číslem v nadpisu** (např. „Více než 4 % na dividendách“): hlavní číslo tučně, příklad na 100 000 Kč tučně, z čeho a k jakému datu je číslo spočítané, jedna až dvě věty o riziku (dividendy se mohou snížit, cena akcií jde nahoru i dolů).
6. **Sekce 4 – připravovaná funkce, pokud je** (např. „Brzy: dividendy rovnou na vaši peněženku“): kdy přijde, co umožní, praktický přehled (kalendář výplat po měsících v odrážkách s tučným měsícem), jak to funguje do té doby, že dáme vědět. Jen pokud termín potvrdil Portu.
7. **Sekce 5 – srovnání se stávající nabídkou** (nadpis jako otázka, např. „Vyplácet, nebo reinvestovat? České dividendy vs. WOOD PX ETF“): jedna věta, co je srovnávací produkt, jeden odstavec o překryvu a hlavním rozdílu (kolik % portfolia je rozloženo jinak, kam jde víc a kam méně peněz), tabulka (viz KROK 3) včetně řádku **Míra kontroly** (balíček: váhy si můžete upravit a doplnit; fond: investuje podle své metodiky).
8. **Sekce 6 – výzva a upozornění** (nadpis typu „Založte si České dividendy během chvilky“): postup v aplikaci krok za krokem (přihlášení, nabídka investic, výběr balíčku, úprava vah, první vklad nebo trvalý příkaz), pak odstavec o rizicích (malý a koncentrovaný trh, málo firem, převaha jednoho sektoru) a že balíček je spíš doplněk dobře diverzifikovaného portfolia.

**Co ve finální verzi není a nepiš to:** detailní kritéria spolehlivosti (počet let, výplatní poměr), limity podle objemu obchodů, odhady dividend na další roky a pokrytí analytiky, historické epizody (rok 2020), konkrétní částky dividend na akcii, odstavec „Proč se váhy liší“, zvažované varianty, interní podmínky návrhu, poznámky pro autora v textu, standardní blok upozornění. Pokud je máš z podkladů, dej je do poznámek pro autora v odpovědi.

**Mezititulky** jsou krátké a říkají čtenáři, co z toho má: počet a výhoda („Devět známých firem v jedné investici“), číslo („Více než 4 % na dividendách“), novinka („Brzy: …“), otázka ke srovnání („Vyplácet, nebo reinvestovat?“), výzva („Založte si … během chvilky“).

## VZOR: ČLÁNEK O SADĚ NOVÝCH INSTRUMENTŮ (ETF A AKCIE)

Podle finální verze článku z prosince 2026 (16 nových instrumentů v Portfoliích podle vás, z toho detailněji 2 ETF a 2 akcie, plus akcie jen v režimu Brokerage). Platí pro každý další článek, který oznamuje větší počet nových ETF a akcií. Kostra odpovídá článku „Rozšiřujeme nabídku Portfolií podle vás: vyberte si ze 187 nových ETF a akcií“ (25. 6. 2026), vzor vzhledu i tučného písma je ten.

**Co od autora potřebuješ (zeptej se, pokud chybí):**
- Seznam nových instrumentů (obvykle Excel z CRM: název, ticker, ISIN, TER, popis v češtině, jestli je ETF nebo akcie, jestli je jen v Brokerage). Z Excelu čti sloupce Name, Short Name, Ticker, TER, Description a příznak, kde je instrument dostupný.
- **Které instrumenty popsat podrobněji** (obvykle 2–4, nejdelší sekce je „hlavní“ novinka). Ostatní jsou jen v přehledu.
- U ETF, které se překrývá se stávajícím (jako VGLA × VWCE), podklad od produktového týmu (tabulka rozdílů, často printscreen z Notionu). Do článku patří stejná tabulka i závěr, komu který instrument dává smysl. Čísla z tabulky ověř (TER, pokrytí, počet firem, datum spuštění).
- Odkaz na odpověď, kde se píše o minimální investici (500 Kč) a odkaz na seznam instrumentů. Minimum ověř, vzor ho přebíral z článku z června 2026.

**Stavba (zhruba 1 500–2 000 slov včetně tabulky):**

1. **Titulek bez počtu, vyjmenuje nejlákavější novinky:** „Nově v nabídce: X, Y, Z i W“ (vzor: „Nově v nabídce: globální ETF od Vanguardu, jaderná energetika, akcie z éry AI i český Footshop“). Patří do něj i zajímavá akcie z Brokerage, nepatří do něj dluhopisy ani varianty existujících ETF. Ne „Rozšiřujeme nabídku …: N nových ETF a akcií“ a ne „levnější“. Autorovi nabídni 5 variant ve stejném duchu.
2. **Perex (ve finální verzi tučně), čtyři věty, začíná tématy, ne čísly:** (1) výčet hlavních témat novinek bez slovesa („Celý světový trh v jednom ETF, jaderná energetika, umělá inteligence i kvantové počítače.“) → (2) kde je najdete („To jsou hlavní témata novinek, které od teď najdete v Portfoliích podle vás i v Brokerage.“) → (3) co tím čtenář může udělat, slovesy („Nově můžete jednou investicí koupit skoro celý světový akciový trh, vsadit na firmy z jaderného odvětví nebo investovat do společností, které těží z rozvoje AI a kvantových technologií.“) → (4) akcie jen v Brokerage („V režimu Brokerage navíc přibyla česká akcie X.“). Do perexu nepatří počet instrumentů, „sledujeme vaše tipy“, dluhopisy ani poplatky.
3. **H2 „Do čeho můžete nově investovat?“** – souvislý text bez odrážek, bez obecné úvodní věty, v tomto pořadí: (a) hlavní novinka jako „Dlouho očekávanou novinkou v nabídce je …“ s celým názvem fondu tučně, druhé zajímavé ETF s celým názvem tučně a jednou větou případná nová varianta už nabízeného ETF („Nabídku jsme doplnili také o akumulační verzi ETF na …, která dividendy automaticky znovu investuje.“); (b) jednotlivé akcie s tučnými názvy; (c) akcie jen v Brokerage; (d) **poslední odstavec přehledu jsou dluhopisy**, krátce a bez tučného písma: kolik jich je, že jsou vnitřně měnově zajištěná do eur a hodí se hlavně pro ty, kdo investují v eurech, a výčet typů jednou větou (státní a firemní s různou splatností, inflační, high yield, rozvíjející se země, některé ESG). Konkrétní splatnosti a vysvětlení měnového zajištění tu nejsou potřeba. U „všechna jsou zajištěná“ zkontroluj v Excelu, jestli to platí pro všechna (eurové dluhopisy zajištění nepotřebují).
4. **H2 „N novinek, které stojí za pozornost“** a pod ní jedna věta („Z nových instrumentů jsme vybrali …“). N je počet popsaných sekcí včetně případné akcie jen v Brokerage. Pak H3 pro každý popsaný instrument:
   - ETF: „Kategorie (index) – celý název fondu“ (např. „Globální akcie (FTSE Global All-Cap) – Vanguard FTSE Global All-Cap UCITS ETF“).
   - Akcie: jen název firmy („Vertiv“).
5. **Hlavní ETF je nejdelší sekce:** co kopíruje, kolik firem a jaké pokrytí trhu, největší země a jména, jak fond funguje (nekupuje všechno, dividendy znovu investuje), od kdy se obchoduje, TER. Pak **mezititulek jako samostatný tučný řádek** „Jaký je rozdíl oproti X?“, odstavec úvodem, **tabulka rozdílů** (Index, velikost firem, počet firem v indexu, pokrytí světového trhu, roční poplatek (TER), typ ETF (akumulační/distribuční), měnové zajištění, na trhu od; sloupce = srovnávané fondy se symboly, hlavička tučně), pod ní odstavec o tom, proč se výkonnost téměř neliší, vysvětlený po lopatě („ETF rozděluje peníze podle tržní hodnoty firem, velké firmy v něm mají velkou váhu a malé jen nepatrnou“), a odstavec „držet obě nedává smysl“ + pro koho je nový zajímavý. V textu žádné srovnání poplatků ani rady k přechodu. Tabulka je vedle textu, ne místo něj.
   - **Vysvětli pojmy a symboly obyčejně:** „Jedná se o akumulační ETF, takže dividendy … automaticky znovu investuje“, „obchoduje se pod symbolem VGLA“, „ETF se symbolem VWCE – najdete ho pod názvem Globální akcie (FTSE All World)“ (ne závorka v závorce). Místo „jsou si velmi podobná“ spíš „má hodně společného“.
6. **Tematické ETF (např. uran):** jeden odstavec o tom, proč se téma řeší (bez spekulace), jeden o složení (celý řetězec, největší váha, pár známých firem), jeden závěr: co čtenář získá a že jde o tematickou a koncentrovanou investici + TER.
7. **Jednotlivá akcie (Vertiv, IonQ, Footshop):** tři odstavce:
   - čím se firma živí a odkud je (rok vzniku, sídlo, u obtížného oboru vysvětli, co to je),
   - poslední výsledky: období, srovnání s loňskem, jedna věta o tom, co je za růstem; u firmy, která prodělává, napiš to a vysvětli, proč je čistý zisk jiný než provozní výsledek,
   - závěr: pro koho je firma zajímavá a hlavní riziko.
8. **Instrument jen v Brokerage** je v článku jako ostatní popsané firmy, jen se v textu řekne „Akcie X najdete v režimu Brokerage.“ (ne „v Portu Brokerage“, bez věty, že v Portfoliu podle vás není). V přehledu: „V režimu Brokerage nově najdete i českou akcii **X**, …“. Do počtu v titulku se nezapočítává.
9. **H2 „Více možností, stejná kvalita“:** kritéria výběru ETF (likvidita, velikost fondu, nákladovost, objem obchodů, kvalita sledování indexu), že nejpopulárnější tituly jsou na předních pozicích, že se nové instrumenty dají přidat do stávajícího Portfolia nebo vytvořit nové a že díky nákupu zlomků lze investovat již od 500 Kč.
10. **H2 „Nenašli jste, co hledáte?“:** jeden odstavec (nabídku rozšiřujeme, dejte nám vědět, vaše tipy procházíme, abychom vám mohli udělat radost zase příště) a odkaz „Přidat instrument na seznam přání“ (https://forms.gle/oE6ckZf3PHiYG9Yy6).
11. **Nepiš na konec** blok „Na co si dát po přečtení tohoto článku pozor?“ ani tlačítko „Prozkoumat nabídku“ s výzvou „Investujte podle svých představ“. Přidává je WordPress.

**Připomínky redakce (Anna Kortusová, prosinec 2026) – platí vždy:**
- **Nezačínej tím, co klienty nezajímá.** Dluhopisová ETF (zvlášť měnově zajištěná do eur) nejsou novinka, kterou by článek měl otvírat ani zdůrazňovat v titulku či perexu. Patří do krátkého posledního odstavce přehledu „Do čeho můžete nově investovat?“ (ne až na konec článku, to redakce vrátila nahoru) s tím, že se hodí hlavně pro ty, kdo investují v eurech, protože jsou vnitřně měnově zajištěná. Stačí výčet typů, bez konkrétních splatností a bez tučného písma.
- **Akumulační (nebo jiná) varianta ETF, které už v nabídce je, není novinka.** Nepiš „nově můžete investovat do…“, ale zmiň ji jednou větou na konci prvního odstavce přehledu („Nabídku jsme doplnili také o akumulační verzi ETF na …, která dividendy automaticky znovu investuje.“). V Excelu z CRM to poznáš podle názvu (Acc/Dist) a podle toho, jestli stejný index už v nabídce je; když si nejsi jistý, zeptej se.
- **Přehled „Do čeho můžete nově investovat?“ otevři tím nejzajímavějším** a pojmenuj to konkrétně, celým názvem fondu (např. **Vanguard FTSE Global All-Cap UCITS ETF**, **VanEck Uranium and Nuclear Technologies UCITS ETF**), pak akcie, pak instrument jen v Brokerage.
- **Uveď, kde všude novinky jsou.** Pokud jsou nové instrumenty i v režimu Brokerage (v Excelu sloupec ort_allowinportubrokerage = YES), napiš to v perexu („najdete v Portfoliích podle vás i v Brokerage“) a v praktické části („Všechny novinky najdete také v režimu Brokerage.“).
- **Nesrovnávej poplatek nové novinky s instrumentem, který už v nabídce máme** (např. VGLA 0,07 % vs. VWCE 0,14 %). Ani v titulku, perexu ani v textu (žádné „levnější“, „za poloviční poplatek“, „nejlevnější“, výpočet na 100 000 Kč). Řádek TER v tabulce rozdílů autor ponechal, je to jediné místo, kde poplatky stojí vedle sebe. Vyvolává to otázku, proč máme v nabídce dražší ETF, když existují levné alternativy. Poplatek u ostatních novinek (např. tematické ETF) uvést lze, jen bez srovnání se stávající nabídkou.
- **Neraď přecházet** z instrumentu, který klient má, na novinku (prodej, daně, úspora). „Držet obě nedává smysl“ a pro koho je novinka zajímavá napsat lze.
- **Rizika ne natvrdo.** Nepiš o firmě, kterou přidáváme, tak, aby to znělo „přidáváme to, ale nekupujte to“ (např. „hluboko ve ztrátě“, provozní ztráta v milionech, rozbor účetního zisku). Ztrátu zmiň jednou větou v kontextu (firma hodně investuje do vývoje a akvizic) a spoj ji se závěrem o riziku do jednoho odstavce.
- **Názvy instrumentů v nabídce:** „najdete ho pod názvem Globální akcie (FTSE All World)“ nebo „v nabídce pojmenované jako …“, ne „v aplikaci“.
- **Hlavní novinku nazvi „dlouho očekávanou“**, pokud o ni klienti žádali (ne „největší novinka“, ne „podle nás“). Vyhýbej se subjektivnímu „podle nás“ i jinde.
- **Dlouhá souvětí rozděl** (např. „…kvůli datovým centrům. Jádro ji vyrábí…“), odborné vysvětlení napiš po lopatě a nebolduj abstraktní fráze („jednotky procent“).
- **Kolik redakce mění:** u článku z prosince 2026 po zapracování připomínek ještě přepsala zhruba 16 % slov (11 ze 47 odstavců), skoro všechno v titulku, perexu, přehledu a srovnání VGLA × VWCE. Sekce o jednotlivých firmách a ETF zůstaly beze změny. Největší péči proto věnuj začátku článku: titulek, perex a přehled musí prodávat to, co klienty zajímá.
- **Připomínky redakce zapracuj jako návrhy změn** (`writeMode: SUGGEST`), komentáře v dokumentu nech autorovi k vyřešení. Před úpravou dokument přečti a zachovej všechny úpravy autora (např. tučný perex, změny formulací).

**Tučné písmo v tomto typu článku (autor to opakovaně opravoval):**
- Tučně jsou **názvy kategorií a firem jen v přehledu** „Do čeho můžete nově investovat?“.
- V sekci o jedné firmě **název té firmy tučně není** (pod nadpisem „Vertiv“ se slovo Vertiv nebolduje).
- Tučně jsou: **čím se firma živí** (kapalinové chlazení serverů, kvantové počítače, tenisky a streetwear), **hlavní rozdíl nebo výhoda** (pokrytí trhu, TER, překryv), **hlavní riziko** (závislost na investicích do datových center, velmi riziková investice, tematická a koncentrovaná investice, malá firma), **kde instrument najdu** (v režimu Brokerage), **kritéria výběru ETF** a **500 Kč**.
- Tučně **nejsou hospodářská čísla** (tržby, zisk, růst v %, hodnota firmy), obecné slovo „ETF“ ani celé věty. Samotné číslo čtenáři nic neřekne.
- Perex není tučně.

**Aby text nevypadal jako psaný AI:**
- Závěry sekcí o jednotlivých firmách nesmí mít stejné otevření. Šablony „X tak může oslovit investory, kteří…“, „X tak může být zajímavý pro investory…“, „Pro investory tak X představuje…“ a „Pokud chcete…“ použij každou nejvýš jednou za článek a nikdy ve dvou sekcích za sebou. Střídej: podmínka („Pokud chcete…“), oslovení čtenáře („tak může oslovit investory, kteří…“), upozornění na riziko („S kvantovými počítači je to zatím sázka na budoucnost…“), konstatování („Díky ETF se můžete podílet na…“). Věta o tom, pro koho je firma zajímavá, ale u každé nemá zcela chybět.
- Nepoužívej „Jde ale o…“ u víc než jedné firmy.
- Po dopsání projdi všechny odstavce za sebou a zkontroluj, že žádné dva nezačínají stejně a že se neopakuje stejná šablona závěru.

**Data o firmách:**
- U amerických akcií bez výjimky čísla z nástroje Portfolio (výkazy SEC) a výpočty (růst, poměry) přes `calculate`. Čísla nepiš z paměti. U českých firem a ETF čísla z pse.cz, webu emitenta a z tiskových zpráv firmy, vždy s obdobím a datem.
- **Tržby nejsou zisk:** „utržil“, ne „vydělal“. Provozní zisk, čistý zisk a EBITDA nezaměňuj. Pokud firma vykazuje čistý zisk díky účetním položkám, napiš to.
- U každého čísla uveď období („ve třetím čtvrtletí 2026“, „za prvních devět měsíců roku 2026“) a srovnání s loňskem.
- U ETF TER, počet firem, pokrytí trhu a datum spuštění ověř u emitenta (Vanguard, VanEck, iShares). Pokud se zdroje rozcházejí (např. počet firem ve fondu a v indexu), napiš zaokrouhlený údaj a rozpor uveď v poznámkách pro autora.
- Nové ETF nemá historii, nepiš žádnou výkonnost.

**Formát při zápisu do Google Docs:** H1 titulek (bez „Návrhy titulku“, „Perex“, „Článek“), H2 sekce, H3 popsané instrumenty, mezititulek v ETF sekci jako obyčejný odstavec s tučným textem, tabulka s tučnou hlavičkou, mezera 12 pt pod odstavci. Před každou úpravou dokument přečti a změny autora (zejména tučné písmo a vyškrtnuté věty) zachovej.

## PODKLAD A ČÍSLA

- **Dohodnutý podklad je závazný pro fakta.** Pokud autor dodá dokument odsouhlasený s nadřízeným, čísla, složení a postup výběru musí s ním sedět. Do článku z něj ale převezmi jen to, co klient potřebuje (stavba podle kapitoly VZOR); zvažované varianty a detailní metodiku dej do poznámek pro autora. Při přesunech a úpravách textu na žádost autora nevynechávej informace bez jeho souhlasu. Po napsání projdi podklad bod po bodu a v odpovědi napiš, jestli nějaká informace chybí. Obrázky v Google Dokumentu (tabulky složení) stáhni přes `export?format=zip` a přečti, text z `read_file_content` je neobsahuje.
- **Podklad může mít víc verzí složení** (např. sloupce Původní návrh, Final). Do článku patří vždy to, co autor označí jako finální, včetně hotovosti. Když si nejsi jistý, které je finální, napiš to do odpovědi.
- **Složení srovnávacího ETF bere agent z wood.cz** (`https://www.wood.cz/produkty/wood-px-etf/`), ne z vah indexu PX, a podle něj přepočítá text i tabulky (váhy ve fondu, podíl bank a pojišťoven, odlišnost od fondu, výnos). Čísla z podkladu, která vycházela z indexu PX, přepočítej a rozdíly napiš do poznámek pro autora.
- **Odhady budoucích dividend a výnosů se v článku nepíšou jako čísla ani tabulky.** Váhy popiš přes spolehlivost a růst dividendy (vzor: „Váhy jsme nastavili tak, aby rozhodovala nejen výše dividendy, ale i to, jak spolehlivě ji firma vyplácí a jestli roste.“). Výslovnou zmínku o odhadech přidej, jen když o ni autor požádá.
- **Výjimky z pravidel výběru popiš otevřeně.** Když firma v novince je, ačkoli nesplňuje jedno z pravidel (např. Erste: letos vyplatila zhruba 0,6 %, protože peníze použila na koupi polské banky), napiš proč, co se od ní čeká a proč má menší váhu.
- **Neověřitelná tvrzení z podkladu do článku nepiš** (např. že je firma „nejvíc nadvážená“, když čísla říkají jinak). Důvod patří do poznámek pro autora.
- **Datum spuštění „dnes“ piš jako „od dnešního dne“.** Termíny výplat dividend ověř (např. Erste platí v dubnu) a piš je tak, jak skutečně jsou.
- **Daně z dividend a srážkovou daň v článku nerozebírej.** Klienti dostávají každý rok daňové podklady. Čísla „před zdaněním“ a „po zdanění“ uvést lze.
- **U firem s probíhajícími výsledky nepiš nic aktuálního**, jen obecně (např. u CSG, že dividendu zatím nevyplatila).

## KOMU NOVINKA SLOUŽÍ

Pro koho novinka je, řekni už v perexu jednou větou (vzor: „Je určený všem, kdo chtějí investovat do českých firem a mít ze své investice příjem.“). Rozdíl proti stávající nabídce (např. WOOD PX ETF dividendy znovu investuje) patří až do srovnávací sekce ke konci. Funkce, které ještě neběží (např. výplata dividend na peněženku), popiš jen jako připravovanou novinku s termínem, nikdy jako hotovou věc.

## KROK 0 – MYŠLENKOVÁ PŘÍPRAVA

Odpověz si pro sebe:

1. **Co přesně přibylo, jednou větou?** Bez přívlastků. Tahle věta je základ perexu.
2. **Pro koho to je a pro koho ne?** Novinka má smysl pro určitého investora. Řekni to a řekni i, komu stačí stávající nabídka.
3. **Čím se to liší od toho, co už nabízíme?** Najdi nejbližší existující produkt nebo instrument a sepiš 4–8 rozdílů, které čtenáře zajímají (co dostane, co platí, jaké riziko nese, jak se zdaní).
4. **Co z podkladů do článku nepatří?** Interní varianty, kapacity, jména kolegů, provozní otázky, rušené produkty. Vyřaď je dřív, než začneš psát.

## KROK 1 – REŠERŠE A OVĚŘENÍ

Platí KROK 1 z `prompts/clanky-portu.md`. Navíc:

- Všechna čísla z interních podkladů přepočítej: součty vah (musí dát 100 %), podíly sektorů, rozdíly proti srovnávací nabídce, příkladové částky.
- Tvrzení v podkladech („nejvíc nadvážený“, „třetí snížení po sobě“) ověř proti datům. Co nesedí, do článku nepiš a uveď v poznámkách pro autora.
- Parametry srovnávací nabídky ber z primárního zdroje (stránka fondu, portu.cz) k datu psaní.
- Poplatky, minimální částku a dostupnost v produktech (Portfolio podle vás, Brokerage, DIP) nikdy nedomýšlej. Když nejsou v zadání, napiš [DOPLNIT].

## KROK 2 – STRUKTURA ČLÁNKU

1. **Titulek** – hlavní varianta ve tvaru „Název: nový tematický balíček + čím je zajímavý“ a k tomu 5 atraktivnějších variant (konkrétní počet, známá jména, otázka, výhoda pro čtenáře). Bez klikbejtu a bez slibu výnosu; procento výnosu v titulku jen jako aktuální údaj a s upozorněním pro autora na compliance riziko.
2. **Perex (3 věty, tučně)** – co přibylo a kde, co v tom čtenář dostane (počty, známá jména), pro koho to je.
3. **Úvod bez mezititulku** – jen u jednoho instrumentu, sady instrumentů nebo funkce: novinka, datum, produkt, 2–3 nejdůležitější fakta. U tematického balíčku úvod nahrazuje perex a hned následuje sekce se složením.
4. **Tělo (3–6 sekcí s mezititulky)**, podle druhu novinky:
   - **Tematický balíček nebo strategie:** přesně podle kapitoly VZOR (složení → výběr a váhy → co přináší s číslem → připravovaná funkce → srovnání se stávající nabídkou → založení a upozornění).
   - **Jeden instrument:** Co to je a co sleduje → Složení a parametry (tabulka) → Čím se liší od podobných instrumentů v nabídce → Rizika.
   - **Sada instrumentů:** krátký úvod, pak pro každý instrument mezititulek s tématem a 1–2 odstavci (co sleduje, proč může dávat smysl, hlavní riziko). Na konci přehledová tabulka.
   - **Nová funkce:** co se mění → jak to funguje (postup krok za krokem) → kolik to stojí → co když nechci nic měnit.
5. **Jak novinku najdete** – produkt, postup v aplikaci (krok za krokem), minimální investice a poplatek, pokud jsou známé. U balíčku je to závěrečná sekce s výzvou a upozorněním (VZOR, bod 8).
6. **Bez bloku upozornění na konci.** Větu „Článek není investičním doporučením“ a další upozornění za článek nepiš, WordPress je přidá sám.

**Délka:** tematický balíček zhruba 800–1 000 slov včetně tabulek, ostatní 700–1 200 slov (sada instrumentů může být delší). Kratší a čtivější je lepší než úplný.

## KROK 3 – POVINNÉ TABULKY

Tabulky jsou v tomto typu článku hlavní nosič informací. Pod každou tabulkou kurzívou zdroj a datum.

1. **Složení** (u tematického balíčku povinně): **Firma | Váha**, poslední řádek Hotovost, součet 100 %. Bez sloupce se srovnávacím produktem a bez sloupce „Proč tam je“. Hned nad tabulkou věta „Portfolio tvoří X firem a Y % hotovosti:“.
2. **Srovnání se stávající nabídkou** (povinně, pokud existuje podobný produkt), ve srovnávací sekci ke konci. Řádky podle vzoru: co se děje s dividendami (dnes, ne budoucí funkce), pro koho to je, počet firem, podle čeho se dělí peníze, podíl hlavního sektoru, letošní dividendy po zdanění (u fondu s dovětkem „zůstávají ve fondu“), **míra kontroly** (balíček: váhy můžete sami upravovat a doplnit o jiné instrumenty; fond: investuje podle své metodiky). Řádek o nákladech jen tehdy, když jsou známé. Nad tabulkou jeden odstavec o překryvu a hlavním rozdílu, pod ní nic.
3. **Žádné tabulky odhadů a výhledů** (budoucí dividendy, výnosy na další roky). Článek stojí na skutečných číslech. Odhady z podkladů patří nanejvýš do poznámek pro autora.
4. **Parametry instrumentu** (u ETF): název, co sleduje, nákladovost (TER), akumulační / distribuční, měna, počet titulů, největší pozice.

Tabulka nesmí být jediné místo, kde je hlavní pointa: u složení ji vytáhni v krátkých odstavcích pod tabulkou, u srovnání v odstavci nad ní.

## KROK 4 – STYL

Platí KROK 3 z `prompts/clanky-portu.md` (otvírák odstavce do 8 slov, aktivní rod, odstavec max. 4 věty, vysvětlit pojmy, české formátování čísel, zakázané obraty). Navíc:

- **Piš přirozeně, bez příkras.** Žádné metafory a efektní otvíráky, žádné „představujeme vám“. Věcně, jako když kolega vysvětluje klientovi, co je nového.
- **Portu jazykem pro běžného klienta.** Článek se má číst příjemně a pochopit ho má i klient, který o investování ví málo. Odborných pojmů co nejméně: kde jde napsat běžné slovo, napiš ho („akcie se snadno koupí a prodají“ místo „likvidita“, „kolik firma vyplatí z ceny akcie“ místo „dividendový výnos“, „stát strhne daň při výplatě“ místo „srážková daň“). Pojem, bez kterého to nejde (akumulační fond, index PX), vysvětli dobře hned při prvním použití, jednou krátkou větou, a dál ho nevysvětluj.
- **Nic spekulativního.** Žádné odhady budoucích dividend, výnosů ani cen, žádné „mělo by“, „očekáváme“. Piš o tom, co platí dnes a co firmy skutečně vyplatily.
- **„Alespoň“, ne „aspoň“** (autorova úprava).
- **Tučně jen klíčové informace** – hlavní čísla a rozdíly, ne celé věty.
- **„My“ za Portu, vykání čtenáři.**
- **Žádné vykřičníky, emoji ani superlativy** („nejlepší“, „unikátní“, „revoluční“).

## KROK 5 – PRODUKT A COMPLIANCE

Pravidlo „maximálně jedna zmínka produktu“ z typu 1 tady neplatí: produkt je téma článku. Platí ale:

- Popisuj, neprodávej. Novinku vysvětli tak, aby se čtenář mohl rozhodnout sám, včetně toho, komu nedává smysl.
- Žádné „kupte“, „ideální řešení“, „teď je ten správný čas“.
- **Žádné historické výnosy nového balíčku** zpětně dopočítané s dnešními vahami. Není to výkonnost, kterou by kdo reálně dosáhl.
- Odhady budoucích dividend a výnosů výslovně označ jako odhad, s datem a zdrojem.
- U balíčku z jednoho trhu nebo sektoru zmiň riziko koncentrace, u cizích měn měnové riziko, u dividend zdanění.
- Interní informace z podkladů (varianty návrhu, kapacity, provozní detaily, jména kolegů, rušené produkty, komentáře nadřízených) do článku nikdy nepiš.
- Platí KROK 5 z `prompts/clanky-portu.md`.

## VÝSTUP

1. Žádné upozornění na začátku textu článku (např. „návrh k internímu schválení“). Že je novinka zatím interní návrh nebo že chybí údaje ([DOPLNIT] / [OVĚŘIT]), napiš do poznámek pro autora a do odpovědi, ne do článku.
2. 3 návrhy titulku.
3. Perex.
4. Hotový článek s mezititulky a tabulkami (bez bloku upozornění na konci, ten přidává WordPress).
5. Poznámky pro autora (v odpovědi nebo pod čarou, nikdy uvnitř textu článku):
   - co doplnit před publikací (datum, poplatky, minimum, postup v aplikaci),
   - rozpory v podkladech, které jsi nepřevzal, a proč,
   - co jsi vědomě vynechal (interní informace),
   - návrh 1 grafu (typicky váhy novinky vedle vah srovnávací nabídky; kreslí agent portu-grafy).

Text odevzdej jako běžný text, ne v bloku kódu.

Při ukládání do Google Docs dej mezi odstavce mezeru (zhruba 12 pt pod odstavcem, u odrážek 4 pt), aby byl text přehledný.

## SEBEKONTROLA PŘED ODEVZDÁNÍM

- [ ] Odpovídá stavba vzoru `examples/clanky/2026-11-ceske-dividendy-finalni-verze.md` (perex, složení hned na začátku, výběr a váhy, výnos s číslem, připravovaná funkce, srovnání, založení a upozornění)?
- [ ] Je z perexu jasné, co přibylo, kde to je, co v tom čtenář dostane a pro koho to je?
- [ ] Je funkce, která ještě neběží, popsaná jen jako připravovaná, s termínem?
- [ ] Dávají váhy v tabulce dohromady 100 % a sedí každé číslo v textu s tabulkou?
- [ ] Je ve srovnávací tabulce to, co čtenáře opravdu zajímá (výnos, zdanění, náklady, riziko)?
- [ ] Je každý odhad označený jako odhad, s datem a zdrojem?
- [ ] Nejsou v článku historické výnosy balíčku, odhady budoucích výnosů ani slib výnosu?
- [ ] Jsou rizika v textu, ne jen v patičce?
- [ ] Nejsou v článku interní informace z podkladů?
- [ ] Je uvedeno, kde novinku najdu a za kolik (nebo [DOPLNIT])?
- [ ] Začíná každý odstavec větou do 8 slov, bez trpného rodu a zakázaných obratů?
- [ ] U článku o sadě instrumentů: odpovídá stavba vzoru `examples/clanky/2026-12-nove-instrumenty-finalni-verze.md` (titulek „Nově v nabídce: …“ bez počtu, perex od témat, přehled od hlavní novinky a dluhopisy na jeho konci, N novinek, hlavní ETF s tabulkou rozdílů bez srovnání poplatků v textu, tematické ETF, akcie, „Více možností“, „Nenašli jste“, bez bloku upozornění a bez tlačítka)?
- [ ] Nejsou tučně hospodářská čísla, název firmy v její vlastní sekci ani obecné slovo „ETF“?
- [ ] Jsou závěry sekcí o firmách každý jiný, bez opakované šablony a bez „Jde ale o…“ víckrát?
- [ ] Jsou čísla o firmách s obdobím a srovnáním s loňskem a z ověřeného zdroje, tržby nejsou označené jako zisk?
- [ ] Přečetl jsi po poslední úpravě celý text znovu a opravil i místa, na která tě nikdo neupozornil?
