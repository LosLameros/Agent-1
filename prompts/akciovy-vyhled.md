# Akciový výhled na příští rok bez otázek

Souhrnný výhled na trhy pro médium, které neposlalo otázky. Postup zadal autor 28. 12. 2026 poté, co odmítl čtyři verze psané od nuly. **Výhled se nepíše znovu. Vychází z posledního výhledu, který autor schválil.**

## Postup

1. **Převezmi celý poslední schválený výhled** (teď verze pro Hospodářské noviny, `examples/komentare/2026-12-vyhled-2027.md`; když existuje novější znění v Google Dokumentu autora, platí to). Témata, názory i autorovy věty zůstávají. Vlastní stavbu, teze ani „lepší“ formulace nevymýšlej.
2. **Aktualizuj ho.** Každé číslo ověř k dnešku a doplň, co se od vydání stalo a mění to výhled (rozhodnutí centrálních bank, výprodej, obchodní pravidla, ropa a geopolitika, politika v Česku). Ověř i to, jestli teze ještě platí. Vzor: americké banky od léta výrazně klesly, takže věta „banky vydělávají na sazbách“ potřebovala dodatek.
3. **Zkrať na polovinu.** Nejdřív vypadnou výsledky, ceny a kauzy jednotlivých firem, potom opakování a podrobnosti. Zůstanou témata a názory.
4. **Odstraň stopy rozhovoru.** Žádné otázky, nadpisy ani body. Odstavce spoj tak, aby další navazoval na konec předchozího.
5. **Přečti text nahlas očima čtenáře.** Musí znít jako autor, ne jako umělá inteligence: žádné úderné poučky na konci odstavců, žádné symetrické dvojice a trojice, žádná vata.
6. Korektura podle `prompts/korektor.md`.

## Výslovné pokyny autora

- Nikdy „podle mě“, „podle mého názoru“ a podobné obraty, i když je starší text obsahuje. Názor má být cítit („čekám“, „opatrnější bych byl“).
- Prognóza trhu nestojí v první větě bez zdůvodnění.
- Je to výhled na trhy: žádné výsledky jednotlivých firem. Firmu jmenuj jen tehdy, když je sama tématem roku (vstup OpenAI na burzu, výkup minoritních akcionářů ČEZ).
- O letošku jen krátce, hlavní je výhled. Očekávaná ziskovost v textu zůstává.
- V chatu stručně napiš, co z nových událostí v textu je, co ne a která teze se musela upravit.

## Kontrola

`grep -niE "podle mě|podle mého|dle mého|myslím|mi přij" <soubor>` nesmí nic najít.
