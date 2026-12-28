# Akciový výhled na příští rok bez otázek

Souhrnný výhled na trhy pro médium, které neposlalo otázky. Postup zadal autor 28. 12. 2026. Odmítl texty psané od nuly bez vazby na jeho názory i zkrácenou kopii výhledu pro Hospodářské noviny, protože **jiné médium nesmí poznat, že dostalo stejný text**.

## Postup

1. **Z posledního schváleného výhledu převezmi názory, ne věty.** Zdroj je `examples/komentare/2026-12-vyhled-2027.md`, případně novější znění v Google Dokumentu autora. Nový text nesmí tvrdit opak, pokud se nezměnila fakta.
2. **Zjisti, co se od něj změnilo.** Události i posun samotných výhledů: sazby v projekcích centrálních bank, cíle bank pro S&P 500, očekávané zisky a ocenění, odhady inflace a ropy, termíny. U každého si zapiš hodnotu dřív a teď se zdrojem.
3. **Tahle změna je osa textu.** Začni tím, co se na trhu za poslední měsíc stalo, a u každého tématu řekni, jak se výhled posunul a co z toho plyne. Pořadí témat, úvod, závěr i příklady musí být jiné než v předchozím výhledu.
4. **Teze, které přestaly platit, oprav.** Příklad z prosince 2026: banky byly v HN mezi favority, jejich akcie pak spadly kvůli úvěrům na datová centra.
5. **Délka nejvýš polovina** původního výhledu a vždy nejvýš 1,5 strany A4 (asi 700 slov). Žádné otázky, nadpisy ani body, odstavce na sebe navazují.
6. **Přečti text očima čtenáře.** Musí znít jako autor, ne jako umělá inteligence: žádné poučky na konci odstavců, žádné symetrické dvojice a trojice, žádná vata.
7. Korektura podle `prompts/korektor.md`.

Vzor: `vystupy/komentare/2026-12-29-vyhled-akciove-trhy-2027.md` (zatím bez potvrzení autora).

## Osobní výhled (výchozí podoba od 28. 12. 2026)

Autor odmítl i přehled „tahle banka říká tohle, tahle tohle“. Výhled je **jeho osobní názor**.

- Kostrou jsou autorovy názory z posledního schváleného výhledu. Výhledy velkých bank a médií slouží jen jako podklad: ověřit fakta, najít téma, které v textu chybí (recese, regiony, drahé „bezpečné“ sektory, dluhopisy), a zkontrolovat, že autor neříká něco překonaného.
- **V textu nejsou názvy bank ani „analytici čekají“.** Každá myšlenka má podobu autorova postoje: „čekám“, „opatrnější bych byl“, „pozor bych si dal“. **Žádné tipy** (co se líbí, co koupit, do čeho se nehrnout); vzory z 28. 12. je ještě obsahují, nepřebírej je.
- **Žádné cílové hodnoty indexů ani bodové prognózy.** Stačí směr a síla („spíš jednociferný růst“). Čísla jen u toho, co se už stalo, a málo.
- Originální výrok nebo výpočet konkrétního člověka nevydávej za autorův. Buď ho vynech, nebo napiš obecně známou podstatu vlastními slovy.
- Názory, které autor dosud nikde neřekl, mu v chatu vypiš, aby je potvrdil. Do textu poznámky nepatří.
- Google Dokument může autor sdílet, takže ani název záložky nesmí prozrazovat, z čeho text vznikl.

Vzor: `vystupy/komentare/2026-12-29-vyhled-osobni-2027.md` (zatím bez potvrzení autora).

## Výslovné pokyny autora

- Nikdy „podle mě“, „podle mého názoru“ a podobné obraty, i když je starší text obsahuje. Názor má být cítit („čekám“, „opatrnější bych byl“).
- Prognóza trhu nestojí v první větě bez zdůvodnění.
- Je to výhled na trhy: žádné výsledky jednotlivých firem. Firmu jmenuj jen tehdy, když je sama tématem roku (vstup OpenAI na burzu, výkup minoritních akcionářů ČEZ).
- O letošku jen krátce, hlavní je výhled. Očekávaná ziskovost v textu zůstává.
- V chatu stručně napiš, co z nových událostí v textu je, co ne a která teze se musela upravit.

## Kontrola

`grep -niE "podle mě|podle mého|dle mého|myslím|mi přij" <soubor>` nesmí nic najít.

Shoda s předchozím výhledem: spočítej podíl slov, která leží ve čtveřicích slov společných oběma textům. Má být do 5 % (kopie z 28. 12. měla 51 %, přepsaná verze 0,9 %).
