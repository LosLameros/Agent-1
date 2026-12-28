# Archiv komentářů do médií

Vzorové komentáře, které analytik Portu poslal do redakcí. Slouží subagentovi `komentare-do-medii` (`.claude/agents/komentare-do-medii.md`) jako podklad pro styl a strukturu.

Texty jsou uložené **doslova**. Slouží k tomu, aby agent poznal, na jaké typy otázek se média ptají a jak na ně analytik odpovídá (typologie je v kapitole 3a promptu agenta). Agent z nich přebírá stavbu a způsob uvažování.

| Soubor | Typ | Téma |
|---|---|---|
| `2026-09-volkswagen-dodavatele.md` | odpověď na otázku novináře | Kolik vyváží Česko do koncernu VW a kdo jsou hlavní dodavatelé |
| `2026-09-volkswagen-zavirani-tovaren.md` | obecný komentář k události | Zavírání továren VW v Německu, německý průmysl a dopad na Česko |
| `2026-08-vysledky-nvidia-microsoft-alphabet.md` | komentář ke čtvrtletním výsledkům | Nvidia, Microsoft, Alphabet |
| `2026-e15-jednorozci-cee.md` | sada otázek (E15) | Žebříček technologických jednorožců v CEE, kritické čtení žebříčku |
| `2026-idnes-ipo-spacex.md` | sada otázek k IPO (iDNES) | Úpis SpaceX: vhodnost, přístup drobných investorů, indexy |
| `2026-parket-seznam-saaspocalypse.md` | osobní sloupek do newsletteru (Parket, Seznam Zprávy) | Obrat nálady u softwarových firem, Meta jako příležitost |
| `2026-10-ai-agenti-cestovni-platformy.md` | sada otázek, schválená po připomínkách autora | AI agenti (Meta Muse) a Booking, Expedia, Airbnb: fundament, nebo nálada; kdo je ohrožený |
| `2026-10-upis-doornite.md` | sada otázek k výsledku úpisu, schválená po připomínkách autora | Úpis DOORNITE na trhu Start: výsledek, poptávka podle cen, cena v pásmu, ocenění a dluh |
| `2026-10-vysledky-meta-tesla-3q.md` | **hlavní vzor pro komentář k výsledkům**, finální verze autora | Meta a Tesla 3Q 2026: 333 a 281 slov, tři odstavce, různé začátky odstavců, poučení z úprav |
| `2026-10-vysledky-microsoft-1q-fy27.md` | komentář k výsledkům, schválený autorem (výhled doplněn později) | Microsoft 1Q FY27: Azure +48 %, závěr se dvěma scénáři pro akcie, navázání na minulé čtvrtletí |
| `2026-11-vysledky-apple-4q-fy26.md` | komentář k výsledkům, finální verze autora | Apple 4Q FY26: kratší věty, méně čárek, občasný burzovní výraz, riziko dotažené k dopadu na akcie |
| `2026-11-vyprodej-trhu-vix.md` | sada otázek k výprodeji na trzích, schválená po úpravách | korekce S&P 500, odraz Nvidie v premarketu, index strachu VIX |
| `2026-12-vyhled-2027.md` | **vzor pro výhled na příští rok** (sada 8 otázek, HN), schválený po autorových úpravách v Google Docs a mých opravách | výhled trhů, S&P 500, technologie a paměti, IPO OpenAI a indexy, dluhopisy, dolar, PX a ČEZ Energy; rozbor změn obou stran |
| `../../vystupy/komentare/2026-12-29-vyhled-akciove-trhy-2027.md` | **vzor pro akciový výhled bez otázek** (zatím bez potvrzení autora) | výhled pro HN převzatý, aktualizovaný o prosincové události a zkrácený na polovinu, plynulý text bez otázek |

Nové hotové komentáře ukládá agent do `vystupy/komentare/`. Když uživatel potvrdí, že text odešel do redakce v dané podobě, přesuň nebo zkopíruj jeho finální verzi sem, aby archiv vzorů rostl.
