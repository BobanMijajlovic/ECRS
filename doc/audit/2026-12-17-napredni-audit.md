# Napredni ESIR: šta imamo, šta nemamo, šta treba uraditi (stanje 2026-12-17, dopunjeno 2026-12-21)

Sastavljeno 2026-12-17 iz svih ADR-ova (0001–0038), `doc/PLANNING.md`, ranijih provera (12-10,
12-12, 12-15, 12-17 PFR), `doc/fiscalization-serbia/*`, `doc/sekcije/*`, `doc/testovi/*`,
`doc/issues/*`, memorije i pregleda svih 200 tabli na 10 strana canvasa „ECRS · Mali 1024×768
(15″)" (agent `ecrs-screens`, verzija canvasa 1797524768-3d83, ništa nije menjano). Pravila klase:
`answers/esir-napredni-class-requirements.md`. Oznake: N-xx iz 12-15 (nove N-17…), G-xx iz
12-10, F-xx iz 12-17, K-xx kontradikcije (§2), E-xx ekrani (§3).

**Zaključak u tri reda.** Sve vrste računa, plaćanja, reference, žurnal, artikli, PFR i Obuka
su odlučeni i nacrtani. Za upitnik Napredni fali šest stvari koje nemaju ni odluku ni ADR ni
tablu: ograničenje plaćanja, reklamno polje u jezgru, elektronski račun, Prvi start, promena
cene, Podešavanja → Kasa; uz to uzorci (8/15) i četiri dokumenta za prijavu. Od 12-15 ništa od
toga nije pomereno; zatvoreni su Obuka, opciono polje, PIN kartice i PFR greške.

## 0. Stanje 2026-12-21: šta se promenilo od 17.12. i šta ostaje

Ponovo pročitano 2026-12-21: svi ADR-ovi (0001–0038, sa amandmanima 12-17…12-21), PLANNING
(50 stavki), četiri ranija audita, `answers/esir-napredni-class-requirements.md` (upitnik
§7.4.2, 1–17), PURS-QUESTIONS (38), SANDBOX-TESTS, sekcije, issue-i; platno na verziji
`1797888166-50ab` (220 tabli, 11 strana) proverio agent `ecrs-screens` (samo čitanje).

**Rešeno od 17.12.**
- r. 31 (prodaja pre našeg L-PFR): ESIR se prodaje i sam (ADR-0018 amandman, ADR-0020).
- Licenca: ceo model odlučen 12-20/21 (server po PIB-u, ključ po uređaju, trial, 14 dana,
  rotirajući token); tab Ažuriranja isti za oba dela (ADR-0015 amandman).
- Prvi start, redosled **delimično** odlučen (ADR-0018 „Without a license"): Firma (PIB,
  naziv, adresa, naziv kase) → PFR veza → Licenca (UNESI KLJUČ / ZATRAŽI KLJUČ); obuka kreće
  pri prvom PFR-u (ADR-0038). Nije odlučeno: Menadžerov PIN (ADR-0023: 1111?) i režim
  plaćanja (r. 6) u tom nizu; table i dalje nema.
- Obuka: bez trake preko vrha; natpis u zaglavlju Prodaje, ljubičasti čip `OBUKA` iznad
  naslova na ostalim ekranima (ADR-0038 amandman 12-17); platno to crta, pa su E-02 i K-21
  zatvoreni (samo naslov `S9-Racuni-ObukaUToku` još kaže „traka").
- Prodaja: ikona PFR-a u tri boje, podnožje dijaloga stanja sa OTVORI L-PFR, tuđi L-PFR
  jedan red (F-04, F-05 sprovedeni na platnu).

**Nije pomereno od 17.12.:** šest P0 stvari bez ADR-a i table ostaje pet (r. 6, 8, 14, 16,
23/24), uzorci 8/15, četiri dokumenta, sandbox 0 testova; 13 od 14 odluka iz §4 čeka.

**Dve rupe koje ni jedan audit nije imao** (dodate kao r. 39 i 40):
- deklaracije u upitniku (vrsta ESIR-a, instalacija, OS, test komplet, širine štampe,
  štampači, dostava) nigde nisu popisane;
- upitnik 9 traži da zabranjene funkcije budu **opisane u korisničkom uputstvu sa
  referencom**; to je obaveza na dokument, ne na kod.

**Platno od 17.12. (agent, samo čitanje):** 20 novih tabli: strana L-PFR Monitor (11 tabli:
Radi, Upozorenje, Kartica 2110, PIN, Iščitavanje na USB, licenca ×4, Ažuriranje), licenca u
Podešavanjima (Probna, Suspendovana, Kopija, BezVeze, Nije, KljučIskorišćen), V-PFR greške
(VNeOdgovara, VKod 503; zatvara deo F-01), Prodaja StatusTuđi i LicencaKasni. Od E-01…E-21
ispravljen je samo E-02; E-11 i E-16 delimično (Izveštaji iz menija vode na Finansijski,
mrtvi linkovi ostaju). Redovi 35–37 stoje; naslov `S9-Racuni-Obuka` ispravljen. Prvi start
ima jednu tablu (`S9-PFR-Prvi`) i jednu za ključ (`S9-Podesavanja-LicencaNije`), nepovezane
u tok.

## 1. Jedna tabela: zahtev → imamo → nema → uraditi

Prioritet: **P0** bez toga prijava za Napredni ne može da se popuni; **P1** pre tehničkog
pregleda; **P2** red u dokumentaciji i na canvasu.

| # | Zahtev / oblast | Imamo | Nema | Uraditi | Pr. |
|---|---|---|---|---|---|
| 1 | **Vrste računa, svih 10** (ПП/ПР, АП/АР, КП/КР, РП/РР, ОП/ОР) | ADR-0021/0025, 0029, 0033, 0032, 0038; svaka vrsta ima kontrolu na canvasu (Vrsta računa, KOPIJA, OTKAŽI, Obuka traka) | ОП/ОР bez scenarija i uzorka; РП nema Kopiju (samo ŠTAMPAJ PONOVO, ne traži se) | ništa za dizajn; uzorci u r. 21 | — |
| 2 | **Referentni broj** (ПР, КП/КР, lanac avansa, ПП po РП/АП) | ADR-0025/0029/0032/0033; Nađi račun, Poziva se na, Veze u Dokumentima | ručni unos PFR broja i vremena za račun koji nije u žurnalu (E-07) | ništa: opseg jedne kase (12-14, PLANNING 36); upisati u Nađi račun poruku „samo računi ove kase" | — |
| 3 | **ИД купца** (19 šifara) | ADR-0021/0025; jedan obrazac za Račun, Avans, Predračun, Refundaciju | — | — | — |
| 4 | **Опционо поље купца** (20, 21, 30–33, 50, 60) | ADR-0021 (12-15); table Naplata-OpcionoPolje, AvansPodaci, Predračun-Podaci | ni jedna tabla refundacije ga ne pokazuje (kôd dozvoljava); 0/15 uzoraka ga nosi | tabla Refundacija-Isplata sa opcionim poljem; uzorci (r. 21) | P1 |
| 5 | **Načini plaćanja 0–6** | ADR-0021: Gotovina, Kartica + OSTALO (Instant, Ček, Prenos, Vaučer, Drugo), Korp. kartica, Bez naknade | naziv „Platna kartica" (Naplata) vs „Kartica" (Dokumenti, izveštaji); Finansijski „Ostalo" krije pet tipova | ujednačiti naziv; Finansijski po svih 7 tipova | P2 |
| 6 | **Režim ograničenja plaćanja** (Kartica, Ček, Instant → gotovina; obavezan za ugostiteljstvo i pekare, Pravilnik čl. 6 st. 2 od 57/22; jedna instalacija = jedan režim) | odluka A1 (12-21), `answers/payment-restriction-cash-only-regime.md` | ADR, podešavanje, tabla, uputstvo (N-02, E-03) | novi ADR „Podešavanja → Kasa": prekidač **Samo gotovina**, menadžer; Naplata krije tri tastera, OSTALO nudi Prenos, Vaučer, Drugo; biranje i pri Prvom startu (odluka 2 od 12-10) | **P0** |
| 7 | **Nikad račun bez PFR-a; autentikacija** | ADR-0011, ADR-0026 pr. 10, slanje.md S-01…S-11 | — | — | — |
| 8 | **Račun elektronski i štampan** (10 П10, 16 П12; dostava papir/e-pošta/SMS) | štampa ADR-0008/0020; e-mail samo za „Obaveštenje kupcu" | e-forma nije odlučena ni nacrtana (N-05, E-08); Uređaji kaže „PDF, e-mail stižu kasnije (PLANNING 27)"; posle izdavanja nema ekrana sa PFR brojem i QR-om | odluka 7 od 12-15: v1 = ekran posle izdavanja sa PFR brojem i QR/hiperlinkom + „Pošalji mejlom" (`verificationUrl`); ADR (0020 ili novi); table Prodaja-RačunIzdat, Uređaji → dostava | **P0** |
| 9 | **QR 40–50 mm, tačno od PFR-a** (zakon 80/2026: zabrana za QR koji nije iz sistema) | ADR-0008 štampa `verificationUrl`; stampa.md korak 5 | pravilo „bajt za bajt, nikad naš sadržaj" nije upisano (N-15) | jedna rečenica u ADR-0008 i 0020 | P1 |
| 10 | **GTIN** | ADR-0013 (šalje se samo važeći GTIN, nikad 20–29) | — | — | — |
| 11 | **Elektronski žurnal, pretraživ, 30 dana** | ADR-0033 Dokumenti, ADR-0011; periodi do „Godina", jedno polje pretrage, QR | filteri po kasiru, tipu plaćanja, iznosu, slobodan Od–do (E-09): vodič ih **ne traži**; odluka ADR-0033 „bez Od–do" | ništa | — |
| 12 | **Artikli: dodavanje, konfigurisanje, naziv/GTIN, uvoz i izvoz** (П6) | ADR-0034/0035/0036; table Artikal, Uvoz ×4, Vaga | obrazac artikla ima fiksnu listu Ђ, Е, Г, А (E-06), ADR-0012 kaže samo od PFR-a | napomena na tabli da je lista iz `/status`; ostaje mock | P2 |
| 13 | **Količina; zaokruživanje 2 dec.** | ADR-0012/0013 | — | — | — |
| 14 | **Promena cene pri prodaji** (11 П3, obavezno Napredni) | S9-Izmena ima polje Cena i popust; `10: Аванс` promenljiva cena (ADR-0029) | nijedan ADR ne kaže gde i ko sme (N-13); PLANNING 29b „u sekciji Račun"; ADR-0020 „dozvola po kasiru" vs ADR-0023 „nivoi samo u Kasirima" (K-16); ADR-0012 l.32 citira §11 П1 umesto П3 (K-05) | odluka: dodir na stavku → Cena, svi kasiri; upisati u ADR-0021 (Prodaja) i ADR-0012; ispraviti П3 | **P0** |
| 15 | **Poreske stope samo od PFR-a; prikaz na zahtev** (12 П4) | ADR-0012; „Tax rates" u spisku ekrana ADR-0020 | tabla i put do nje (N-08, E-06) | dijalog iz statusne ikone ili Podešavanja → Fiskalni procesor: `currentTaxRates` + važi od, samo čitanje | P1 |
| 16 | **Reklamno polje ispod КРАЈ** (16 П14, obavezno Napredni) | jezgro već štampa ispod КРАЈ: blok avansa (ADR-0029), Важи до/Уплата (ADR-0032), popust (ADR-0012) | ADR-0020 daje `receipt.footer` ESIR Plus-u, a ADR-0019 kaže jezgro ne zavisi od Plus-a (N-04, K-07); popis svega ispod КРАЈ nije napravljen (PLANNING 40); ADR-0029 blok još nosi `Аванс бр.: K1-12` (K-04) | ADR-0020: footer = podešavanje jezgra (Podešavanja → Firma), prazno podrazumevano (odluka 6 od 12-15); jedna tabela „šta jezgro štampa ispod КРАЈ" u ADR-0020; izbaciti K1 | **P0** |
| 17 | **Izgled računa П1–П13** (journal PFR-a nepromenjen) | ADR-0020, stampa.md korak 2→3 | — | — | — |
| 18 | **Identifikacija ESIR-a** (proizvođač, serijski broj, verzija) | tabla O programu: Proizvođač, ESIR broj, jezgro + SHA, aplikacija, L-PFR, serijski, podrška | vrednosti su placeholderi („XXXX/1.0.3"); kako se gradi `invoiceNumber` nigde nije napisano (N-14); serijski `ECRS-K1-000231` nosi „K1" (E-13; da li je to sopstveni brojač?) | ADR-0011/0020: `invoiceNumber` = `<ИБ>/<verzija jezgra>`, pre odobrenja ono što PURS traži; odluka o formatu serijskog broja | P1 |
| 19 | **Wi‑Fi / mreža ka PFR-u** (HTTP L-PFR, HTTPS V-PFR) | ADR-0011 URL podesiv, L-PFR adresa dijalog; V-PFR ~25 tabli | mrežna podešavanja ESIR-a (E-05): nisu potrebna, mreža je OS-a | ništa; u konfiguraciono uputstvo upisati „mreža OS-a" | — |
| 20 | **PFR status, greške, ишчитавање** | ADR-0011 (F-02, F-05…F-08), 0028, 0037; Stanje sistema; table za 1300, 1500, 2100, 2110, 2210, 2220, 2230, 2400, 2809 | ишчитавање samo kao tekst (E-10); ikona ne pokazuje karticu (N-09); dva stila kodova: `PFR_SIGN_FAILED` vs numerički (E-14); F-01 tabela V-PFR grešaka čeka potvrdu; PLANNING 50 interval `/status` | dopuniti Stanje sistema (kartica, ишчитавање, 0220); jedan stil koda iza Detalji; potvrditi F-01; upisati interval iz `esir-lpfr-status-polling.md` u ADR-0011 | P1 |
| 21 | **Uzorci računa, 15** (10 sa ИД + опционо поље, 5 bez) | 8/15 sa zahtevom iz `doc/testovi/` (ПП, ПР, КР, АП, АР, РП, РР, ПП po avansu) | 7 bez zahteva; 0 sa `buyerCostCenterId`; ОП/ОР zahtevaju kasu u obuci, a obuka po ADR-0038 traje 3 dana od prvog PFR-a i ne može ponovo (N-07, N-17); S15 (QR i brojač na ОП) nepoznato; ЕСИР број na svima (r. 18) | kad korisnik zatraži: scenariji КП, ОП, ОР i varijante sa opcionim poljem; odluka kako se Obuka pravi za uzorke pre odobrenja | **P0** |
| 22 | **Obuka** (ADR-0038) | režim kase, auto-start, 3 dana, ZAVRŠI OBUKU, ОП/ОР, ljubičasta traka, tab Obuka | ~~E-02~~ zatvoren 12-21 (natpis u zaglavlju Prodaje, čip OBUKA na ostalim ekranima, ADR-0038 amandman); ADR-0032 i racuni.md §13 još kažu „Obuka ostavljena" (K-15); naslov `S9-Racuni-ObukaUToku` još kaže „traka" | ispraviti K-15 i naslov table | P2 |
| 23 | **Prvi start** | ADR-0018 (PIB + kod), ADR-0011 (tab Fiskalni procesor), ADR-0038 (obuka pri prvom PFR-u), ADR-0023 (Menadžer 1111) | 12-21: ADR-0018 daje prva tri koraka (Firma → PFR veza → Licenca: UNESI/ZATRAŽI KLJUČ), ADR-0038 start obuke; PIN Menadžera i režim plaćanja nisu u nizu; na platnu dve nepovezane table (`S9-PFR-Prvi`, `S9-Podesavanja-LicencaNije`), nema toka (N-06, K-06) | ADR „Prvi start" (ili amandman ADR-0020): Firma → PFR → Licenca → obuka kreće → PIN Menadžera → režim plaćanja → probna štampa; table; osnova instalacionog uputstva | **P0** |
| 24 | **Podešavanja → Kasa** | tabovi Firma, Licenca, Fiskalni procesor, L-PFR, Obuka, Uređaji, Ažuriranja, O programu | tab Kasa ne postoji (N-12): ograničenje plaćanja (r. 6), dostava (r. 8), podešavanje Povraćaj iz ADR-0030, PIN za izuzetke (E-04: Prodaja ga traži, nijedna tabla ga ne postavlja) | isti ADR kao r. 6; tabla Kasa | **P0** |
| 25 | **Povraćaj: gde i ko** | ADR-0025 (12-14): Refundacija računa na Prodaji iz Vrsta računa; svaki kasir sme; novac vraća istim putem (ADR-0030) | ADR-0033 i racuni.md kažu „Povraćaj je deo Računa" (K-02); dozvola za povraćaj (K-03, rešeno 12-17); Dokumenti i dalje imaju dugme POVRAĆAJ uz Prodaja → Refundacija; pregled dnevnika izuzetaka (E-12) ne postoji | ispraviti 0033, 0029, racuni.md; odlučiti da li POVRAĆAJ u Dokumentima ostaje kao prečica; dnevnik izuzetaka = web (back office) | P1 |
| 26 | **Avansi** (ADR-0029) | lanac, Avansi meni, Vrsta računa, refundacija, poništavanje, Kartica avansa | ponuda „Zatvori na L-PFR?" (l.759) posle F-03 (K-08); Main i PC-NovaUplata vode na nepostojeću `S9-Racuni-AvansiAP` (E-11); beleška `avans` na canvasu nabraja Pozovi/Otkaži avans koji ne postoje (E-15) | obrisati K-08; popraviti linkove; obrisati belešku | P2 |
| 27 | **Predračun** (ADR-0032) | zatvoreno 12-15, 7 issue-a | posledice ADR-0032 još pominju tekst na dnu, telefon i e-mail (K-14) | ispraviti | P2 |
| 28 | **Izveštaji** (ADR-0024) | Finansijski, Presek stanja; Rad kasira i Artikli kao web skice | tab trake se razlikuju (2/2/3/4 taba), Artikli i Rad kasira nedostižni iz Finansijski (E-16); Main „Izveštaji" je `href="#"` (E-17); beleška `rep_zakljucak` i fajlovi `S9-Zakljucak` još kažu „Zaključak dana" | jedna traka Finansijski · Presek; obe web skice označiti „web"; link iz Prodaje; preimenovati belešku | P2 |
| 29 | **Klasa kao prekidač** | — | ADR-0029 i 0032 kriju Avans „na kasama bez klase Napredni"; ADR-0018: plan ne gasi funkciju klase (K-17, N-18) | odluka: samo Napredni, bez prekidača; izbaciti rečenice | P1 |
| 30 | **Štampač posle potpisa** | ADR-0020: štampač nikad ne blokira, e-račun umesto papira, kopija kroz PFR | PLANNING 25 traži proveru pre potpisa (K-09 → odluka 9 od 12-15) | preporuka: ADR-0020 ostaje, PLANNING 25 zatvoriti | P1 |
| 31 | **Prodaja pre našeg L-PFR** | ADR-0015/0018: prvo ESIR sa tuđim L-PFR i V-PFR; F-04 računa na tuđi L-PFR | ADR-0020: „nikad bez našeg L-PFR" (K-13); **odlučeno 2026-12-21: ESIR se prodaje i sam** (ADR-0018 amandman, ADR-0020 ispravljen) | rešeno | ~~P0~~ |
| 32 | **Dokumentacija za prijavu** (opis proizvoda, korisničko, instalaciono, konfiguraciono uputstvo, srpski) | sekcije Artikli, Kasiri, Klijenti, Avansi (objavljene) | Računi neobjavljen, ~40 izmena 12-13…12-17 nezapisanih, naziv Dokumenti nesproveden; nema sekcija Prodaja/Naplata, Predračun, PFR/Podešavanja, Obuka, Izveštaji; nijedan od četiri dokumenta (G-06, N-16) | zatvoriti sekcije → korisničko uputstvo; instalaciono iz r. 23, konfiguraciono iz ADR-0011/0035; tabela zahtev → poglavlje | **P0** |
| 33 | **Pravna i tehnička osnova** | ADR-0017 plan sandboxa; PURS-QUESTIONS 37 pitanja; SANDBOX-TESTS 39 testova | kod (G-01), pravno lice (G-02), pristup sandboxu (G-08): 0 testova urađeno; F-12 Pravilnik o dostavljanju podataka nije u izvorima | registracija, pravno lice, nabaviti pravilnik | **P0** |
| 34 | **Issue-i i statusi** | issue-i Artikli (7), Klijenti (6), Predračun (7); ADR 0034–0038 Accepted | bez issue-a: jezgro PFR-a, lanac avansa, Dokumenti, Prodaja/Naplata, Obuka, Podešavanja; ADR 0003, 0004, 0010, 0015–0033 `Proposed` iako sprovedeni (G-24) | issue-i po redosledu 12-10 §6; prihvatiti ADR-ove | P2 |
| 35 | **Canvas: mrtvi linkovi i meniji** | 200 tabli, 10 strana, PC-Obrada na svakoj štampi (pr. 26 ✓) | PC-Racuni „Kartica" → `PC-Kartica.dc.html` ne postoji; Main bez stavke Kasiri; Main ima bočni meni na Prodaji (pr. 18 kaže nema); meniji različitih širina i natpisa (E-11, E-18) | popraviti linkove; ujednačiti meni; odlučiti meni na Prodaji | P2 |
| 36 | **Canvas: pravila ecrs-screens** | — | pr. 2: `Prijava:52` Odjava 44 px; pr. 3: natpisi menija 12 px u 12 komponenti; pr. 15: mala slova na dugmadima (`PC-Podesavanja:151-152`, `PC-BrziIzbor:71,327`, `PC-Artikli:551`, `PC-Izvestaj:74`, `Prijava:54`, Main 401, 901, 1196, 1219, 1280, 1281, 1531); pr. 20: native `<select>` `PC-BrziIzbor:252`, `PC-IzvArtikli:106`; pr. 23: senke Main 116, 431, 631, 687, `PC-Artikal:182`, `PC-Avans:144`, hover 0.97; pr. 17: crvena `#B42318` umesto `#B91C1C` u 7 komponenti, `#B45309` pored `#A16207` | jedan zadatak agentu ecrs-screens (bez promene izgleda) | P2 |
| 37 | **Canvas: mock datumi i naslovi** | — | „danas" 05.12 / 03.12 / 17.12 na različitim tablama; `S9-Racuni-Obuka` fajl kaže ADR-0033, canvas ADR-0038; Main i Prijava na Komponente su 1366×768 „Srednji" (izvor, renderuje se sm) | ujednačiti datum; ispraviti naslov | P2 |
| 38 | **Dokumentacija: zaostali tekst** | — | ADR-0031 „tri rasporeda" (K-01), central-adr isto; ADR-0026 pr. 4 „parkiran račun", ADR-0021 „Parkiraj", „prekidač Račun/Avans" (K-10); ADR-0025/0029 „native dropdown" (K-11); ADR-0028 „izgubljena kartica" (F-09 odbijen, K-12); ADR-0022 pločice samo u back officeu vs tabla BrziIzbor i ADR-0020 (K-18); ADR-0007 refundacija sa drugog uređaja (K-19); propisi.md bez РР/ОП/ОР; slanje.md i ADR-0011 l.77 „ОП pro forma"; README vodi na stari canvas | **Urađeno 2026-12-21 (Z1)**: sve osim K-18 (odluka 9); slanje.md ОП/ОР + РП/РР, propisi.md redovi РР/ОП/ОР, README na novi canvas; naslovi tabli Obuke ispravljeni (canvas `1797889016-98aa`) | ~~P2~~ |
| 39 | **Deklaracije u upitniku** (3 vrsta ESIR-a, 4 instalacija, 7 OS, 8 test komplet, 13 širine štampe, 14 štampači, 15 dostava) | ADR-0003/0004 (Tauri desktop, Android), ADR-0008 (termalni 58/80, A4, QR), ADR-0020 (papir + e-forma), ADR-0031 (15″ 1024×768) | nigde nisu popisane kao odgovori na upitnik; OS za prvu prijavu nije odlučen (odluka 4 od 12-10: Windows? Linux? Android?); test komplet (uređaj, kablovi, papir) nije izabran | jedna tabela „upitnik → naš odgovor" u opisu proizvoda (r. 32); odluka o OS-ovima i test uređaju | **P0** |
| 40 | **Zabranjene funkcije u korisničkom uputstvu** (upitnik 9: bez računa bez PFR-a, ništa se ne menja ni izostavlja iz PFR polja ni zaglavlja; mora biti **opisano u uputstvu sa referencom**) | pravila u ADR-0011 i pfr-audit tabela „Zaštita" | poglavlje uputstva ne postoji (r. 32) | poglavlje „Šta kasa nikad ne radi" u korisničkom uputstvu, sa pozivom na uputstvo v1.17 §7.4.2 t. 9 | P1 |

## 2. Kontradikcije (upozorenja)

| # | Dokument A | Dokument B | Važi / predlog |
|---|---|---|---|
| K-01 | ADR-0031 naslov i odluka: tri rasporeda, četiri rezolucije; `central-adr.md` red Screen sizes | memorija 12-09, skill pr. 1: samo 15″ 1024×768 | **Rešeno 2026-12-21** (Z1): ADR-0031 amandman, central-adr, README |
| K-02 | ADR-0033 „POVRAĆAJ otvara Povraćaj, deo Računa"; `sekcije/racuni.md` §7–9 | ADR-0025 (12-14): Refundacija računa na Prodaji | ADR-0025; ispraviti 0033, racuni.md, central-adr |
| K-03 | ADR-0029 l.632 „treba dozvola za povraćaj"; racuni.md §1, §9 menadžerov PIN | ADR-0020/0025 (12-14): svaki kasir sme; ADR-0029 tabela uloga isto | **Rešeno 2026-12-17** (korisnik potvrdio): ispravljeni ADR-0029, racuni.md, racuni.sr.md |
| K-04 | ADR-0029 blok ispod КРАЈ `Аванс бр.: K1-12`; problem „Avans K1-12" | odluka 12-14: bez sopstvenih brojeva | **Rešeno 2026-12-21** (Z1): ADR-0029 blok bez `Аванс бр.` |
| K-05 | ADR-0012 l.32: promena cene „§11 П1" | vodič: П3 | **Rešeno 2026-12-21** (Z1): ADR-0012 П3 |
| K-06 | ADR-0011: prvi start = tab Fiskalni procesor; ADR-0020/0018: PIB + kod; ADR-0038: obuka pri prvom PFR-u | — | jedan ADR „Prvi start" |
| K-07 | ADR-0020: `receipt.footer` iz ESIR Plus-a | ADR-0019: jezgro ne zavisi od Plus-a; П14 obavezno; 0029/0032/0012 štampaju iz jezgra | footer u jezgru |
| K-08 | ADR-0011 red `pfr_events` „kasir je prihvatio ponudu"; ADR-0029 l.759 „Zatvori na L-PFR?" | F-03 (12-17): nema ponude | **Rešeno 2026-12-21** (Z1): ADR-0011 red `pfr_events`, ADR-0029 l.759, ADR-0020 red uloga |
| K-09 | ADR-0020: štampač nikad ne blokira | PLANNING 25: provera štampača pre potpisa | odluka 9 od 12-15 |
| K-10 | ADR-0026 pr. 4 „parkiran račun"; ADR-0021 kontekst „Parkiraj", „prekidač Račun/Avans", Srednji; memorija retail-first | Parkiraj uklonjen 12-14; lista Vrsta računa 12-15 | **Rešeno 2026-12-21** (Z1): ADR-0021 napomena (Parkiraj, Vrsta računa) |
| K-11 | ADR-0025, ADR-0029 l.697: tip dokumenta „native dropdown" | ADR-0031 pr. 20 | **Rešeno 2026-12-21** (Z1): ADR-0025, ADR-0029: sopstveni dropdown |
| K-12 | ADR-0028: pomoć „izgubljena kartica" | F-09 odbijen 12-17 | **Rešeno 2026-12-21** (Z1): ADR-0028 tekst precrtan (F-09) |
| K-13 | ADR-0020: ESIR nikad bez našeg L-PFR | ADR-0015 redosled, ADR-0018 licenca, F-04 | odluka 1 od 12-10 |
| K-14 | ADR-0032 posledice: tekst na dnu, telefon, e-mail u Podešavanjima | odluka 12-15: samo Важи до, Уплата/Позив, Напомена | **Rešeno 2026-12-21** (Z1): ADR-0032 l.131, l.287 |
| K-15 | ADR-0032 „Obuka ostavljena"; racuni.md §13 | ADR-0038 | **Rešeno 2026-12-21** (Z1): ADR-0032 l.89, racuni.md i .sr.md tabela otvorenog |
| K-16 | ADR-0020: promena cene po dozvoli kasira | 12-10 (ADR-0023): nivoi samo u Kasirima | **Rešeno 2026-12-22** (A5): svaki kasir, ADR-0020 ispravljen |
| K-17 | ADR-0029/0032: Avans skriven bez klase Napredni | ADR-0018: plan ne gasi funkciju klase; cilj samo Napredni | **Rešeno 2026-12-21** (odluka A8, korisnik): klasa je svojstvo ESIR-a, ne kase; rečenice izbačene |
| K-18 | ADR-0022: pločice samo u back officeu | ADR-0020 Podešavanja → Artikli; tabla BrziIzbor | odluka |
| K-19 | ADR-0007: refundacija sa drugog uređaja preko API-ja | opseg jedne kase 12-14 | **Rešeno 2026-12-21** (Z1): ADR-0007 red označen „kasnije" |
| K-20 | memorija cashier-login: „Zaključi dan odjavljuje kasira" | Zaključi dan izbačen 12-11 | **Rešeno 2026-12-21** (Z1): memorija ispravljena |
| K-21 | naslovi tabli: traka OBUKA na Dokumentima i Podešavanjima | komponente je ne crtaju | **Rešeno 2026-12-21**: čip OBUKA nacrtan (ADR-0038 amandman); naslovi tabli ispravljeni 12-21, canvas `1797889016-98aa` |
| K-22 | pr. 18: Prodaja nema bočni meni | Main ga ima | odluka |

## 3. Ekrani: nalazi agenta (pregled bez izmena)

Detalji po tabli: `2026-12-17-ui-review.md` (privremeno). Ponovo provereno 2026-12-21 na verziji `1797888166-50ab`: sve osim E-02 stoji (§0).
Nije pregledano: 176 od 180 `S9-*` omotača (stanje iz naslova u canvas.json), skripte
PC-Klijenti, PC-Kasiri, PC-PodesavanjaPFR, PC-PodesavanjaLPFR, PC-BrziIzbor, Prijava; pravila
22, 24, 25; raspored i 16 px bez rendera.

| # | Nalaz | Red u §1 |
|---|---|---|
| E-01 | nijedna tabla ne pokreće Obuku, samo ZAVRŠI OBUKU: po ADR-0038 namerno, ali blokira uzorke | 21, 22 |
| E-02 | ~~traka OBUKA samo na Prodaji~~ ispravljeno 12-21: natpis u zaglavlju Prodaje, čip na ostalim | 22 |
| E-03 | nema podešavanja za isključenje Kartice, Čeka, Instanta | 6 |
| E-04 | Prodaja traži 6-cifreni PIN za izuzetke, nijedna tabla ga ne postavlja (Kasiri ima samo 4-cifreni) | 24 |
| E-05 | nema mrežnih podešavanja (nisu potrebna) | 19 |
| E-06 | poreske oznake nigde iz PFR-a; obrazac artikla ima fiksnu listu | 12, 15 |
| E-07 | nema ručnog unosa reference za račun van žurnala (opseg jedne kase) | 2 |
| E-08 | nema izbora dostave ni ekrana posle izdavanja sa PFR brojem i QR-om | 8 |
| E-09 | žurnal bez filtera po kasiru, plaćanju, iznosu, Od–do (ne traži se) | 11 |
| E-10 | ишчитавање samo kao tekst | 20 |
| E-11 | mrtvi linkovi: `PC-Kartica.dc.html`, `S9-Racuni-AvansiAP.dc.html`, Main Izveštaji `#`, Main bez Kasiri (12-21: isto, meni Izveštaji sad vodi na Finansijski) | 26, 28, 35 |
| E-12 | nema pregleda dnevnika izuzetaka povraćaja (web) | 25 |
| E-13 | serijski broj `ECRS-K1-000231`; O programu sa placeholderima | 18 |
| E-14 | dva stila kodova grešaka (`PFR_SIGN_FAILED` vs numerički) | 20 |
| E-15 | beleške na canvasu (`avans`, `rep_zakljucak`) opisuju nepostojeće akcije | 26, 28 |
| E-16 | izveštaji: četiri različite tab trake | 28 |
| E-17 | iz Prodaje se ne stiže do Izveštaja | 28 |
| E-18 | meniji različitih širina (100/64 vs 94/64), stavki (60/52 vs 56/48) i natpisa | 35 |
| E-19 | kršenja pravila 2, 3, 15, 17, 20, 23 po fajlu i liniji | 36 |
| E-20 | opciono polje kupca ni na jednoj tabli refundacije | 4 |
| E-21 | više reči za isto: „Povraćaj" (grupa, dugme), „Refundacija" (stavka, tab), „Poništavanje" | 25 |

## 4. Odluke koje čekaju korisnika (stanje 2026-12-21: 13, sa predlogom)

Odluka 1 (prodaja pre našeg L-PFR) je doneta 12-20/21. Ostale, sa predlogom da se reše u
jednom prolazu; predlog je u poslednjoj koloni.

| # | Odluka | Red | Predlog |
|---|---|---|---|
| 2 | Ograničenje plaćanja: gde se bira | 6, 24 | **Odlučeno 2026-12-21**: prekidač u Podešavanja → Kasa „Ugostiteljstvo i pekara: kartica, ček i instant kao gotovina" (Pravilnik čl. 6 st. 2 od 57/22 ga **nalaže** tim prodavcima, nije opcija za radnje bez terminala); menadžer, promena samo uz prazan račun, audit zapis, isključen podrazumevano, bez koraka pri Prvom startu; PURS pitanje 39; `answers/payment-restriction-cash-only-regime.md` |
| 3 | Reklamno polje u jezgru; šta ostaje ispod КРАЈ | 16 | **Odlučeno 2026-12-22**: podešavanje jezgra u **novom tabu Podešavanja → Račun** („Tekst ispod računa", do 5 redova, prazno podrazumevano; tu i način izdavanja iz A3 i `Podrazumevana adresa za elektronski račun`, unapred e-mail firme), ne u Firmi; ispod КРАЈ ostaju samo blok avansa, Важи до/Уплата i tekst firme; napomena o popustu (ADR-0012) se briše; tabela „ispod КРАЈ" u ADR-0020; PLANNING 40 se zatvara |
| 4 | Elektronski račun v1 | 8 | **Odlučeno 2026-12-22**: ekran **Račun izdat** posle izdavanja (PFR broj, iznos, kusur, veliki QR tačno od PFR-a), **bez mejla**; papir se u radnji uvek štampa (Pravilnik 31/21, `answers/receipt-by-email.md`). **Mejl u v1, ali samo za klijente koji to traže** (korisnik, 2026-12-22): polje E-mail i prekidač „Šalji račune mejlom" na klijentu (ADR-0021, table PC-Klijenti); kad je takav klijent na računu, kasa štampa i sama šalje, bez dugmeta; nikad svima. Samo elektronski račun u radnji **nije dozvoljen** ni uz želju kupca (Pravilnik 31/21 čl. 13, mišljenje MF jul 2024; fiscal-docs 2026-12-22); prekidač na klijentu je ujedno zapis saglasnosti kupca; PURS pitanje 40. **Druga provera 2026-12-22** (fiscal-docs, na zahtev korisnika): isto; čl. 13 st. 2 (pročišćen do 49/22) dozvoljava dostavu „електронским путем" samo **uz** štampani račun i uz saglasnost kupca; vodič v1.17 stavka 15 dopušta kanale e-pošta, SMS, aplikacije za dopisivanje; benzinske pumpe nemaju izuzetak; slanje na adresu samog obveznika nije saglasnost kupca. **Odlučeno 2026-12-22 (korisnik): elektronski je samo elektronski, ne štampa se**; važi umesto „papir se uvek štampa" i „kasa štampa i šalje" gore. Rizik je poznat (čl. 13), PURS pitanje 40 ostaje. Prekidač `Elektronski račun` uvek otvara dijalog, u njemu prekidač `Štampaj i papir` sa podrazumevanom vrednošću iz Podešavanja → Račun (korisnik, 2026-12-22); na klijentu umesto prekidača „Šalji račune mejlom" izbor **Račun kupcu**: Samo štampan (podrazumevano), Samo elektronski, Elektronski i štampan, samo uz ispravan e-mail, i Naplata ga preuzima (korisnik, 2026-12-22); bez interneta se štampa. **Odlučeno 2026-12-22 (korisnik, drugi deo):** na Naplati `Elektronski račun` sa prekidačem skroz levo u redu „Ukupno uplaćeno" kartice uplata: klijent sa `Šalji račune mejlom` → uključen sam, piše „Šalje se na ime@firma.rs" (kasir vidi pre izdavanja); inače uključivanje otvara dijalog **Elektronski račun** (polje E-mail, red „Podrazumevana adresa · info@firma.rs" iz Podešavanja → Račun, ODUSTANI/POTVRDI; adresa se upisuje na klijenta bez e-maila); jedno dugme, ŠTAMPAJ RAČUN, a sa uključenim prekidačem POŠALJI RAČUN (outbox); ekran Račun izdat kaže „Elektronski račun poslat na …". Nema izbora „papirni / digitalni" dok PURS ne odgovori na pitanje 40. v1 samo e-mail; `Mobilni`, SMS, Viber, WhatsApp: PLANNING 51 (korisnik traži procenu). ADR-0021 „Electronic receipt"; table S9-Naplata, S9-Naplata-Elektronski agentu |
| 5 | Prvi start: redosled | 23 | **Odlučeno 2026-12-22**: Firma → PFR veza → Licenca (ADR-0018) → obuka kreće sama (ADR-0038) → probna štampa → ZAVRŠI. **Bez koraka za PIN**: početni Menadžer sa PIN-om 1111 ostaje kao u ADR-0023, menadžer ga menja kad hoće, Kasiri upozoravaju. Bez koraka za režim plaćanja (A1). Svaki korak ima stanja greške (nema mreže, pogrešan ključ, PIB kartice ≠ PIB firme, PFR ne odgovara) i može da se prekine pa nastavi |
| 6 | Promena cene | 14 | **Odlučeno 2026-12-22**: dodir na stavku → Izmena stavke → Cena; **svaki kasir**, bez dozvole i PIN-a; samo za taj račun, katalog netaknut; zaključano po avansu i predračunu; upisano u ADR-0012 i ADR-0020 (red uloga), K-16 i K-05 zatvoreni |
| 7 | Štampač pre potpisa | 30 | ADR-0020 ostaje (nikad ne blokira), PLANNING 25 se zatvara |
| 8 | Uzorci Obuke pre odobrenja | 21 | skriveni prekidač samo za naš test build (nije u proizvodu), ili uzorci u prozoru od 3 dana na test kartici |
| 9 | Klasa kao prekidač | 29 | **Odlučeno 2026-12-21**: samo Napredni, bez prekidača; klasa je svojstvo ESIR-a, ne kase |
| 10 | Pločice: kasa ili web | K-18 | na kasi (tabla BrziIzbor već postoji), web kasnije |
| 11 | Bočni meni na Prodaji; POVRAĆAJ u Dokumentima | K-22, 25 | meni ostaje (pr. 18 se menja); POVRAĆAJ ostaje kao prečica na Prodaja → Refundacija |
| 12 | Serijski broj kase | 18 | bez „K1"; format odlučiti (npr. skraćeni ID uređaja), prikazan samo u O programu |
| 13 | F-12 pravilnik o dostavljanju podataka | 33 | preuzeti i pročitati pre prijave (fiscal-docs) |
| 14 | Statusi ADR-ova | 34 | prihvatiti 0003, 0004, 0010, 0015–0033 u jednom prolazu |
| 15 | **OS i test uređaj za prvu prijavu** (nova, iz r. 39) | 39 | Windows 10/11 + Android; test komplet 15″ Windows kasa sa 80 mm štampačem |

## 5. Redosled do kraja (predlog, 2026-12-21)

Sve što ne zavisi od odluka može odmah; ostalo čeka jedan prolaz odluka iz §4.

1. **Odluke §4 u jednom prolazu** (korisnik): 13 redova, svaki ima predlog.
2. **Jedan ADR „Kasa, Račun i Prvi start"** (posle odluka 5, 6): tab Podešavanja → Kasa
   (režim ugostiteljstvo i pekara, PIN za izuzetke povraćaja) i tab Podešavanja → Račun
   (tekst ispod računa, način izdavanja, dostava e-računa), koraci Prvog
   starta, promena cene na stavci; ispravke u ADR-0011/0012/0018/0020/0023/0038 kao
   amandmani.
3. **ADR-0020 amandman** (odluke 3, 4, 7, 9): footer u jezgru + tabela „ispod КРАЈ",
   ekran Račun izdat sa QR-om, štampač nikad ne blokira, bez prekidača klase; ADR-0008/0020
   rečenica o QR-u bajt za bajt (r. 9).
4. **Table** (agent ecrs-screens, posle 2 i 3): Prvi start (5–6 tabli), Podešavanja → Kasa,
   Prodaja → Račun izdat (PFR broj, QR, Pošalji mejlom), Poreske stope (dijalog), Refundacija
   → Isplata sa opcionim poljem, Stanje sistema (kartica, ишчитавање, 0220), ujednačen naziv
   Kartica, Finansijski po 7 tipova; čišćenje iz r. 35–37 (mrtvi linkovi, čip OBUKA, datumi,
   pravila 2/3/15/17/20/23).
5. **Dokumentacija u jednom prolazu** (ne čeka odluke): K-01, K-04, K-05, K-08, K-10, K-11,
   K-12, K-14, K-15, K-20 i r. 38; statusi ADR-ova (odluka 14).
6. **Sekcije** (ecrs-docs, posle 4): Računi/Dokumenti (zaostalo ~40 promena), nove sekcije
   Prodaja/Naplata, Predračun, PFR i Podešavanja, Obuka, Izveštaji → korisničko uputstvo.
7. **Četiri dokumenta za prijavu** (r. 32, 39, 40): opis proizvoda sa tabelom upitnik →
   odgovor, korisničko uputstvo (sa poglavljem zabranjenih funkcija), instalaciono (iz
   Prvog starta), konfiguraciono (ADR-0011/0035).
8. **Uzorci 15** (kad korisnik zatraži testove): scenariji КП, ОП, ОР, РП/РР sa kupcem,
   varijante sa `buyerCostCenterId`; zavisi od odluke 8 i test kartice.
9. **Van softvera** (r. 33): pravno lice, registracija dobavljača, sandbox pristup,
   39 sandbox testova, PURS pitanja 1–39, F-12 pravilnik; prečišćen Pravilnik o vrstama
   fiskalnih računa sa 50/22 i 57/22 u `sources/` (lokalna kopija je osnovni tekst 31/21).
