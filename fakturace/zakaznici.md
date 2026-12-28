# Databáze odběratelů

Zdroj: tabulka zákazníků od uživatele (stav 10/2026) + vydané faktury v `examples/faktury/`.
Údaje z faktury mají přednost před tabulkou: faktura je to, co skutečně odešlo. Rozpory jsou u každého odběratele uvedené v „Poznámkách“.

Legenda režimů (podrobně v `.claude/agents/fakturace.md`):
- **CZ** – tuzemsko, česká šablona „FAKTURA – DAŇOVÝ DOKLAD“, Kč, DPH 21 %, účet 295661016/0300
- **EU** – plátce DPH v jiném státě EU, anglická šablona „INVOICE“, EUR, bez DPH (dodání zboží do JČS), IBAN
- **EXPORT** – mimo EU, anglická šablona „INVOICE“, EUR, bez DPH (vývoz zboží), IBAN

---

## JETI model s.r.o.
- **Kontakt:** Zdeněk Raška · tel. 603 709 212 · e-mail neúplný (začíná `zraska@`)
- **Adresa:** Lomená 1530, 742 58 Příbor, Česká republika
- **IČO:** 26825147 · **DIČ:** CZ26825147
- **Režim:** CZ · **Splatnost:** 7 dní (26053 a 26056 na přání uživatele, dříve 10 dní) · **Doprava:** na faktuře 26049 nebyla
- **Fakturované položky:** Hlava knyplíku V5 – 42,00 Kč · Díl hmatníku větší V2 – 15,00 Kč · Klíč V-2 – 32,00 Kč · Tlačítko univerzál – 10,00 Kč · Koncovka pitot – 47,00 Kč · Trubka pitot – 18,00 Kč · Tlačítko trim – 9,00 Kč (za ks bez DPH)
- **Faktury:** 26049 (21. 09. 2026, 50 820,00 Kč s DPH) · 26053 (07. 10. 2026, 55 539,00 Kč s DPH, splatnost 7 dní na přání uživatele) · 26056 (16. 10. 2026, 41 987,00 Kč s DPH, splatnost 7 dní) · 26057 (19. 10. 2026, 16 516,50 Kč s DPH) · 26059 (27. 10. 2026, 11 495,00 Kč s DPH) · 26060 (05. 11. 2026, 32 670,00 Kč s DPH) · 26061 (16. 11. 2026, 34 182,50 Kč s DPH) · 26063 (19. 11. 2026, 42 156,40 Kč s DPH) · 26066 (26. 11. 2026, 19 965,00 Kč s DPH) · 26067 (02. 12. 2026, 36 900,00 Kč, bez DPH – neplátce) · 26069 (11. 12. 2026, 25 670,00 Kč, bez DPH) · 26070 (16. 12. 2026, 38 400,00 Kč, bez DPH) · 26072 (21. 12. 2026, 38 400,00 Kč, bez DPH)
- **Poznámky:** Na faktuře 26049 je DIČ vytištěné dvakrát („CZ26825147CZ26825147“). Jde o chybu v adresáři FakturaOnline a je potřeba ji tam opravit. Od faktury 26053 se píše „Hlava knyplíku“ s diakritikou, jak to zadal uživatel (na 26049 bylo „knypliku“).

## Tomáš Trnka
- **Kontakt:** tel. 618 919 200 · e-mail neúplný (začíná `tom.148`)
- **Adresa:** Miskovice 148, 285 01 Miskovice, Česká republika
- **IČO / DIČ:** neuvedeno (pravděpodobně fyzická osoba nepodnikatel)
- **Režim:** CZ · **Splatnost:** neznámá, výchozí 10 dní
- **Faktury:** žádné v podkladech. Uživatel je dodávat nebude, údaje si vyžádej až při první faktuře.

## HPH models, s.r.o.
- **Kontakt:** Hodan · tel. 777 304 120 · e-mail neúplný (začíná `jirka@h`)
- **Adresa (na faktuře):** Čáslavská 257, Karlov, 284 01 Kutná Hora, Česká republika
- **IČO:** 27221334 · **DIČ:** CZ27221334
- **Režim:** CZ · **Splatnost:** 10 dní · **Doprava:** na faktuře 26009 nebyla
- **Fakturované položky:** Me 410 – 452,00 Kč · FW 189 – 183,00 Kč · Ta 154 – 306,00 Kč (vše za ks bez DPH)
- **Faktury:** 26009 (20. 02. 2026, 16 308,38 Kč s DPH)
- **Poznámky:** Oficiální název je s čárkou („HPH models, s.r.o.“). V tabulce zákazníků je bez ní.

## Owl models s.r.o.
- **Kontakt:** Hobža · tel. 603 728 096 · e-mail neúplný (začíná `owl@ow`)
- **Adresa na faktuře 25012:** 31, Čermná ve Slezsku, 74901 Čermná ve Slezsku, Česká republika
- **Adresa v tabulce zákazníků:** Mánesova 321/6, 746 01 Opava
- **IČO:** 01627244 · **DIČ:** CZ01627244
- **Režim:** CZ · **Splatnost:** 7 dní (dle 25012) · **Doprava:** na faktuře nebyla
- **Fakturované položky (2025, bez DPH):** MG-81 1/72 – 37,00 · MG-81 1/48 – 47,00 · MG-131 1/72 – 40,00 · MG-131 1/48 – 45,00 · OWLME 72001 – 18,00 · OWLME 48001 – 22,00 Kč/ks
- **Faktury:** 25012 (23. 04. 2025, 6 270,00 Kč, ještě jako neplátce DPH)
- **Poznámky:** Adresy se liší. Formát „31, Čermná ve Slezsku“ je typický pro adresu převzatou z ARES, takže jde nejspíš o sídlo firmy, kdežto Opava může být provozovna. Před první fakturou se zeptej, kterou adresu použít.

## PJB Hobby Sp. z o.o.
- **Kontakt:** Pawel Buchaniec · tel. +48 122 848 328 · e-mail neúplný (začíná `pawel.b`)
- **Oficiální název (na faktuře):** PJB HOBBY SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ
- **Adresa:** Koźmice Wielkie 781, 32-020 Wieliczka, Polsko (na faktuře 26038: „781, 32020 Koźmice Wielkie, Poland“)
- **REGON (Company ID):** 388878489 · **NIP:** 6832114740 → **VAT ID pro EU:** PL6832114740
- **Režim:** EU · **Měna:** EUR · **Splatnost:** 10 dní · **Doprava:** Shipping and packing 10,00 EUR
- **Fakturované položky:** MTC díly dle ceníku (`fakturace/cenik.md`, kompletní ceník je v Google Sheetu „Product price list 2026“ `1eGUw00sqbHv-PL8OL7rcYyDPCtIjrlgqoEFxYIRU0oo`)
- **Kontakt pro faktury (Gmail):** Marcin Kmiecik, `marcin.kmiecik@mojehobby.pl`, kopie p.poko a FINEKO, předmět „Invoice“, anglicky, se Gmail podpisem
- **Faktury:** 26038 (21. 07. 2026, 206,00 EUR) · 26052 (22. 09. 2026) · 26068 (02. 12. 2026, 189,90 EUR)
- **Poznámky:** Na faktuře 26038 je VAT ID bez prefixu PL. Pro osvobození dodání do EU musí být uvedeno DIČ s kódem státu, ověřené ve VIES.

## STROZATECH s.r.o.
- **Kontakt:** Pravoslav Kyselák · tel. 737 258 723 · e-mail neúplný (začíná `kyselak`)
- **Kontakt na faktuře:** info@strozatech.cz
- **Adresa (na faktuře):** Dvořákova 588/13, Brno-město, 60200 Brno, Česká republika
- **IČO:** 27715655 · **DIČ:** CZ27715655
- **Režim:** CZ · **Splatnost:** 7 dní (dle 25043) · **Doprava:** na faktuře nebyla
- **Fakturované položky (2025, bez DPH):** Hřídel ložiska 9910003 – 550,00 Kč/ks
- **Faktury:** 25043 (10. 09. 2025, 10 ks, 5 500,00 Kč, ještě jako neplátce DPH)
- **Poznámky:** Pod položkami byla poznámka „Materiál 12 050“ (jakost oceli). Pokud ji uživatel chce i příště, patří do pole `poznamka`.

## Josef Choreň
- **Kontakt:** tel. 777 095 481 · e-mail neúplný (začíná `chory-m`)
- **Adresa:** Skršín 70, 434 01 Skršín, Česká republika
- **IČO / DIČ:** neuvedeno
- **Režim:** CZ · **Splatnost:** neznámá, výchozí 10 dní
- **Faktury:** žádné v podkladech. Uživatel je dodávat nebude, údaje si vyžádej až při první faktuře.

## VenPor s.r.o.
- **Kontakt:** tel. 724 502 382 · venpor@seznam.cz · https://venpor.cz
- **Adresa:** Na Hlavaticích 521, 583 01 Chotěboř, Česká republika
- **IČO:** 03321169 · **DIČ:** CZ03321169
- **Režim:** CZ · **Splatnost:** 30 dní · **Doprava:** na faktuře 26048 nebyla
- **Fakturované položky:** Silové sloupky PBS08012024-P002 – 60,00 Kč · OSIČKA 4022 261 45581-A – 85,00 Kč · IGBT-22022022-P010 – 41,00 Kč (za ks bez DPH)
- **Faktury:** 26048 (09. 09. 2026, 21 780,00 Kč s DPH) · 26055 (14. 10. 2026, 20 570,00 Kč s DPH) · 26062 (19. 11. 2026, 14 883,00 Kč s DPH)
- **Poznámky:** Na faktuře jsou uvedené i kontaktní údaje (e-mail a web). Zachovat.

## Attack HK s.r.o.
- **Kontakt:** e-mail neúplný (začíná `obchod`)
- **Adresa (na faktuře):** Kodymova 2539/8, Stodůlky, 158 00 Praha, Česká republika
- **IČO:** 03750566 · **DIČ:** CZ03750566
- **Režim:** CZ · **Splatnost:** 14 dní · **Doprava:** na faktuře 26007 nebyla
- **Fakturované položky:** -delší hlaveň PzIII L60 – 19,00 Kč · -kratší hlaveň PzIII L42 – 14,00 Kč · -hlaveň LT-40 – 12,00 Kč (vše za ks bez DPH)
- **Faktury:** 26007 (04. 02. 2026, 2 250 ks, 40 837,50 Kč s DPH)
- **Poznámky:** Na faktuře je „158 00 Praha“, v tabulce „Praha 5“. Na fakturu patří verze z faktury. Popisy položek začínají pomlčkou, protože jsou tak i na faktuře 26007. Pokud to byl jen podseznam pod chybějícím nadpisem, je potřeba se zeptat uživatele.

## MyJa Tech s.r.o.
- **Kontakt:** e-mail `info@myjatech.cz` (faktury posílá uživatel na tuto adresu)
- **Adresa:** Libomyšl 55, 267 23 Libomyšl, Česká republika (na faktuře 26010 je „55, Libomyšl / 26723 Libomyšl“)
- **IČO:** 02566435 · **DIČ:** CZ02566435 (potvrzeno fakturou 26010)
- **Režim:** CZ · **Splatnost:** 10 dní · **Doprava:** na faktuře 26010 nebyla
- **Fakturované položky:** Čep 8x30 – 11,00 Kč · Čep L131 – 27,00 Kč · Rolna – 24,00 Kč · Pouzdro L18 – 18,00 Kč · Pouzdro bronz 15x14x10 – 45,00 Kč (za ks bez DPH, od 2. 12. 2026 konečná cena)
- **Faktury:** 26010 (20. 02. 2026, 26 620,00 Kč s DPH) · 26054 (07. 10. 2026, 18 513,00 Kč s DPH) · 26058 (27. 10. 2026, 6 534,00 Kč s DPH) · 26071 (18. 12. 2026, 18 000,00 Kč, bez DPH)
- **Poznámky:** V tabulce je IČO „2566435“, protože tabulka zahodila úvodní nulu. Správně je 02566435.

## STRANKA s.r.o.
- **Adresa:** Tylova 1347/14, Předměstí, 412 01 Litoměřice, Česká republika
- **IČO:** 07992424 · **DIČ:** CZ07992424
- **Režim:** CZ · **Splatnost:** 10 dní · **Doprava:** Poštovné a balné 180,00 Kč bez DPH
- **Fakturované položky:** Osa L45 – 74,00 Kč · Osa L40 – 80,00 Kč · Osa L75 – 73,00 Kč · Pin mosaz – 38,00 Kč (vše za ks bez DPH)
- **Faktury:** 26046 (02. 09. 2026, 13 597,98 Kč s DPH) · 26065 (26. 11. 2026, 4 598,00 Kč s DPH)
- **Kontakt:** e-mail `info@spaudio.cz` (na něj uživatel poslal fakturu 26046)
- **Poznámky:** V tabulce zákazníků chybí.

## H.G. Hannant Ltd
- **Adresa:** Unit 35, Harbour Road, Oulton Road, Lowestoft, Suffolk, NR32 3LZ, United Kingdom
- **Company ID (dle faktury):** 104980771000 · **VAT ID:** GB104980771
- **Režim:** EXPORT · **Měna:** EUR · **Splatnost:** 14 dní · **Doprava:** Shipping and packing 15,00 EUR
- **Fakturované položky:** MTC díly dle ceníku (`fakturace/cenik.md`, kompletní ceník je v Google Sheetu „Product price list 2026“ `1eGUw00sqbHv-PL8OL7rcYyDPCtIjrlgqoEFxYIRU0oo`)
- **Kontakt pro faktury (Gmail):** Marcin Kmiecik, `marcin.kmiecik@mojehobby.pl`, kopie p.poko a FINEKO, předmět „Invoice“, anglicky, se Gmail podpisem
- **Faktury:** 26042 (18. 08. 2026, 676,00 EUR)
- **Poznámky:** V tabulce zákazníků chybí. „Company ID“ 104980771000 je jen VAT ID s koncovkou 000, ne číslo z Companies House (to má 8 znaků). Ověřit.

## WOOD Retail Investments a.s.
- **Adresa:** Jihlavská 1558/21, Michle, 140 00 Praha, Česká republika
- **IČO:** 17818834 · **DIČ:** CZ17818834
- **Režim:** CZ (neplátce) · **Splatnost:** 14 dní (dříve 7–14 dní) · bez e-mailového konceptu
- **Fakturované položky:** Zprostředkování obchodu a služeb (55 %) a Poradenská a konzultační činnost (45 %), vždy 1 ks, celková částka od uživatele
- **Faktury:** 2025001–2025010 (FakturaOnline, Drive) · 26073 (28. 12. 2026, 260 000,00 Kč, 143 000 + 117 000)
