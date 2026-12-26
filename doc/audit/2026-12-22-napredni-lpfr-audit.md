# Napredni ESIR i L-PFR: šta imamo, šta nemamo, šta treba uraditi (stanje 2026-12-22)

Sastavljeno 2026-12-22 iz svih ADR-ova (0001–0038, sa amandmanima do 22.12.), `doc/PLANNING.md`
(51 stavka), ranijih provera (12-10, 12-15, 12-17 PFR, 12-17 Napredni sa §0 od 12-21),
`doc/fiscalization-serbia/*` (LPFR.md, FLOW.md, PURS-QUESTIONS 1–40, SANDBOX-TESTS),
`doc/testovi/*`, `doc/sekcije/*`, `doc/issues/*` i odgovora agenta `fiscal-docs` od 22.12.:
- `answers/esir-napredni-class-requirements.md` (ponovo proveren 22.12.: 17 delova upitnika i 15
  uzoraka potvrđeni, vodič v1.17 bajt za bajt isti kao na purs.gov.rs; **novo:** uslovi za skup
  uzoraka, razlozi odbijanja i ručni testovi iz PURS vodiča za testiranje ESIR-a);
- `answers/lpfr-approval-requirements.md` (**novo:** L-PFR upitnik §7.4.3 stavka po stavka,
  dokumenta, SDC Analyzer, ručni testovi L-PFR-a, registracija po Uredbi 32/21);
- `answers/pravilnik-dostavljanje-podataka.md` (**novo:** F-12 zatvoren, tekst ne traži ništa od
  ESIR-a ni L-PFR-a);
- novi izvori u `sources/web/`: `purs-help-esir-manual-testing.txt`, `purs-help-lpfr-manual-testing.txt`,
  `purs-help-sdc-analyzer.txt`, `purs-help-approval-pages.txt`, `purs-help-application-statuses.txt`,
  `pravilnik-dostavljanje-podataka-31-21-99-21.txt`, `pravilnik-interna-memorija-31-21-99-21.txt`.

Platno „ECRS · Mali 1024×768 (15″)" pregledao agent `ecrs-screens` (samo čitanje): §0 „Platno".

Oznake: redovi **r. 1–40** su iz audita 12-17 (isti brojevi); **r. 41–48** su novi redovi za
ESIR; **L-01…L-36** je L-PFR; K-xx kontradikcije (K-01…K-22 iz 12-17, nove K-23…); E-xx ekrani
(12-17, stanje po agentu); odluke A1–A5 su donete 21–22.12., D-xx čekaju.

**Zaključak u pet redova.**
1. **ESIR Napredni:** od 13 odluka iz 12-17 §4 donete su A1 (ograničenje plaćanja: prekidač u
   Podešavanja → Kasa), A2 (tekst ispod računa u Podešavanja → Račun), A3 (elektronski račun),
   A4 (Prvi start), A5 (promena cene). U ADR-ove su upisane samo A3 (ADR-0021) i A5
   (ADR-0012, ADR-0020). **Jedan ADR „Kasa, Račun i Prvi start" (Z2) i amandman ADR-0020 još ne
   postoje**, pa su r. 6, 8, 16, 23, 24 i dalje bez ADR-a.
2. **Novo iz PURS vodiča za ručno testiranje ESIR-a** (prvi put pročitan 22.12.): skup uzoraka
   ima dodatne uslove (bar jedan sa V-PFR-a, svi načini plaćanja na jednom računu, više stopa,
   GTIN, ПП sa opcionim poljem, test zaokruživanja); **opciono polje kupca na računu koji nije
   ПП je razlog odbijanja** (K-23, protivreči našem dizajnu); elektronska dostava se traži za
   **sve** vrste računa koje ESIR podržava; ЕСИР број strogo `ИБ/верзија`.
3. **L-PFR nikad nije bio audiran kao proizvod.** Dizajn (LPFR.md, ADR-0015/0016/0017) pokriva
   19 delova upitnika u načelu, ali **četiri stvari bez kojih kod ne može tačno da se napiše
   nemamo:** TaxCore strane o APDU komandama, formatu audit paketa i URL-a/QR-a nisu sačuvane
   (LPFR.md §13 od novembra); **MRC** (`ProductCode-ProductVersionCode-DeviceSerialNumber`) u
   svakom audit paketu nigde nije pomenut; **registracioni kod SDC Analyzer-a** po verziji
   proizvoda mora biti ugrađen u L-PFR; dokumentovani kapacitet offline memorije (10 П6).
4. **Dokumenta za prijavu:** ESIR četiri (opis, korisničko, instalaciono, konfiguraciono),
   L-PFR tri (opis, korisničko sa fiksnom listom tema, instalaciono); nijedno ne postoji; za oba
   na srpskom, elektronski.
5. **Van softvera** ništa nije pomereno: pravno lice (G-02), razvojni portal i sandbox (G-08),
   test kartica + dodatna za SDC Analyzer, 0 od 39 sandbox testova, PURS pitanja 1–40 neposlata.

## 0. Šta se promenilo od 21.12.

**Odlučeno 21–22.12. (iz 12-17 §4):**
- **A1** ograničenje plaćanja: prekidač „Ugostiteljstvo i pekara" u Podešavanja → Kasa, menadžer,
  samo uz prazan račun, audit zapis, bez koraka na Prvom startu; PURS pitanje 39 dodato.
- **A2** reklamno polje: podešavanje jezgra u novom tabu Podešavanja → Račun („Tekst ispod
  računa", do 5 redova, prazno); ispod КРАЈ ostaju samo blok avansa, Важи до/Уплата i tekst
  firme; napomena o popustu obrisana (ADR-0012 ✓); PLANNING 40 zatvoren.
- **A3** elektronski račun: prekidač `Elektronski račun` + `Štampaj i papir` na Naplati,
  dijalog E-mail, klijent sa `Šalji račune mejlom`, podešavanje `Uz elektronski račun štampaj i
  papir` i `Podrazumevana adresa` u Podešavanja → Račun, ekran Račun izdat; **elektronski =
  samo elektronski** (rizik čl. 13 poznat, PURS 40). Upisano u ADR-0021 ✓; PLANNING 27, 51.
- **A4** Prvi start: Firma → PFR veza → Licenca → obuka kreće sama → probna štampa → ZAVRŠI;
  bez koraka za PIN (Menadžer 1111) i bez režima plaćanja.
- **A5** promena cene: dodir na stavku → Izmena stavke → Cena, svaki kasir, samo taj račun;
  ADR-0012 i ADR-0020 ✓; K-05, K-16 zatvoreni.

**Fiscal-docs 22.12.:** F-12 zatvoren (pravilnik 31/21, 99/21 o dostavljanju podataka ne
stavlja ništa na ESIR ni dobavljača; greške i protokoli su „u tehničkom vodiču"); vodič v1.17 je
i dalje važeći; nova Uredba od 20.08.2026 samo nabraja delatnosti oslobođene fiskalizacije.

**Platno (agent ecrs-screens, samo čitanje, verzija `1797972158-623e`, 234 table, 11 strana;
menjalo se tokom pregleda).** Od `1797889016-98aa` 14 novih tabli, nijedna obrisana: Licenca
(LicencaCeka, LicencaFirmaNepotpuna, PrviStart korak 3, Monitor-LicencaCeka), Firma (FirmaIzmena,
RacunIzmena, PredracunIzmena, FirmaKasir), **Podešavanja → Račun** (RacunTab, RacunTabIzmena),
Naplata (Elektronski, Elektronski-Klijent, Oba, BezInterneta). Stanje traženih tabli:

| Tabla | Stanje |
|---|---|
| Prvi start kao tok | **delimično**: `S9-PFR-Prvi`, `S9-Podesavanja-PrviStart` (korak 3/3 Licenca); komponenta zna korake Firma → PFR → Licenca, nema table za korak 1, ni obuke, ni probne štampe |
| Podešavanja → Kasa | **ne** |
| Podešavanja → Račun | **da** (`S9-Podesavanja-RacunTab`, `…Izmena`) |
| Prodaja → Račun izdat (PFR broj, QR) | **ne**, samo toast „Račun izdat · kusur …" |
| Naplata: prekidač `Elektronski račun` + dijalog | **da** (`S9-Naplata`, `…-Elektronski`, `…-Elektronski-Klijent`, `…-Oba`, `…-BezInterneta`) |
| Poreske stope (samo čitanje, iz `/status`) | **ne** |
| Refundacija → Isplata sa opcionim poljem | **delimično**: zajednički dijalog kupca ga ima u kodu, nijedna tabla refundacije ga ne pokazuje (po K-23 to i ostaje tako) |
| Stanje sistema | **delimično**: redovi V-PFR, L-PFR, Mreža, Sinhronizacija, Licenca, Neposlati računi, Limit kartice; nema kartice, iščitavanja ni 0220 |
| Finansijski po 7 tipova | **delimično**: 5 (Gotovina, Platna kartica, Instant, Prenos, Vaučer); Ček i Drugo fale, i u Preseku |
| Promena cene na stavci | **da** (`S9-Izmena`, polje Cena) |
| Klijenti: E-mail + `Šalji račune mejlom` | **da** (`PC-Klijenti`) |
| L-PFR Monitor | 11 tabli `S9-Monitor-*`: Radi (+ nova verzija), Upozorenje, Pin, Kartica2110, Iscitavanje, Azuriranje, Licenca, LicencaIstekla, LicencaNije, LicencaKljucIskoriscen, LicencaCeka |

E-01…E-21: zatvoren samo E-02; delimično E-08 (izbor dostave postoji, ekran posle izdavanja ne),
E-10 (Monitor ima izvoz, ESIR samo tekst), E-20; sve ostalo stoji, uključujući mrtve linkove
(`PC-Kartica.dc.html`, `S9-Racuni-AvansiAP.dc.html`, Main Izveštaji `#`, Main bez Kasiri) i
placeholder-e `ECRS-K1-000231`, `XXXX/1.0.3`.

## 1. ESIR Napredni: jedna tabela (stanje 22.12.)

Prioritet: **P0** bez toga prijava ne može da se popuni; **P1** pre tehničkog pregleda; **P2**
red u dokumentaciji i na platnu. Rešeni redovi iz 12-17 su samo nabrojani na kraju tabele.

| # | Zahtev / oblast | Imamo (22.12.) | Nema | Uraditi | Pr. |
|---|---|---|---|---|---|
| 4 | **Опционо поље купца** | ADR-0021 (12-15); table Naplata-OpcionoPolje, AvansPodaci, Predračun-Podaci | vidi **K-23**: PURS vodič za testiranje kaže da je opciono polje na računu koji nije ПП razlog odbijanja (ME l.449), a kod nas ga nude Avans, Predračun i (po 12-17) Refundacija; 0/15 uzoraka ga nosi | odluka **D-16**: polje samo na ПП (Račun) dok PURS ne odgovori; `60:` mesečna ПР korporativne kartice (vodič §9.4) ostaje izuzetak; PURS pitanje 41; uzorak ПП sa opcionim poljem (r. 41) | **P0** |
| 5 | **Načini plaćanja 0–6** | ADR-0021 | naziv „Platna kartica" vs „Kartica"; Finansijski i Presek imaju 5 tipova, fale Ček i Drugo (platno 22.12.) | ujednačiti; Finansijski i Presek po 7 tipova (platno) | P2 |
| 6 | **Režim ograničenja plaćanja** (10 П7, Pravilnik čl. 6 st. 2) | odluka **A1**, `answers/payment-restriction-cash-only-regime.md`, PURS 39 | ADR, tabla Podešavanja → Kasa, varijanta Naplate, uputstvo (N-02, E-03) | ADR Z2 „Kasa, Račun i Prvi start"; table | **P0** |
| 8 | **Račun elektronski i štampan** (10 П10, 16 П12, 15) | odluka **A3** upisana u ADR-0021 „Electronic receipt" (prekidači, dijalog, klijent, outbox, PDF + link); ADR-0020 ekran Račun izdat | ADR-0020 „Devices" još kaže `electronic` samo za daljinsku trgovinu i automate i „kopija u radnji nikad umesto papira" (**K-27**); table Naplata (5) i Podešavanja → Račun postoje ✓; **Račun izdat ne postoji** (samo toast); PURS vodič traži elektronsku dostavu za **sve** vrste koje ESIR podržava (r. 43) | ADR-0020 amandman (K-27); table; r. 43 | **P0** |
| 9 | **QR 40–50 mm tačno od PFR-a** (zakon 80/2026) | ADR-0008 štampa `verificationUrl` | rečenica „bajt za bajt, nikad naš sadržaj" (N-15) | jedna rečenica u ADR-0008 i 0020 | P1 |
| 12 | **Artikli** (11 П1, П5, П6) | ADR-0034/0035/0036 | obrazac ima fiksnu listu oznaka (E-06); ADR-0012 kaže samo od PFR-a | napomena na tabli; ostaje mock | P2 |
| 15 | **Poreske stope na zahtev** (12 П4) | ADR-0012; ADR-0020 red „Tax rates"; ručni test PURS-a: stope sa 2 decimale na komandu, samo od PFR-a | tabla i put do nje (N-08, G-09) | dijalog iz statusne ikone ili Podešavanja → Fiskalni procesor: `currentTaxRates` + važi od, samo čitanje | P1 |
| 16 | **Reklamno polje ispod КРАЈ** (16 П14, obavezno Napredni) | odluka **A2**; ADR-0012 napomena o popustu obrisana ✓ | ADR-0020 i dalje daje `receipt.footer` ESIR Plus-u (**K-07** otvoren); tabela „šta jezgro štampa ispod КРАЈ" nije napravljena; tab Podešavanja → Račun **nacrtan** (`S9-Podesavanja-RacunTab`), bez ADR-a | ADR Z2 (tab Račun) + ADR-0020 amandman (footer u jezgru, tabela ispod КРАЈ) | **P0** |
| 18 | **Identifikacija ESIR-a; ЕСИР број** (10 П5/П6, 16 П5) | tabla O programu; ADR-0020: ЕСИР број = verzija jezgra | PURS vodič: ЕСИР број **strogo** `ИБ/верзија` (npr. `157/1.0`), bez ičega drugog (ME l.116, l.452) — kako se gradi `invoiceNumber` i pre odobrenja nigde nije upisano (N-14); serijski `ECRS-K1-000231` nosi „K1" (E-13) | ADR-0011/0020: `invoiceNumber` = `<ИБ>/<MAJOR.MINOR jezgra>`; pre odobrenja ИБ koji PURS dodeli pri prijavi; odluka **D-12** o serijskom broju (zajedno sa L-09) | P1 |
| 20 | **PFR status, greške, ишчитавање** | ADR-0011 (F-01…F-08 ✓), 0028, 0037; table za 1300…2809 | Stanje sistema nema red za karticu, iščitavanje ni 0220 (platno 22.12.); ишчитавање samo tekst (E-10); dva stila šifara (E-14) | dopuniti Stanje sistema; jedan stil | P1 |
| 21 | **Uzorci računa, 15** (17 П1–П15) | 8/15 vrsta ima zahtev iz `doc/testovi/` | 7 bez zahteva (КП sa kupcem, ОП ×2, ОР, РП ×2 bez JSON-a, ПП bez kupca ✓ p-01); **novi uslovi PURS-a** (r. 41); slike .jpg/.png sa PFR brojem i čitljivim QR-om, broj mora da postoji u TaxCore bazi na našem sertifikatu; ОП/ОР traže kasu u obuci (D-8) | kad korisnik zatraži testove: scenariji КП, ОП, ОР, РП/РР sa kupcem i varijante iz r. 41; odluka D-8 | **P0** |
| 22 | **Obuka** (ADR-0038) | režim kase, 3 dana, čip OBUKA (E-02 ✓) | ADR-0032 i racuni.md „Obuka ostavljena" (K-15 rešeno 12-21 ✓); naslov `S9-Racuni-ObukaUToku` | ništa osim naslova | P2 |
| 23 | **Prvi start** | odluka **A4**; ADR-0018 prva tri koraka; ADR-0038 start obuke; table `S9-PFR-Prvi`, `S9-Podesavanja-PrviStart` (korak 3/3), `S9-Podesavanja-LicencaNije`, `LicencaCeka`, `LicencaFirmaNepotpuna` | ADR Z2; korak 1 (Firma), obuka i probna štampa na platnu sa stanjima greške (nema mreže, pogrešan ključ, PIB kartice ≠ PIB firme, PFR ne odgovara); ADR-0020 „One installation" još opisuje **uparivanje i pinovanje sertifikata** koje je ukinuto 12-17 (**K-28**) | ADR Z2; ADR-0020 amandman; table; osnova instalacionog uputstva | **P0** |
| 24 | **Podešavanja → Kasa i → Račun** | odluke A1, A2, A3; tab Račun nacrtan (`S9-Podesavanja-RacunTab`, `…Izmena`) | nijedan tab nema ADR; **tab Kasa ne postoji** na platnu; PIN za izuzetke povraćaja (ADR-0030) nema gde da se podesi (E-04) | ADR Z2: Kasa (režim plaćanja, PIN za izuzetke), Račun (tekst ispod računa, `Uz elektronski račun štampaj i papir`, podrazumevana adresa); tabla Kasa | **P0** |
| 25 | **Povraćaj: gde i ko** | ADR-0025 (12-14), ADR-0030 | ADR-0033 i racuni.md „Povraćaj deo Računa" (K-02); `central-adr.md` red Refunds još kaže „samo uz dozvolu menadžera" (**K-29**); POVRAĆAJ u Dokumentima (D-11) | ispraviti 0033, racuni.md, central-adr | P1 |
| 26 | **Avansi** | ADR-0029 | mrtav link `S9-Racuni-AvansiAP` (E-11), beleška `avans` (E-15) | platno | P2 |
| 27 | **Predračun** | ADR-0032, 7 issue-a | K-14 rešeno ✓ | — | — |
| 28 | **Izveštaji** | ADR-0024, ADR-0029 „Reports and presek" (Prodaja robe odvojeno od Avansa, period Od–do) — to je PURS-ov „Извештај о евидентираном промету (пресек стања)" za Промет и Аванс sa zadatim periodom (ME l.332) ✓ | tab trake (E-16), Main „Izveštaji" `#` (E-17), beleška `rep_zakljucak` | platno; u uputstvu nazvati Finansijski i PURS-ovim imenom | P2 |
| 30 | **Štampač posle potpisa** | ADR-0020: nikad ne blokira, kopija kroz PFR | PLANNING 25 (K-09, D-7) | preporuka: ADR-0020 ostaje, PLANNING 25 zatvoriti | P1 |
| 32 | **Dokumenta za prijavu** (2 П1–П4) | sekcije Artikli, Kasiri, Klijenti, Avansi; ADR-ovi | nijedan od četiri; Računi neobjavljen (~40 izmena); nema sekcija Prodaja/Naplata, Predračun, PFR/Podešavanja, Obuka, Izveštaji; **PURS vodič daje fiksnu listu tema korisničkog uputstva** (kontakt, verzija, opis i konfiguracija, bezbednosna upozorenja uključujući „ESIR ne izdaje račun bez L-PFR/V-PFR", stope, izdavanje svih vrsta i izveštaji, periferije, greške; imenovanje kasira; promena cene) i konfiguracionog (instalacija, podešavanje, BE, parametri, veza ka PFR-u) | zatvoriti sekcije → korisničko uputstvo po PURS listi; instalaciono iz r. 23; konfiguraciono iz ADR-0011/0035; tabela zahtev → poglavlje | **P0** |
| 33 | **Pravna i tehnička osnova** | ADR-0017; PURS-QUESTIONS 40; SANDBOX-TESTS 39; koraci portala poznati (`purs-help-application-statuses.txt`: Tehnička priprema → dostavljen → pregled → odobren → Administrativna → Usklađen → **Odobren** od Tehničkog odbora; rešenje 15 dana od zahteva, trajanje tehničkog pregleda nije objavljeno) | pravno lice (G-02), portal i sandbox (G-08), 0 testova; F-12 **zatvoren** (ništa za ESIR) | registracija, pravno lice; PURS 37 (trajanje) | **P0** |
| 34 | **Issue-i i statusi ADR-ova** | issue-i Artikli, Klijenti, Predračun | ADR 0003, 0004, 0010, 0015–0033 `Proposed` (D-14) | prihvatiti u jednom prolazu | P2 |
| 35–37 | **Canvas: linkovi, pravila, datumi** | — | sve stoji 22.12. (§0): mrtvi linkovi E-11, meniji E-18, pravila E-19, placeholder-i E-13, beleške E-15, tab trake E-16, Izveštaji `#` E-17 | jedan zadatak agentu | P2 |
| 39 | **Deklaracije u upitniku** (3, 4, 7, 8, 13, 14, 15) | ADR-0003/0004/0008/0020/0031 | nisu popisane; OS i test komplet nisu odlučeni (D-15); 15 dostava: sad i „elektronski (e-pošta)" | tabela „upitnik → odgovor" u opisu proizvoda; D-15 | **P0** |
| 40 | **Zabranjene funkcije u uputstvu** (9) | pravila u ADR-0011, tabela „Zaštita" u pfr-audit | poglavlje ne postoji | poglavlje „Šta kasa nikad ne radi" sa referencom §7.4.2 t. 9 | P1 |
| **41** | **Uslovi za skup uzoraka** (PURS vodič za testiranje ESIR-a, kraj): bar jedan račun potpisan na **L-PFR-u** i bar jedan na **V-PFR-u** (podržavamo oba); ПП koji zatvara АП; АП sa ЕСИР време bar dan pre ПФР времена; artikal sa **GTIN-om**; ПП sa **opcionim poljem**; račun sa **svim načinima plaćanja**; račun sa **više poreskih oznaka**; test **zaokruživanja**; primeri sa 5 stavki, decimalnim cenama i kusurom | avansi slučaj 1–3 (ПП po АП), slučaj 8 (ЕСИР време) ✓; ADR-0027 dozvoljava sve tipove na jednom računu | ni jedan zahtev sa V-PFR-a; ni jedan sa 7 načina plaćanja; GTIN u zahtevima? (proveriti); opciono polje 0/15 | dopuniti scenarije (kad korisnik zatraži); ADR-0011 testiranje na oba PFR-a već predviđa | **P0** |
| **42** | **Razlozi odbijanja uzoraka** (isti vodič, l.449–460): opciono polje van ПП; ИД купца gde ne treba ili fali; ЕСИР број ≠ `ИБ/верзија`; „ОВО НИЈЕ ФИСКАЛНИ РАЧУН" fali ili nije duplo; КР bez linije za potpis kupca; КР koji referencira КП umesto ПР; nečitljiv QR; šifre van šifarnika | ADR-0020 (linija za potpis na КР ✓), ADR-0025 (КР → ПР ✓), propisi.md C1 | test „duplo veća slova" samo za КР (12-10) | propisi.md: pravilo za КП, РП, РР, ОП, ОР; lista razloga kao kontrolna lista pre slanja uzoraka | P1 |
| **43** | **Elektronska dostava za sve vrste računa** koje ESIR podržava, „gde štampa nije opcija" (ME l.396–405) | A3: elektronski račun na Naplati (ПП, АП?) | КП/КР, РП/РР, ПР, ОП/ОР nemaju put za slanje; Predračun ima „Pošalji mejlom" samo kao PLANNING 27 | odluka **D-19**: `Pošalji mejlom` na svakom dokumentu u Dokumentima (isti outbox, PDF žurnala + link); ADR-0021/0033 | P1 |
| **44** | **Ručni testovi PURS-a van upitnika** (ME): nema računa kad je veza ka PFR-u prekinuta, kartica izvađena ili `.pfx` nedostupan; autentikacija pri svakom startu (PIN/PAK); količina sa 3 decimale; jedinica mere u nazivu; GTIN artikal po imenu i skeniranjem; zaokruživanje; stope na komandu; ПП posle АР prihvata referencu | ADR-0011 (blokada, PIN, sertifikat pre svakog dokumenta) ✓; ADR-0012 (3 dec.) ✓; ADR-0013 (jedinica u nazivu, GTIN) ✓; ADR-0029 ✓ | nisu popisani kao scenariji | tabela „PURS test → naš scenario" u `doc/testovi/README.md` (kad korisnik zatraži) | P1 |
| **45** | **Portal i uzorci: tehnika** | — | uzorci se šalju kao slike (.jpg/.png), više po vrsti dozvoljeno; svaki broj mora da postoji u TaxCore bazi **na našem sertifikatu** → uzorci tek sa našim sandbox nalogom (ne tuđim) | u r. 33 | — |
| **46** | **Klasa i vrsta odobrenja:** Napredni, **преносиво** (jedino pod kojim se isporučuje drugima); traži instalaciono i konfiguraciono uputstvo, javni registar, obaveze nosioca (§6: usklađenost, prijava zloupotreba, povlačenje), nova prijava za svaku promenu funkcije ili izgleda (§7.9) | ADR-0015/0020 (`fiscal-impact`) | odluka „Prenosivo" nije zapisana (12-10 1 П1); obaveze nosioca nisu opisane | upisati u opis proizvoda; kratak dokument o podršci (sa L-32) | P1 |
| **47** | **ESIR ↔ L-PFR preko Wi-Fi-ja** (6 П1, obavezno): PURS testira svoj ESIR ka našem L-PFR-u i naš ESIR ka svom L-PFR-u preko mreže | ADR-0011 adresa L-PFR-a podesiva ✓ | naš L-PFR sluša samo na `127.0.0.1` (ADR-0015) → za PURS test mora da prima i sa LAN-a (**L-06**) | L-06 | P1 |
| **48** | **Kontrolna lista pre slanja prijave** (ovaj audit + 12-17): odgovori na 17 delova sa referencom na stranu uputstva, 15 uzoraka + uslovi r. 41, 4 dokumenta, test komplet, PURS pitanja odgovorena ili prihvaćen rizik | — | ne postoji | jedna strana u `doc/audit/` ili u opisu proizvoda, kad dokumenta krenu | P1 |

**Rešeno od 12-17 (ne ponavlja se):** r. 1, 2, 3, 7, 10, 11, 13, 14 (A5), 17, 19, 29 (A8/9),
31, 38; K-01, K-03, K-04, K-05, K-08, K-10, K-11, K-12, K-14, K-15, K-16, K-17, K-19, K-20, K-21.

## 2. L-PFR: upitnik §7.4.3 stavka po stavka, dokumenta, testovi, registracija

Izvor pravila: `answers/lpfr-approval-requirements.md` (G = vodič v1.17 l.1235–1637, MT = PURS vodič
za ručno testiranje L-PFR-a, SDC = strana SDC Analyzer). Naše: LPFR.md, ADR-0011, 0015, 0016,
0017, 0018, 0028, 0037. M = обавезно.

| # | Zahtev | Imamo | Nema | Uraditi | Pr. |
|---|---|---|---|---|---|
| L-01 | 1 Kontakt osoba | — | pravno lice (G-02) | isto kao ESIR r. 33 | **P0** |
| L-02 | 2 Dokumenta (M): opis; korisničko uputstvo sa karticom, konfiguracijom, **lokalnim i internet iščitavanjem**; instalaciono (može u korisničkom); MT fiksna lista tema (kontakt, opis i konfiguracija, bezbednost, sistemski i radni parametri, izdavanje svih vrsta, periferije, greške i uzrok, veza ka ESIR-u, instalacija i povezivanje BE); srpski, elektronski | LPFR.md (interni, engleski), ADR-0015 (Monitor), table L-PFR Monitor | nijedan dokument; **kapacitet offline memorije** (10 П6) nije izračunat ni upisan | tri dokumenta iz LPFR.md + Monitor tabli; L-11 | **P0** |
| L-03 | 3 Tip proizvoda | ADR-0015: softver (servis + Monitor), nije integrisan sa ESIR-om | — | deklarisati П2 softverski | — |
| L-04 | 4 Instalacija | ADR-0015/0020: MSI, `.deb`, APK, jedan instalater, javna download strana (ADR-0016) | — | П1 u prostoru + П3 samoinstalacija | — |
| L-05 | 5 Prikaz statusa, kartice i procesa (M) | ADR-0015 am. 12-17: Monitor obavezan deo proizvoda, tray ikona u tri boje, Android notifikacija, strana „L-PFR Monitor" (11 tabli) | PURS 2 (Monitor deo odobrenja?) i 38 (ESIR prikaz umesto L-PFR?) otvorena | deklarisati П2 ekran + П3 notifikacije; pitati | P1 |
| L-06 | 6 Veza ka ESIR-u: Wi-Fi, Ethernet | HTTP `/api/v3` na `127.0.0.1` (ADR-0015); LAN režim „kasnije" | PURS testira svojim ESIR-om i Postman-om **preko mreže** (MT), a ESIR upitnik 6 П1 traži Wi-Fi; localhost nije ni Wi-Fi ni Ethernet | odluka **D-17**: `/api/v3` sluša i na LAN adresi (podesivo, podrazumevano uključeno ili bar u test buildu); deklarisati П1 + П2 | **P0** |
| L-07 | 7 Operativni sistemi | Windows, Linux, Android (ADR-0015) | koji idu u prvu prijavu (D-15); dodavanje OS-a posle = nova prijava (§7.9) | odluka | **P0** |
| L-08 | 8 Stavke za ručno testiranje: uzorak, hardver i kablovi, čitač sa karticom, **aktivaciona licenca za softver** (link za preuzimanje + poglavlje uputstva) | ADR-0018: test licence su obične licence na test proizvodu bez cene; javna download strana | test uređaj nije izabran (D-15); način da PURS dobije ključ (PURS 7) | odluka D-15; test licenca za PURS opisana u uputstvu | **P0** |
| L-09 | 9 Identifikacija softverskog L-PFR-a: proizvođač, **serijski broj**, verzija softvera, lako dostupni | Monitor kartica `Verzija`; `/status` `make`, `model`, `softwareVersion` | **serijski broj L-PFR-a nije definisan** (format, ko ga daje); nije na Monitoru | serijski = `deviceSerialNumber` iz MRC-a (L-28), po instalaciji, prikazan na Monitoru; D-12 | P1 |
| L-10 | 10 П1–П5 potpis offline, BE, token sertifikatom PKI apleta, sve SUF komande (M) | LPFR.md §3–§7, ADR-0015, ADR-0017 (se-sim, suf-sim) | **TaxCore strane o APDU komandama (Sign Invoice, PKI aplet), formatu i enkripciji audit paketa i formatu URL-a/QR-a nisu sačuvane** (LPFR.md §13, ADR-0017 „Docs still to save"; fiscal-docs 22.12. potvrđuje); sve što ih dodiruje je `assumption` | zadatak fiscal-docs: sačuvati te strane u `sources/taxcore-en/`; zatim LPFR.md §4–§6 bez pretpostavki | **P0** |
| L-11 | 10 П6 dokumentacija navodi koliko računa interna memorija drži offline (M) | — | nije izmereno | izmeriti na suf-sim (bajtova po paketu × slobodan prostor), upisati u uputstvo i u `GET /mgmt/v1/audit` | P1 |
| L-12 | 10 П7, П20 računi tokom iščitavanja, ne usporava ESIR (M) | LPFR.md §4 (slanje u pozadini), ADR-0015 prioriteti (računi → audit → download) | — | — | — |
| L-13 | 10 П8–П13 PIB, JID, obveznik, prostor, adresa, opština sa kartice (M) | LPFR.md §3 k. 3 | — | — | — |
| L-14 | 10 П14 sopstveni UI: radi / ne radi (M) | Monitor traka RADI / UPOZORENJE / NE RADI | — | — | — |
| L-15 | 10 П15 memorija bez napajanja; **П18 nikad ne briše pakete bez proof of audit**; П19 proof odmah na karticu; П21 proof pre oslobađanja memorije (M); 15 П4 isto | `fiscal.db` fsync, jedna transakcija (ADR-0015); proof → End Audit APDU | **K-24**: LPFR.md §5 i ADR-0015 brišu paket **odmah na status 4** (TaxCore strana), a upitnik traži proof of audit; PURS 13 i SANDBOX 13 otvoreni | za odobrenje pratiti upitnik: brisati tek posle proof of audit (status 4 samo označava „primljen"); ispraviti LPFR.md §5, §8 i ADR-0015 „Retention"; PURS 13 ostaje | P1 |
| L-16 | 10 П16–П17 porez iz iznosa i oznaka, 4 decimale, Tax Rates Command sa važi-od (M) | LPFR.md §4, §7 (grupe, `validFrom`, viši `groupId`) | — | — | — |
| L-17 | 10 П22 zamena kartice ne prekida iščitavanje (M) | ADR-0028, ADR-0015 (više UID-ova u `fiscal.db`) | PURS 23 (token nove kartice za pakete stare) | — | — |
| L-18 | 10 П23–П24 format podataka po vodiču, komande redom (M) | LPFR.md §7 | — | — | — |
| L-19 | 11 Sat: ISO 8601, NTP bar na 48 h, dokumentovano; П1 drift ≤ 3 min/god; П2 NTP URL promenljiv; **П3 softverski L-PFR: dokumentovana alternativna kontrola** (npr. račun ne može biti stariji od prethodnog) (M) | LPFR.md §3 k. 5 (NTP, komanda 1); `fiscal.db` čuva vreme poslednjeg računa (ADR-0015) | pravilo П3 nije zapisano kao pravilo (ni u LPFR.md ni u ADR-u); Teron „15 min" nije zvanično | upisati u LPFR.md: vreme računa ≥ vreme poslednjeg računa, inače greška i ne potpisuje; NTP na startu i na 48 h; u uputstvo | P1 |
| L-20 | 12 Dnevnik grešaka: sve greške (П1), hronološki lokalno vreme (П2), lak izvoz USB/SD čitljiv (П3), ne troši memoriju računa (П5) (M); 30 dana opciono | ADR-0015 `log/` (90 dana / 50 MB, odvojen folder), Monitor `IZVEZI DNEVNIK` | format „kao u tehničkom vodiču" (П1) nigde nije nađen (fiscal-docs) | ništa do odgovora; PURS pitanje 44 | P2 |
| L-21 | 13 Iščitavanje (M): oba načina, AES-256 ključem iz vodiča, isti format, status po Get Status, SUF protokol, `{JID}\{JID}.commands`, čuva pre odgovora ESIR-u | LPFR.md §4 k. 5–6, §6, §7; ADR-0015 | — | — | — |
| L-22 | 14 Lokalno iščitavanje (M): USB/SD, `{JID}\Audit\`, ARP + paketi `{JID}-{JID}-{n}.json`, obaveštenja na početku i kraju, primena komande kraja; MT: **pokreće se samo ubacivanjem USB-a** (komanda prihvatljiva za softverski L-PFR), komande sa istog USB-a izvršavaju se **pre** iščitavanja, fajl rezultata `{JID}.results` | LPFR.md §6 (koraci, `.commands`), Monitor `IZVEZI RAČUNE` + poruke „u toku / izvezeni" (ADR-0015 am. 12-17) | **K-25**: vodič `ARP.bin` u `{JID}\Audit\` vs MT `{UID}.arp` u `{JID}\`; redosled „komande pre iščitavanja" i `{JID}.results` nisu u LPFR.md | pratiti vodič; PURS pitanje 42; dopuniti LPFR.md §6; opcija auto-start na USB (lako) | P1 |
| L-23 | 15 Internet iščitavanje (M): po vodiču, stari paketi prvo, neprekidno, do proof-a, proof ≤ svakih 5 min | LPFR.md §5 | — | — | — |
| L-24 | 16 Računi (M): prijem, validacija, porez po aktivnim stopama, 4 dec., potpis sa vremenom i PIN-om (ISO/IEC 7816-4), žurnal + URL, povratak, prikaz grešaka (1300) | LPFR.md §4, §12; Monitor reason line | formati (L-10) | — | — |
| L-25 | 17 Sertifikati i QR (M): iščitavanje svih vrsta П А К О Р, jedinstven URL, proverljiv potpis | LPFR.md §4 | format URL-a (L-10) | — | — |
| L-26 | 18 Zabranjeno: samo šifre iz šifarnika (sopstvene samo ako su u korisničkoj dokumentaciji), neaktivne stope, promena parametara protokola, PIN van RAM-a, odgovor bez BE | LPFR.md §4, §10; ADR-0037; `/mgmt/v1` na drugom portu sa tekstualnim šiframa | **`2400` za „nema licence / licenca stala"** (ADR-0018, PURS 5–6) je zvanična šifra u nezvaničnom značenju | PURS 5–6 pre prijave; do odgovora sopstvena šifra opisana u uputstvu, ili `2400` opisan u uputstvu kao dozvoljen izuzetak | P1 |
| L-27 | 19 **SDC Analyzer** (28 koraka): traži **dodatni sertifikat na pametnoj kartici** sa razvojnog portala; svaka prijava dobija **registracioni kod za tu verziju proizvoda** koji mora biti **ugrađen u L-PFR**, uz naziv proizvoda i verziju softwarea (verzija mora biti ista kao u prijavi, inače se rezultati ne vide); Get Status prvi | ADR-0017 faza C „SDC-Analyzer passes" | registracioni kod, naziv proizvoda: nigde; dodatna kartica nije ni u planu nabavke | ADR-0017 amandman: gde L-PFR drži registracioni kod (konfiguracija po buildu/prijavi), kako se vidi; nabavka: test kartica **+ dodatni sertifikat** | **P0** |
| L-28 | **MRC** u svakom audit paketu: `ProductCode-ProductVersionCode-DeviceSerialNumber`, dva 4-znakovna koda dodeljuje PURS pri akreditaciji, serijski (≤ 32) naš po instalaciji; `deviceSerialNumber` u `/status`; ENDPOINTS greška 24 „Bad MRC format" | FLOW.md pominje `mrc` samo u odgovoru; ENDPOINTS 24 | **nigde u LPFR.md ni ADR-0015**: ni kodovi, ni serijski, ni gde se čuvaju (po verziji proizvoda) | LPFR.md §4 i §8: MRC u paketu, kodovi iz prijave kao deo builda ili konfiguracije, serijski generisan pri instalaciji; L-09 | **P0** |
| L-29 | Format odgovora: MT kaže statusi i greške ka ESIR-u kao **`text/plain; charset=utf-8`**, greške sortirane po prioritetu; TaxCore help daje JSON model `{message, modelState}`; razvojni L-PFR vraća JSON | ENDPOINTS.md (JSON) | **K-26**: nije odlučeno; naš `pfr-client` mora da prihvati oba | PURS pitanje 43; L-PFR vraća po MT, `pfr-client` čita oba | P1 |
| L-30 | Ručni testovi L-PFR-a (MT): limit kartice online i offline blokira sledeći račun uz vidljivo upozorenje do proof-a; izvoz sa i bez kartice; komande sa USB-a i `{JID}.results`; **svih 10 kombinacija vrsta × tip** preko Postman-a, provera QR-om i žurnalom; Get Last Signed Invoice; izvađena kartica → stop, vraćena → PIN ponovo; **HTTP statusi po endpointu** (bez kartice: `environment-parameters` 1300 [400], `status` 200 sa gsc, `pin` 1300 [200], `invoices` 1300 [400]; pogrešan PIN 2100 [423]; tačan 0100 [200]); `/attention` 200 | ADR-0017 scenariji „svaki zahtev vodiča", ADR-0011 am. 12-17 (izvađena kartica, 1300 → 1500) | MT slučajevi nisu u listi scenarija; HTTP statusi po endpointu nisu upisani (ENDPOINTS.md) | ADR-0017: tabela „MT test → lpfr-tester scenario"; ENDPOINTS.md statusi | P1 |
| L-31 | Registracija (Uredba 32/21 čl. 8–11, G §7.1–7.8): razvojni portal → sandbox → sertifikat za razvoj → tehnička prijava (upitnik, uzorci, SDC rezultati) → tehnički pregled → administrativna prijava → Tehnički odbor → rešenje (15 dana) → javni registar; svaki element posebno, pre isporuke; kazna 300.000 | ADR-0017 faze B/C; PURS 37 | ništa urađeno (G-08); redosled sa ESIR-om (oba paralelno?) PURS 37 | pravno lice → portal → kartice; PURS 37 | **P0** |
| L-32 | Obaveze nosioca odobrenja (G §6, §7.6, §7.10): održavati usklađenost, otklanjati greške, prijaviti zloupotrebe, **periodične provere kod obveznika**, povlačenje pri ukidanju; promena → nova prijava (čl. 9) | ADR-0016 (koji L-PFR gde, `pursApproved`, rok), ADR-0015 (upozorenje kad verzija izgubi odobrenje) | poslovni proces nije opisan; „uređaj se ne blokira automatski" otvoreno (ADR-0015) | kratak dokument „Podrška i obaveze nosioca" (sa ESIR r. 46) | P2 |
| L-33 | Licenca i odobreni L-PFR: sme li da odbije račune zbog naše licence (PURS 5) | ADR-0018 | rizik za odobrenje | pitati pre prijave | **P0** |
| L-34 | Backup paketa na naš backend i uvoz na novi PC (PURS 11, 14) | ADR-0015 „Backup" | otvoreno | pitati | P2 |
| L-35 | Protokol i mreža „E-SDC uređaj" (TaxCore): v3, 6 endpointa, MAC-48, RJ45… pisano za hardver | ADR-0015: samo 6 zvaničnih endpointa na fiskalnom portu ✓ | hardverske stavke ne važe za softver | deklaracija | — |
| L-36 | Interna memorija (pravilnik 31/21, 99/21): podaci do uspešnog slanja i proof-a, format po vodiču | ADR-0015 retention | ništa novo (fiscal-docs 22.12.) | LPFR.md §13 red „internal-memory rulebook" zatvoriti | P2 |

## 3. Kontradikcije (nove; K-01…K-22 u auditu 12-17)

| # | Dokument A | Dokument B | Važi / predlog |
|---|---|---|---|
| K-23 | ADR-0021 (opciono polje na Računu, Avansu, Predračunu), ADR-0025/0029/0032; audit 12-17 r. 4 „tabla Refundacija sa opcionim poljem"; SANDBOX 44 „svaka vrsta ga prima" | PURS vodič za testiranje ESIR-a l.114, l.449: opciono polje je **za ПП** (refakcija stranim licima); pojava „na računima koji nisu Промет Продаја" je razlog odbijanja. Ali vodič v1.17 §9.4: korporativne kartice `60:` na mesečnoj **ПР** | **D-16**: polje nude samo Račun (ПП) i mesečna ПР korporativne kartice; Avans, Predračun, Refundacija ga ne nude dok PURS ne odgovori (pitanje 41). Table AvansPodaci i Predračun-Podaci gube to polje |
| K-24 | LPFR.md §5 i ADR-0015 „Retention": paket se briše **odmah na status 4** (TaxCore *Submit Audit Package*) | Upitnik 10 П18, П21, 15 П4: nikad bez **proof of audit**; FLOW.md §10 isto | za odobrenje: upitnik. Brisanje tek posle proof-a; status 4 = „primljen". PURS 13 ostaje za potvrdu |
| K-25 | Vodič 14 П2–П3: `{JID}\Audit\ARP.bin` (LPFR.md §6 isto) | MT: `{UID}.arp` u folderu `{JID}`, paketi takođe u `{JID}\` | vodič; PURS pitanje 42; implementirati tako da se oba imena mogu proizvesti |
| K-26 | ENDPOINTS.md, TaxCore *Error Messages Format*: JSON `{message, modelState}` | MT „Остали тестни случајеви": `text/plain; charset=utf-8`, greške po prioritetu | PURS pitanje 43; L-PFR po MT, `pfr-client` prima oba |
| K-27 | ADR-0020 „Devices": režim `electronic` samo za daljinsku trgovinu i automate; „kopija u radnji je dodatak, nikad umesto papira" | ADR-0021 (A3, 22.12.): elektronski = samo elektronski, i u radnji, uz saglasnost klijenta | ADR-0021 (korisnikova odluka, rizik čl. 13 prihvaćen, PURS 40). ADR-0020 amandman: režim `electronic` ostaje za prostor, a po računu važi ADR-0021 |
| K-28 | ADR-0020 „One installation" k. 3 i 5: instalater **uparuje** ESIR i L-PFR, **pinuje sertifikat**, „Register only" potvrđuje **kodom za uparivanje**; „PIB i jedan kod aktiviraju oba" | ADR-0015 am. 12-17: uparivanje, token i pin ukinuti; ADR-0018 (12-21): ključ po uređaju | ADR-0020 amandman: k. 3 = „postavlja adresu `http://127.0.0.1:7200`", k. 5 po ADR-0018/A4 |
| K-29 | `central-adr.md`: Refunds „Cashier only with the manager's permission"; Installation „pairs them… PIB and one code"; Changing the card „empty the outbox"; PFR boundary „pairing" | ADR-0025 (12-14: svaki kasir), ADR-0015/0018, ADR-0028 (12-17: outbox izbačen) | ispraviti četiri reda u `central-adr.md` |
| K-30 | ADR-0020 tabela ekrana „First start… Licenca: the partner's key" (12-21) | A4 (22.12.): + obuka kreće sama, probna štampa, ZAVRŠI; ADR Z2 | ADR Z2 i jedan red u ADR-0020 |

## 4. Odluke koje čekaju korisnika (stanje 22.12.)

Iz 12-17 §4 ostaju 7, 8, 10, 11, 12, 14, 15 (13 je zatvorena: F-12 pročitan, ništa za ESIR).
Nove D-16…D-21.

| # | Odluka | Red | Predlog |
|---|---|---|---|
| 7 | Štampač pre potpisa | 30 | ADR-0020 ostaje (nikad ne blokira), PLANNING 25 se zatvara |
| 8 | Uzorci Obuke (ОП, ОР) pre odobrenja, kad obuka traje 3 dana od prvog PFR-a | 21 | sakriven prekidač samo u test buildu (`--features`), nije u proizvodu; uzorci se prave na sandbox kartici u tom režimu |
| 10 | Pločice: kasa ili web | K-18 | na kasi (tabla BrziIzbor postoji), web kasnije |
| 11 | Bočni meni na Prodaji; POVRAĆAJ u Dokumentima | K-22, 25 | meni ostaje (pr. 18 se menja); POVRAĆAJ ostaje prečica |
| 12 | Serijski broj kase **i L-PFR-a** | 18, L-09, L-28 | ESIR: skraćeni ID uređaja bez „K1", samo u O programu; L-PFR: `deviceSerialNumber` iz MRC-a, generisan pri instalaciji, prikazan na Monitoru |
| 14 | Statusi ADR-ova | 34 | prihvatiti 0003, 0004, 0010, 0015–0033 u jednom prolazu |
| 15 | OS i test komplet za prvu prijavu (ESIR i L-PFR) | 39, L-07, L-08 | Windows 10/11 + Android za ESIR; Windows + Android za L-PFR (Linux kasnije); test komplet: 15″ Windows kasa, 80 mm štampač, USB čitač + test kartica + dodatni sertifikat (SDC Analyzer) |
| **D-16** | Opciono polje kupca: na kojim vrstama | 4, K-23 | samo ПП i mesečna ПР korporativne kartice; PURS pitanje 41 |
| **D-17** | `/api/v3` našeg L-PFR-a na LAN adresi | L-06, 47 | podesivo, podrazumevano `127.0.0.1` + LAN uključeno (PURS test, više kasa); nema liste ESIR-a (12-17: bez obaveza za servisera) |
| **D-18** | Brisanje audit paketa | L-15, K-24 | tek posle proof of audit (upitnik); status 4 samo evidentira |
| **D-19** | Elektronska dostava za ostale vrste (КП/КР, РП/РР, ПР, ОП/ОР) | 43 | `Pošalji mejlom` na svakom dokumentu u Dokumentima, isti outbox i PDF; Predračun već ima PLANNING 27 |
| **D-20** | Šifra za „nema licence" na `/api/v3` | L-26 | PURS 5–6 pre prijave; do odgovora `2400` **i** opis u korisničkom uputstvu L-PFR-a (18 П1 dozvoljava dokumentovane šifre) |
| **D-21** | Nova PURS pitanja 41–44 (§6) | — | dodati u PURS-QUESTIONS.md |

## 5. Redosled do kraja (predlog, 22.12.)

1. **Odluke §4 u jednom prolazu** (korisnik): 13 redova sa predlogom.
2. **ADR Z2 „Kasa, Račun i Prvi start"** (A1, A2, A4): tabovi Kasa i Račun, koraci Prvog starta
   sa stanjima greške, PIN za izuzetke; amandmani u ADR-0011/0018/0023/0038.
3. **ADR-0020 amandman** (A2, K-07, K-27, K-28, K-30, r. 9, D-7): footer u jezgru + tabela
   „ispod КРАЈ", ekran Račun izdat, elektronski po ADR-0021, bez uparivanja, Prvi start po A4,
   QR bajt za bajt, štampač nikad ne blokira.
4. **L-PFR dokumentacioni prolaz** (ne čeka odluke osim D-17/D-18): LPFR.md (MRC §4/§8, drift
   pravilo §3, brisanje posle proof-a §5/§8, ARP i `{JID}.results` §6, `text/plain` §12, LAN
   bind §10, kapacitet §13); ADR-0017 (registracioni kod SDC Analyzer-a, MT scenariji, dodatni
   sertifikat); ADR-0015 „Retention"; ENDPOINTS.md (HTTP statusi po endpointu, format greške).
5. **fiscal-docs zadatak:** sačuvati TaxCore strane *Secure Element Applet* (APDU, Sign Invoice,
   PKI), *Audit package* (format, AES-256), *Verification URL / QR* u `sources/taxcore-en/`
   (L-10); zatim ukloniti `assumption` oznake iz ADR-0017.
6. **Dokumentacija u jednom prolazu** (ne čeka odluke): K-02, K-29 (central-adr), ADR-0033,
   racuni.md; statusi ADR-ova (D-14); LPFR.md §13 red o pravilniku o internoj memoriji.
7. **Table** (agent ecrs-screens, posle 2 i 3): Prvi start (tok), Podešavanja → Kasa i → Račun,
   Račun izdat, Naplata (prekidači, dijalog), Poreske stope, Stanje sistema, Finansijski po 7
   tipova, opciono polje skinuto sa Avansa i Predračuna (D-16), čišćenje E-11…E-19.
8. **Sekcije** (ecrs-docs, posle 7): Računi/Dokumenti, Prodaja/Naplata, Predračun, PFR i
   Podešavanja, Obuka, Izveštaji → korisničko uputstvo ESIR-a po PURS listi tema.
9. **Sedam dokumenata za prijavu:** ESIR opis (sa tabelom upitnik → odgovor, r. 39), korisničko
   (sa poglavljem zabranjenih funkcija, r. 40), instalaciono (iz Prvog starta), konfiguraciono;
   L-PFR opis, korisničko (lista tema MT, kapacitet offline, L-11), instalaciono; plus
   kontrolna lista r. 48.
10. **Uzorci i testovi** (kad korisnik zatraži): 15 uzoraka + uslovi r. 41 (V-PFR, 7 plaćanja,
    više stopa, GTIN, opciono polje, zaokruživanje), razlozi odbijanja r. 42 kao kontrolna
    lista, PURS ručni testovi r. 44 i L-30 kao scenariji; zavisi od D-8 i kartice.
11. **Van softvera** (r. 33, L-31): pravno lice, razvojni portal, sandbox, test kartica +
    dodatni sertifikat, test licence za PURS, 39 sandbox testova, PURS pitanja 1–44; pitanje 37
    (trajanje pregleda, ESIR i L-PFR paralelno).

## 6. Predlog novih PURS pitanja (za PURS-QUESTIONS.md, posle D-21)

| # | Pitanje | Gde |
|---|---|---|
| 41 | **Opciono poље купца на рачунима који нису ПП.** Vodič za testiranje ESIR-a navodi kao razlog odbijanja uzorka pojavu opcionog polja na računu koji nije Промет Продаја, a vodič v1.17 §9.4 traži `60:` na mesečnoj Промет Рефундација korporativne kartice. Sme li opciono polje na АП (npr. `20:` SNPDV uz avans ambasade), РП i ПР, ili samo na ПП i korporativnoj ПР? | ADR-0021, ADR-0025, ADR-0029, ADR-0032; K-23 |
| 42 | **Ime ARP datoteke lokalnog iščitavanja:** vodič v1.17 14 П2–П3 kaže `{JID}\Audit\ARP.bin`, vodič za ručno testiranje L-PFR-a `{UID}.arp` u folderu `{JID}`. Koje ime i koji folder proverava TAP portal? | LPFR.md §6; K-25 |
| 43 | **Format odgovora L-PFR-a o greškama ka ESIR-u:** `text/plain; charset=utf-8` (vodič za ručno testiranje) ili JSON `{message, modelState}` (TaxCore help)? Koji od njih SDC Analyzer i tuđi ESIR-i očekuju? | ENDPOINTS.md, ADR-0015; K-26 |
| 44 | **Format dnevnika grešaka L-PFR-a** (upitnik 12 П1 „као што је описано у техничком водичу"): koji je to opis i koji format izvoz na USB treba da ima? | ADR-0015 „error log" |
