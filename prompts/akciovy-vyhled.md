# Akciový výhled na příští rok bez otázek

Souhrnný výhled na trhy pro médium, které neposlalo otázky. Postup zadal autor 28. 12. 2026. Odmítl texty psané od nuly bez vazby na jeho názory i zkrácenou kopii výhledu pro Hospodářské noviny, protože **jiné médium nesmí poznat, že dostalo stejný text**.

## Postup

1. **Z posledního schváleného výhledu převezmi názory, ne věty.** Zdroj je `examples/komentare/2026-12-vyhled-2027.md`, případně novější znění v Google Dokumentu autora. Nový text nesmí tvrdit opak, pokud se nezměnila fakta.
2. **Zjisti, co se od něj změnilo.** Události i posun samotných výhledů: sazby v projekcích centrálních bank, cíle bank pro S&P 500, očekávané zisky a ocenění, odhady inflace a ropy, termíny. U každého si zapiš hodnotu dřív a teď se zdrojem.
3. **Tahle změna je osa textu.** Začni tím, co se na trhu za poslední měsíc stalo, a u každého tématu řekni, jak se výhled posunul a co z toho plyne. Pořadí témat, úvod, závěr i příklady musí být jiné než v předchozím výhledu.
4. **Teze, které přestaly platit, oprav.** Příklad z prosince 2026: banky byly v HN mezi favority, jejich akcie pak spadly kvůli úvěrům na datová centra.
5. **Délka nejvýš polovina** původního výhledu. Žádné otázky, nadpisy ani body, odstavce na sebe navazují.
6. **Přečti text očima čtenáře.** Musí znít jako autor, ne jako umělá inteligence: žádné poučky na konci odstavců, žádné symetrické dvojice a trojice, žádná vata.
7. Korektura podle `prompts/korektor.md`.

Vzor: `vystupy/komentare/2026-12-29-vyhled-akciove-trhy-2027.md` (zatím bez potvrzení autora).

## Druhá varianta: přehled výhledů velkých domů

Když autor nechce vycházet ze svého staršího výhledu, složí se text z výhledů, které vydaly velké banky a média (JPMorgan, Goldman Sachs, Morgan Stanley, BlackRock, Morningstar, Reuters, Yahoo Finance, Forbes).

- Čti originály, ne shrnutí z vyhledávače, a ověř datum. Cíle z listopadu mohly banky v prosinci změnit.
- Nepiš seznam „banka A říká, banka B říká“. Zajímavé je, **v čem se neshodnou** a proč, co je překvapivé v datech a co z toho plyne pro běžného investora.
- Procenta k cílovým hodnotám přepočítej na dnešní stav indexu.
- Autorův názor zůstává: řekni, která část odhadů je mu bližší a co bude sledovat.

Vzor: `vystupy/komentare/2026-12-29-vyhled-podle-bank-2027.md` (zatím bez potvrzení autora).

## Výslovné pokyny autora

- Nikdy „podle mě“, „podle mého názoru“ a podobné obraty, i když je starší text obsahuje. Názor má být cítit („čekám“, „opatrnější bych byl“).
- Prognóza trhu nestojí v první větě bez zdůvodnění.
- Je to výhled na trhy: žádné výsledky jednotlivých firem. Firmu jmenuj jen tehdy, když je sama tématem roku (vstup OpenAI na burzu, výkup minoritních akcionářů ČEZ).
- O letošku jen krátce, hlavní je výhled. Očekávaná ziskovost v textu zůstává.
- V chatu stručně napiš, co z nových událostí v textu je, co ne a která teze se musela upravit.

## Kontrola

`grep -niE "podle mě|podle mého|dle mého|myslím|mi přij" <soubor>` nesmí nic najít.

Shoda s předchozím výhledem: spočítej podíl slov, která leží ve čtveřicích slov společných oběma textům. Má být do 5 % (kopie z 28. 12. měla 51 %, přepsaná verze 0,9 %).
