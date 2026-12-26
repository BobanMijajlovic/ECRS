# Konačna provera pred prijavu: ESIR Napredni i L-PFR (22.12.2026, veče)

Ovo je kontrolna lista koju je audit od popodneva (`2026-12-22-napredni-lpfr-audit.md`, r. 48)
tražio: jedan prolaz kroz sve što imamo, sa statusom po svakoj stavci upitnika, novim nalazima,
stanjem platna i jednom tabelom odluka. Redovi audita (r. xx, L-xx, K-xx, D-xx) zadržavaju iste
brojeve; novi nalazi su **N-A…N-J**, nove odluke **D-22…D-24**, nova PURS pitanja **45–47**.

**Pročitano:** svi ADR-ovi (0001–0038, sa amandmanima do 22.12. uveče, ADR-0021 „One switch"),
`PLANNING.md` (51), svih sedam ranijih provera, `fiscalization-serbia/*` (FLOW, ENDPOINTS, LPFR,
PURS-QUESTIONS 1–40, SANDBOX-TESTS), `testovi/*`, `sekcije/*`, `issues/*`, i tri odgovora
agenta `fiscal-docs`: `esir-napredni-class-requirements.md`, `lpfr-approval-requirements.md`
(oba 22.12. popodne) i **novi** `esir-optional-items-and-market-features.md` (22.12. uveče:
opcione stavke upitnika, šta drugi ESIR-i nude, pravila van upitnika). Platno je pregledao
agent `ecrs-screens`, samo čitanje (§3).

**Zaključak u pet redova.**
1. **Obavezno za Napredni je odlučeno u celini.** Od 17 delova upitnika nijedan nije bez odluke;
   bez ADR-a su još A1, A2, A4 (ADR Z2 i amandman ADR-0020), bez table Prvi start kao tok,
   Podešavanja → Kasa, Račun izdat, Poreske stope i Naplata u režimu ograničenja; tabla
   `S9-Naplata-Oba` je prazna (0 bajtova), a Presek ne razdvaja Promet i Avans (§3).
2. **Dva nova sukoba sa opcionim stavkama koje bismo deklarisali:** 10 П4 (PURS vizuelno traži
   popust *na računu*, a mi smo 22.12. izbacili svaki trag popusta sa papira) i 10 П8 (PURS traži
   *ponovljen* način plaćanja na istom računu, a ADR-0027 spaja uplate istog tipa). Odluke D-22 i
   D-23 (§2, §4).
3. **Tri sitnice iz TaxCore protokola nisu u ADR-ovima:** polje `messages` iz odgovora PFR-a
   mora da se odštampa ili prikaže, najviše 250 stavki po računu, i iznos gotovine sa kusurom
   (N-C, N-D, N-E).
4. **Uzorci i testovi:** ni jedan sačuvani zahtev nema GTIN, svih 7 načina plaćanja, potpis
   V-PFR-a ni PURS-ove primere zaokruživanja (N-F). Pišu se kad zatražiš.
5. **Van softvera ništa se nije pomerilo** (pravno lice, portal, sandbox, kartice, PURS pitanja).
   To je i dalje jedina stvar koja stvarno blokira prijavu.

## 0. Šta se promenilo od popodnevnog audita

- **ADR-0021** (korisnik, 22.12. uveče): u redu `Uplaćeno:` samo prekidač `Elektronski račun`,
  svaki dodir otvara dijalog; u dijalogu `Štampaj i papir` ispod `Podrazumevana adresa`,
  rečenica „Račun se šalje na e-mail i **štampa se** / **ne štampa se**"; podešavanje
  `Pošalji elektronski i štampaj` u Podešavanja → Račun; na klijentu izbor **`Račun kupcu`**
  (Samo štampan / Samo elektronski / Elektronski i štampan) umesto prekidača. Platno
  `1797972812-861a`. Četiri reda u `sekcije/README.md` „Računi".
- **fiscal-docs** novi odgovor (§2 N-A…N-E, §5).
- **Ispravka u 12-17 §4 red 4** (danas): `Račun kupcu` upisan.

## 1. Upitnik §7.4.2, deo po deo: gde smo

✓ odlučeno, upisano u ADR i nacrtano · ◐ odlučeno, fali ADR ili tabla ili test · ✗ nema ·
— ne deklarišemo. Tabla = stanje platna po §3.

| Deo | Stavka | Status | Gde je / šta fali |
|---|---|---|---|
| 1 | П1 vrsta odobrenja **Преносиво**, П2 klasa **Napredni**, П3 kontakt | ◐ | Prenosivo i Napredni odlučeni (12-10, A8), ali nigde upisani kao odgovor (r. 46); kontakt = pravno lice (G-02) |
| 2 | opis, korisničko, instalaciono, konfiguraciono uputstvo | ✗ | nijedno; sekcije Artikli/Kasiri/Klijenti/Avansi su polazni tekst; PURS lista tema u r. 32 |
| 3, 4 | tip ESIR-a (softver: Windows desktop Tauri, Android), instalacija (u prostoru, samoinstalacija) | ◐ | deklaracije nisu popisane (r. 39) |
| 5 | L-PFR obavezan, V-PFR | ✓ | ADR-0011 oba; bar jedan uzorak sa svakog (r. 41) |
| 6 | Wi-Fi ka L-PFR-u | ✓ | adresa podesiva (ADR-0011); mreža je OS-a; za **naš** L-PFR L-06/D-17 |
| 7, 8 | OS, test komplet | ✗ | odluka D-15 |
| 9 | zabranjene funkcije, opisane u uputstvu | ◐ | pravila ✓ (ADR-0011, tabela „Zaštita" u pfr-audit); poglavlje ✗ (r. 40) |
| 10 П1 | komande operatera | — | ne deklarišemo |
| 10 П2 | međusobna autentikacija | ✓ | PIN (ADR-0037), PAC + sertifikat (ADR-0011); pri svakom startu (ME) ✓ |
| 10 П3 | uklanjanje stavki pre izdavanja | ✓ | Izmena stavke → UKLONI (ADR-0012); deklarisati |
| 10 П4 | popust na stavku | ◐ **N-A** | funkcija ✓; prikaz na računu ✗ od 22.12. (A2); odluka D-22 |
| 10 П5/П6 | identifikacija ESIR-a, ЕСИР број `ИБ/верзија` | ◐ | O programu sa placeholder-ima (E-13); format `invoiceNumber` nije u ADR-u (r. 18, D-12) |
| 10 П7 | 7 načina plaćanja + režim ograničenja | ◐ | načini ✓ (ADR-0021); režim A1 bez ADR-a i table (r. 6, §3) |
| 10 П8 | podeljeno plaćanje | ◐ **N-B** | više tipova ✓ (ADR-0021); isti tip se spaja (ADR-0027); odluka D-23 |
| 10 П9 | periferije ne ometaju PFR | ✓ | ADR-0008, ADR-0020 (jedan red štampe, skener) |
| 10 П10 | elektronski **i** štampani | ◐ | A3 u ADR-0021 ✓; ekran Račun izdat ✗ (§3); ADR-0020 „Devices" K-27 ✗; sve vrste r. 43 / D-19 |
| 10 П11 | GTIN | ◐ | ADR-0013 ✓; ni u jednom testu ni uzorku (N-F) |
| 10 П12 | refundacija i kopija traže referencu | ✓ | ADR-0025, ADR-0033; račun van žurnala ručno (ADR-0025) |
| 10 П13 | prodaja po avansu/predračunu nosi referencu | ✓ | ADR-0029, ADR-0032 |
| 10 П14/П15 | HTTP ka L-PFR, HTTPS ka V-PFR | ✓ | ADR-0011 (`reqwest`, ne WebView) |
| 10 П16 | žurnal 30 dana, pretraživ | ✓ | ADR-0011, ADR-0033 |
| 10 П17 | uvoz transakcija iz fajla | — | ne deklarišemo (ADR-0035 je uvoz artikala, ne transakcija) |
| 11 П1–П6 | artikal, količina, **promena cene**, zaokruživanje, ime ili GTIN, uvoz/izvoz | ✓ | ADR-0034/0035/0036, A5 u ADR-0012 i 0020; 3 decimale ✓; primeri zaokruživanja iz ME nisu test (N-F) |
| 12 | stope samo od PFR-a, oznaka, više oznaka, **na zahtev**, 2 decimale | ◐ | sve ✓ osim prikaza na zahtev: tabla ✗ (r. 15, §3); nepostojeća stopa → poruka bez računa ✓ (ADR-0034 oznaka onemogućena, ADR-0035 uvoz odbija) |
| 13, 14 | širine 58/80/112/A4, eksterni štampač sa QR-om | ✓ | ADR-0020 „Printer types"; deklaracija (r. 39) |
| 15 | dostava: papir, e-pošta | ✓ | ADR-0021; SMS/Viber kasnije (PLANNING 51) |
| 16 П1–П3, П7–П9, П11, П13 | sadržaj iz PFR žurnala | ✓ | ADR-0011 štampa odgovor nepromenjen |
| 16 П4 | ИД купца + опционо поље | ◐ | K-23: polje samo na ПП (D-16); table Avans/Predračun ga još nude (§3); 0 uzoraka |
| 16 П5 | ЕСИР број; ЕСИР време samo na АП | ◐ / ✓ | format r. 18; ЕСИР време: propisi.md P3 ✓ (ME: van АП **mora** biti isključeno) |
| 16 П6 | референтни број | ✓ | ADR-0025/0029/0032/0033 |
| 16 П10 | ОВО НИЈЕ ФИСКАЛНИ РАЧУН duplo | ◐ | test „duplo" samo za КР (12-10); pravilo za КП/РП/РР/ОП/ОР u propisi.md (r. 42) |
| 16 П12 | QR 40–50 mm, bajt za bajt od PFR-a | ◐ | ADR-0008 ✓; rečenica N-15 ✗ (r. 9) |
| 16 П14 | reklamno polje ispod КРАЈ | ◐ | A2 odlučeno, tab Račun nacrtan; ADR Z2 i tabela „ispod КРАЈ" ✗ (r. 16, K-07) |
| 17 | 15 uzoraka | ✗ | 8/15 sa zahtevom, 0 sa opcionim poljem, uslovi r. 41; slike tek sa našim sandbox nalogom (r. 45) |

**L-PFR** (§7.4.3): bez promene od popodneva. P0 ostaju L-02, L-06, L-07, L-08, L-10, L-27,
L-28, L-31, L-33 (`2026-12-22-napredni-lpfr-audit.md` §2). Ništa od toga ne zavisi od UI-ja.

## 2. Novi nalazi (nisu u popodnevnom auditu)

| # | Nalaz | Izvor | Uraditi | Pr. |
|---|---|---|---|---|
| **N-A** | **Popust mora da se vidi na računu ako deklarišemo 10 П4.** ME: „Визуелно потврдите да је попуст присутан на рачуну". ADR-0012 od 22.12. (A2): papir pokazuje samo sniženu cenu, popust ostaje na zapisu i ekranu. TaxCore: `unitPrice` je već snižena cena, pa popust ne može u fiskalni deo | ME; ADR-0012 | **D-22**: (a) ne deklarisati П4 (popust ostaje funkcija kase, PURS ga ne testira), ili (b) vratiti red popusta **ispod КРАЈ** samo kad popusta ima (A2 je dozvolila tekst firme ispod КРАЈ, ovo bi bio drugi izuzetak), ili (c) popust u nazivu stavke (`Hleb beli (popust 10%)`): naziv je naš, ne PFR-ov, ali menja ime artikla. Predlog: **(a)** za prvu prijavu | P1 |
| **N-B** | **Ponovljen način plaćanja ako deklarišemo 10 П8.** Upitnik: „исти тип ... може да се појави више пута ако је неопходно"; ME: „бар један начин плаћања поновљен на истом рачуну". ADR-0027: Gotovina 1.000 + Gotovina 500 = jedna uplata 1.500, PFR dobija jedan `payment` po tipu | ME; ADR-0027 | **D-23**: deklarisati П8 (različiti tipovi na jednom računu su podeljeno plaćanje) i u opisu proizvoda napisati da kasa spaja isti tip; PURS pitanje 45 da li je to prihvatljivo. Alternativa: jezgro ne spaja uplate (ADR-0027 amandman), UI i dalje prikazuje jedan red po tipu. Predlog: **deklarisati + pitanje 45**, bez promene ADR-0027 | P1 |
| **N-C** | **`messages` iz odgovora PFR-a** „shall be printed or displayed by POS". FLOW.md red 162 to zna; ADR-0011 kaže samo „štampa se žurnal nepromenjen", `messages` nije žurnal | TaxCore *Create Invoice* | jedna rečenica u ADR-0011: `messages` se prikazuje na ekranu Račun izdat i upisuje u `receipts`; ne štampa se (nije deo žurnala) | P1 |
| **N-D** | **Najviše 250 stavki po računu** (E-SDC garantuje 250, preporučeno 500); `name` ≤ 2048, `cashier` ≤ 50, `buyerId` ≤ 20, `buyerCostCenterId` ≤ 50, `invoiceNumber` ≤ 60, `referentDocumentNumber` ≤ 50, `RequestId` ≤ 32 | TaxCore *Create Invoice*; FLOW.md 70, 137, 143 | jezgro: 251. stavka odbijena unapred (`RECEIPT_TOO_MANY_LINES`, ADR-0026 „spreči, ne odbijaj": dugme dodavanja onemogućeno sa porukom); dužine proveriti u ADR-0023 (ime ≤ 16 ✓), ADR-0034 (naziv artikla: granica nije upisana) | P2 |
| **N-E** | **Iznos gotovine sa kusurom.** ADR-0021 (r. 452) šalje PFR-u ono što ostaje u kasi ✓ (TaxCore). Ali primer računa u vodiču v1.17 štampa „Уплаћено – готовина: 200,00 … Повраћај: 50,10", što znači da je taj ESIR poslao 200,00 i PFR je sam ispisao kusur | vodič l.1100–1125; TaxCore | SANDBOX test (novi S40): poslati 200 na račun 149,90 i videti da li žurnal ispisuje Повраћај; ako da, odlučiti šta šaljemo (ADR-0021 i ADR-0024 „plaćanja = ono što je ostalo u kasi" bi se menjali) | P1 |
| **N-F** | **Testovi bez PURS slučajeva:** ni jedan zahtev u `testovi/` nema GTIN; ni jedan nema svih 7 načina plaćanja; ni jedan nije označen kao potpisan na V-PFR-u; primeri zaokruživanja iz ME (5,1; 10,267; 20,143; 0,123 × 9,90; 0,123 × 9,95) i količina sa 3 decimale nisu scenario; „duplo veća slova" samo za КР | grep `testovi/`; ME | kad zatražiš: `prodaja/p-xx-gtin`, `p-xx-sedam-placanja`, `p-xx-zaokruzivanje` (5 primera), `slanje.md` red „isti zahtev na V-PFR", propisi.md pravilo „duplo" za 5 vrsta | P0 (za uzorke) |
| **N-G** | **Zaostali `Šalji račune mejlom`.** ADR-0021 je u međuvremenu ispravljen (22.12. uveče: ostaje samo napomena da ga `Račun kupcu` zamenjuje). Zaostaje `sekcije/README.md`, red od 22.12. o buyer baru na Naplati sa `Šalji račune mejlom` (r. 117) | ADR-0021; README | **K-31**: jedan red u README; proveriti tablu PC-Klijenti (agent je nije otvarao) | P2 |
| **N-H** | **Elektronski žurnal je u ME označen „(опционо)"**, a u upitniku je 10 П16 obavezno | ME | ništa; držati se upitnika | — |
| **N-I** | **ЕСИР време van АП:** help „može opciono", ME „mora biti isključeno" | ME | propisi.md P3 već traži „samo na АП" ✓; upisati istu rečenicu u ADR-0029 (red 411 kaže samo kad je ranije) i ADR-0032 (РП nikad) | P2 |
| **N-J** | **`Accept-Language` i 406:** FLOW.md 71 ✓; ADR-0011 ne kaže koji jezik šaljemo (žurnal na ćirilici ili latinici određuje ovo zaglavlje) | FLOW.md | jedna rečenica u ADR-0011: `sr-Cyrl-RS;sr-Latn-RS;en-US`, podesivo samo u konfiguraciji, nikad po računu | P2 |

## 3. Platno: šta UI ne može ili treba da promeni

Agent `ecrs-screens`, samo čitanje, verzija `1797973115-882c`, 235 tabli, 11 strana. Pravila 2
(dodir) prolaze na 9 skeniranih komponenti; raspored na 768 px i Play ponašanje nisu gledani
(nema rendera), S9 omotači van ovih stavki suđeni po naslovima u `canvas.json`.

**Kvar:** `S9-Naplata-Oba.dc.html` ima **0 bajtova**. Tabla „POŠALJI I ŠTAMPAJ" postoji u
`canvas.json`, ali je prazna; nastala pri jednoj od tri današnje izmene Naplate. Napisati ponovo.

| # | Stavka upitnika / ME | Platno | Šta UI treba da dobije |
|---|---|---|---|
| U-01 | Prvi start kao tok (A4) | **delimično**: `S9-Podesavanja-PrviStart` (korak 3/3), `S9-PFR-Prvi`; korak 1 (Firma) nema tablu u toku (`FirmaPrazno` je van toka), nema starta obuke, probne štampe ni ZAVRŠI; na koraku 3 nema dugmeta za dalje; greške postoje samo van toka (`LicencaBezVeze`, `LicencaKljucIskoriscen`, `PFR-LNeOdgovara`, `PFR-VNeOdgovara`), poruka PIB ≠ PIB PFR-a samo u kodu | 5–6 tabli: korak 1, korak 2, obuka kreće, probna štampa, ZAVRŠI; greške u okviru koraka (osnova instalacionog uputstva, r. 23) |
| U-02 | Podešavanja → Kasa (A1, ADR-0030) | **nema** | tab Kasa: prekidač „Ugostiteljstvo i pekara", podešavanje Povraćaj + PIN za izuzetke (E-04) |
| U-03 | Podešavanja → Račun (A2, A3) | **da**: `RacunTab`, `RacunTabIzmena` (tekst do 5 redova, `Pošalji elektronski i štampaj`, Podrazumevana adresa) | dijalog teksta ispod računa ima komponentu, ne i tablu: jedna tabla |
| U-04 | Naplata elektronski (A3) | **da** osim prazne `…-Oba`: `S9-Naplata`, `-Elektronski`, `-Elektronski-Klijent`, `-BezInterneta`; prekidač, dijalog sa `Štampaj i papir` i zeleno/crveno, tri natpisa dugmeta, `Nema interneta` | popraviti `…-Oba` |
| U-05 | **Račun izdat** (10 П10, 16 П12, A3) | **nema**, samo toast (`Main.dc.html:3153`: „Račun izdat", „Račun je poslat na …", „odštampan i poslat"), bez PFR broja i QR-a | ekran posle izdavanja: PFR broj, iznos, kusur, veliki QR tačno od PFR-a, `Elektronski račun poslat na …` ili `Poslaće se kad kasa bude na mreži`, `messages` PFR-a (N-C) |
| U-06 | Naplata u režimu ograničenja (10 П7) | **nema**: `Main` uvek nudi svih 7 | varijanta Naplate: Gotovina, Prenos, Vaučer, Drugo; siva pločica „Kartica se unosi kao gotovina"; Instant i Ček nestaju iz Ostalih |
| U-07 | Poreske stope na zahtev (12 П4) | **nema** ni tabla ni put | dijalog iz PFR ikone na Prodaji (ili Podešavanja → Fiskalni procesor): `currentTaxRates` + „važi od", samo čitanje, svaki kasir |
| U-08 | Stanje sistema (r. 20) | **delimično**: `StatusVPfr`, `-Neposlati`, `-Rok`, `-Limit`, `-Tudji`; redovi V-PFR, L-PFR, Mreža, Sinhronizacija, Licenca, Neposlati, Limit | redovi Kartica/PIN i Iščitavanje; poruka za 0220; tabla za 1100 (sad samo rečenica u kodu) |
| U-09 | Opciono polje kupca (16 П4, K-23) | nude ga **Račun** (`Naplata-OpcionoPolje`, `-OpcionoPoljeBroj`, `-KupacOpciono`), **Avans** (`Naplata-AvansPodaci`), **Predračun** (`Predracun-Podaci`, `optOn: true`), **Refundacija** u kodu kad račun nema kupca (`Main.dc.html:1889`, `3811`); Poništavanje ne; Korporativna sama daje `50:` | po D-16: skinuti sa Avansa, Predračuna i Refundacije; ostaje Račun i mesečna ПР korporativne kartice |
| U-10 | Izmena stavke (11 П3, 10 П3, П4) | **da**: `S9-Izmena` (Količina, Cena, Popust % / RSD, Ukloni) | ništa; POTVRDI je `#15803D` umesto `#0F766E` (pr. 17) |
| U-11 | Finansijski i Presek (ME „presek stanja" Promet i Avans, period) | **delimično**: `IzvFinansije`, `Zakljucak`; 5 od 7 načina (nema Ček, Drugo), dnevna tabela Gotovina/Kartica/Ostalo; **nema razdvajanja Promet / Avans** iako ADR-0029 „Reports and presek" to traži; Od–do samo na Finansijskom, Presek samo danas | 7 načina u oba; Promet i Avans odvojeno u oba (ADR-0029); `PC-IzvFinansije` skroluje celu stranu (`main` `overflow-y: auto`, tabela `min-width: 900px`), krši pr. 27 |
| U-12 | Obuka (ADR-0038) | **da** osim ОР: `Prodaja-Obuka`, `Podesavanja-Obuka`, `-ObukaPotvrda`, `Racuni-Obuka`, `-ObukaUToku`; POVRAĆAJ na ОП vodi na opštu `Prodaja-Refundacija` bez oznake obuke | tabla ОР: Refundacija sa čipom OBUKA i tekstom „Refundacija obuke (ОР)" |
| U-13 | Dokumenti: dostava (r. 43, D-19) | ПП: Kopija, Povraćaj, PONIŠTI; АП/АР: Kopija; ПР: Kopija (КР) ili Štampaj za potpis; РП: Štampaj ponovo, Štampaj РР; ОП: Povraćaj u obuci. **`Pošalji mejlom` nema ni na jednom dokumentu** (samo u Obaveštenju kupcu) | po D-19: `POŠALJI MEJLOM` u panelu svakog dokumenta, isti dijalog kao na Naplati |
| U-14 | O programu (10 П5/П6, 16 П5) | placeholder-i stoje: `XXXX/1.0.3`, `ECRS-K1-000231` (`PC-Podesavanja.dc.html:620-622`) | `ИБ/verzija` i serijski po D-12 |
| U-15 | Količina 3 decimale, jedinica u nazivu (ME) | **delimično**: „Na isečku" u `S9-Izmena` ima `/jm (oznaka)`; `fmtQty` (`Main.dc.html:2521`) briše završne nule (1,250 → 1,25); pregled računa u `PC-Racuni` nema jm ni oznaku | merljive jedinice uvek sa 3 decimale na ekranu kao na papiru; jm i oznaka u pregledu računa (ekran = papir, ADR-0020 `receipt.render`) |
| U-16 | Artikli (11 П1, П5; 12) | **da**: `S9-Artikal`, `-Izmena`, `-BarkodVaga`, Barkod/GTIN; oznaka je fiksna lista Ђ Е Г А, „iz PFR-a" samo u komentaru | napomena na tabli „oznake dolaze iz PFR-a" (E-06); ostaje mock |
| U-17 | Linkovi i meniji (E-11, E-17, E-18) | stoje: `PC-Racuni.dc.html:53` → `PC-Kartica.dc.html` (ne postoji); `PC-NovaUplata.dc.html:28,123` → `S9-Racuni-AvansiAP.dc.html` (ne postoji); `Main.dc.html:53` Izveštaji `#`; `Main` meni bez Kasiri | jedan zadatak čišćenja |

**Pravila usput:** pr. 3 tekst 11–13 px u `Main`, `PC-Podesavanja` (podnaslovi tabova 12),
`PC-Racuni`, `PC-IzvFinansije`, `PC-Zakljucak`, `PC-Artikal`; pr. 27 `PC-IzvFinansije`; pr. 17
`Main` POTVRDI u Izmeni. Isto kao E-19, ništa novo osim pr. 27.

**Šta UI ne može da podrži bez promene dizajna** (ne samo bez table):
- **U-05 Račun izdat** menja tok posle ŠTAMPAJ RAČUN: danas toast i odmah nova prodaja; sa
  ekranom treba dugme `NOVA PRODAJA` (ili automatsko zatvaranje posle N sekundi kad nema
  elektronskog računa ni `messages`). Predlog: ekran ostaje dok kasir ne pritisne, osim kad je
  račun papirni bez poruka PFR-a: tada toast kao danas, a QR na ekranu samo za elektronski i
  za „štampač ne radi" (ADR-0020). Tako Prodaja ne dobija korak na svakom računu.
- **U-06 režim ograničenja** menja raspored Naplate: 4 velika dugmeta umesto 2 + Ostala;
  ADR-0030 u tom režimu vraća sve u gotovini.
- **U-11 Presek** sa Promet / Avans i 7 načina ne staje na 768 px u današnjem rasporedu:
  jedna tabela sa kolonama Promet · Avans · Ukupno umesto dve.
- **U-15** `fmtQty` je svesna odluka (kraći red); ME traži da se vide 3 decimale. Rešenje bez
  promene izgleda: format po jedinici (kom bez decimala, kg/l/m uvek 3), ne globalno sečenje.

## 4. Odluke koje čekaju (jedna tabela, stanje 22.12. uveče)

| # | Odluka | Red | Predlog |
|---|---|---|---|
| 7 | Štampač pre potpisa | r. 30 | **Odlučeno 22.12:** kasa proverava štampač pre potpisa i ne izdaje račun za štampu dok štampač nije spreman; ako nestane papira, nastavak štampe ili kopija, a ako se štampač ugasi, kopija kroz PFR (ADR-0020, PLANNING 25) |
| 8 | Uzorci Obuke pre odobrenja | r. 21 | sakriven prekidač samo u test buildu (`--features`); uzorci na sandbox kartici |
| 10 | Pločice: kasa ili web | K-18 | **Odlučeno 23.12:** na kasi, tab `Brzi izbor` na ekranu Artikli; web kasnije (ADR-0022) |
| 11 | Bočni meni na Prodaji; POVRAĆAJ u Dokumentima | K-22, r. 25 | meni ostaje (pr. 18 se menja); POVRAĆAJ ostaje prečica |
| 12 | Serijski broj kase i L-PFR-a | r. 18, L-09, L-28 | ESIR: skraćeni ID uređaja, samo u O programu; L-PFR: `deviceSerialNumber` iz MRC-a |
| 14 | Statusi ADR-ova | r. 34 | prihvatiti 0003, 0004, 0010, 0015–0033 u jednom prolazu |
| 15 | OS i test komplet za prvu prijavu | r. 39, L-07, L-08 | Windows 10/11 + Android (ESIR); Windows + Android (L-PFR); 15″ Windows kasa, 80 mm štampač, USB čitač, test kartica + dodatni sertifikat |
| D-16 | Opciono polje kupca: na kojim vrstama | r. 4, K-23 | samo ПП i mesečna ПР korporativne kartice; PURS 41; skinuti sa Avansa, Predračuna, Refundacije |
| D-17 | `/api/v3` našeg L-PFR-a na LAN adresi | L-06, r. 47 | podesivo, podrazumevano `127.0.0.1` + LAN uključeno |
| D-18 | Brisanje audit paketa | L-15, K-24 | tek posle proof of audit |
| D-19 | Elektronska dostava za ostale vrste | r. 43 | `Pošalji mejlom` na svakom dokumentu u Dokumentima, isti outbox |
| D-20 | Šifra „nema licence" na `/api/v3` | L-26 | PURS 5–6; do odgovora `2400` + opis u uputstvu |
| D-21 | PURS pitanja 41–47 u PURS-QUESTIONS.md | §6 | dodati |
| **D-22** | **10 П4 popust: deklarisati i kako prikazati** | N-A | **ne deklarisati** za prvu prijavu; popust ostaje funkcija kase |
| **D-23** | **10 П8 podeljeno plaćanje uz spajanje istog tipa** | N-B | **deklarisati**, opisati spajanje u opisu proizvoda, PURS 45; ADR-0027 ostaje |
| **D-24** | **Iznos gotovine sa kusurom ka PFR-u** | N-E | ostaje „ono što ostaje u kasi" (ADR-0021) dok S40 na sandboxu ne pokaže suprotno |

## 5. Predlog: šta još da bi ESIR bio napredniji

### 5a. Opcione stavke upitnika: šta deklarisati

| Stavka | Deklarisati | Zašto |
|---|---|---|
| 10 П3 uklanjanje stavki | **da** | imamo (UKLONI), PURS test je trivijalan |
| 10 П8 podeljeno plaćanje | **da** (D-23) | imamo više tipova na računu; jedini rizik je ME „ponovljen tip" (pitanje 45) |
| 10 П4 popust na stavku | **ne** (D-22) | funkcija ostaje, ali bi deklaracija tražila trag popusta na papiru, protiv A2 |
| 10 П1 komande, 10 П17 uvoz transakcija | ne | nemamo i ne trebaju maloprodaji |
| 16 П6 referenca van obaveznih slučajeva | delom | refundacija računa van žurnala već ima ručnu referencu (ADR-0025); ПП po predračunu drugog sistema (N-16) ne u v1 |
| 8 stavke za ručno testiranje | da | uzorak, kablovi, čitač, test licenca (ADR-0018) |

### 5b. Funkcije koje konkurencija ima, a mi ne (iz javnih uputstava Teron, Sparkom, Galeb, ePOS, SellPos)

Redosled po koristi za prodaju i po tome koliko dira sertifikovano jezgro (`fiscal-impact`).
Ništa od ovoga nije uslov za Napredni.

| # | Funkcija | Ko je ima | Kod nas | Gde bi živela | Jezgro |
|---|---|---|---|---|---|
| 1 | **Ekran posle izdavanja sa QR-om** (kupac skenira umesto papira) | Teron (displej) | odlučeno (A3), tabla ✗ | kasa, Račun izdat | ne |
| 2 | **Displej za kupca** (stavke, ukupno, QR, IPS) | Teron | PLANNING 22 | kasa, drugi ekran | ne (`receipt.render`) |
| 3 | **Kartični terminal + IPS QR** (iznos ide na terminal, bez prekucavanja) | Teron | PLANNING 44 (Int Raster) | kasa + ADR-0008 protokol | ne, ako terminal ne menja račun |
| 4 | **SMS / Viber / WhatsApp račun** | ePOS (SMS) | PLANNING 51, čeka procenu | backend (provajder) + polje `Mobilni` | ne |
| 5 | **Popust na ceo račun** | Teron, Sparkom, ePOS | jezgro ga zna (ADR-0012: raspoređuje po stavkama), UI nema | Naplata, jedno dugme POPUST | ne (već odlučeno) |
| 6 | **Nađi račun skeniranjem PURS QR-a** (i tuđeg uređaja) | Teron | svoj QR ✓ (ADR-0008); tuđi = više kasa, odloženo | Dokumenti | ne |
| 7 | **Zalihe sa upozorenjem na minimum** | Teron, Sparkom, Galeb, ePOS | web (ADR-0024) | web; na kasi samo oznaka „malo na stanju" na pločici | ne |
| 8 | **Izveštaji po kasiru / artiklu / kategoriji, Excel mejlom** | Teron, Galeb | web (ADR-0023/0024) | web | ne |
| 9 | **A4 i PDF bez štampe** | Galeb | PLANNING 2, 27; `receipt.render` PDF postoji | kasa, Dokumenti „Sačuvaj PDF" | ne |
| 10 | **SEF e-fakture i e-otpremnice** | Teron Plus, Sparkom | PLANNING 42 (Pro) | ESIR Plus / backend | ne |
| 11 | **Web-shop i Wolt** | Sparkom, SellPos | PLANNING 47 (nije planirano) | backend | ne |
| 12 | **Više otvorenih računa** | Teron, Galeb | svesno uklonjeno (Parkiraj, 12-14) | — | — |
| 13 | **Privremeno odobrenje menadžera za kasira** | Teron, ePOS | imamo za povraćaj (PIN za izuzetke, ADR-0030) | — | — |

**Predlog za v1 posle odobrenja:** 1 (već odlučeno), 5 (jeftino, jezgro spremno), 9 (jeftino,
`receipt.render` postoji). **Za v1.x:** 2, 3, 4 po proceni provajdera i Int Rastera.
**Web:** 7, 8. **Plus/Pro:** 10, 11.

### 5c. Ono što nas čini naprednijim od upitnika, a već imamo

Spada u opis proizvoda i uputstvo, jer PURS to vidi tek ako ga napišemo: oba PFR-a sa
prebacivanjem (ADR-0011), lanac avansa sa delimičnom isporukom i Kartica avansa (ADR-0029),
predračun → račun/avans sa referencama (ADR-0032), povraćaj po redovima i količini sa
novcem „istim putem" (ADR-0025/0030), kopija umesto drugog papira (ADR-0020), vaga sa
prefiksima (ADR-0036), uvoz/izvoz artikala (ADR-0035), obuka kao režim (ADR-0038), žurnal sa
istorijom PFR-a (ADR-0011), jedna čekaonica štampe koja nikad ne blokira račun (ADR-0020).

## 6. Predlog novih PURS pitanja (uz 41–44 iz popodnevnog audita)

| # | Pitanje | Gde |
|---|---|---|
| 45 | **Podeljeno plaćanje (10 П8) kad ESIR spaja isti tip:** kasa prima Gotovina 1.000 pa Gotovina 500 i šalje PFR-u jedan `payment` Cash 1.500. Vodič za ručno testiranje traži „бар један начин плаћања поновљен на истом рачуну". Da li je spojen iznos prihvatljiv, ili test traži dva `payment` elementa istog tipa? | ADR-0027; N-B, D-23 |
| 46 | **Popust na stavku (10 П4):** TaxCore traži da `unitPrice` ne sadrži vrednost popusta, pa popust ne može u fiskalni deo. Šta znači „попуст присутан на рачуну": red ispod КРАЈ ФИСКАЛНОГ РАЧУНА, u nazivu stavke, ili je dovoljno da je cena snižena? | ADR-0012; N-A, D-22 |
| 47 | **Gotovina sa kusurom:** TaxCore kaže da je `payment.amount` ono što ostaje u kasi; primer računa u vodiču v1.17 ispisuje „Уплаћено 200,00 / Повраћај 50,10". Šta ESIR šalje kad kupac da 200 na 149,90, i ko ispisuje Повраћај? (prvo SANDBOX S40) | ADR-0021; N-E, D-24 |

## 7. Redosled do prijave (izmene u odnosu na popodnevni §5)

Redosled iz `2026-12-22-napredni-lpfr-audit.md` §5 (koraci 1–11) ostaje. Umetnuti:

- **korak 1** (odluke): + D-22, D-23, D-24 (§4), ukupno 16 redova, svaki ima predlog;
- **korak 2** (ADR Z2): + N-C, N-D, N-J kao rečenice u ADR-0011/0026; N-I u ADR-0029/0032;
  K-31 (N-G) u sekcije/README;
- **korak 3** (ADR-0020 amandman): + opis proizvoda dobija odeljak 5a (šta deklarišemo) i 5c;
- **korak 7** (table): + ono iz §3;
- **korak 10** (testovi, kad zatražiš): + N-F i SANDBOX S40 (N-E);
- **korak 11**: PURS pitanja 41–47.

## 8. Odlučeno 23.12. (iz tabele §4)

**Odluka 7, štampač: zatvorena.** Ništa automatski (ADR-0020 podešavanje „automatska kopija"
otpada). Pravilo potvrdio `fiscal-docs` (`answers/reprint-after-print-failure.md`): „uvek kopija"
je naša odluka, ne propis; Pravilnik 31/21 čl. 13 traži jedan primerak, nastavak iz bafera je i
dalje jedan primerak, ponovno slanje celog originala rizikuje drugi. Tok, isti za Račun, Avans i
Refundaciju:

1. **Nestane papir usred štampe** → dijalog `Nestalo je papira`: `KOPIJA` ili `NASTAVI ŠTAMPU`
   (aktivno kad štampač javi papir; bez statusa uvek). Tabla `S9-Prodaja-NestaloPapira`.
2. **NASTAVI ŠTAMPU** → nastavak iz bafera, greška zabeležena uz dokument; na kraju pitanje
   `Štampa je nastavljena. Ako račun nije čitav, izdaj kopiju.` `NE TREBA` / `KOPIJA`. Tabla
   `S9-Prodaja-StampaNastavljena`.
3. **KOPIJA** → КП (КР za ПР/АР) kroz PFR odmah; čip `Nije odštampan` dok kopija ne izađe.
4. **Štampač ugašen ili drugi kvar** → `Račun nije odštampan`: `ZATVORI` / `ŠTAMPAJ KOPIJU`
   (siva dok štampač ne odgovara). Tabla `S9-Prodaja-NijeOdstampan`.
5. **Poslednji dokument uvek na dohvat:** prvi red liste u Dokumentima, Avansima i biranju na
   Prodaji nosi čip `Poslednji račun` / `Poslednji avans` / `Poslednja refundacija` dok je
   pretraga prazna; otvara se kao svaki red, pa je kopija uvek jedan dodir dalje. Dugme pored
   pretrage i dugme u zaglavlju Prodaje odbijeni. Platno `1798060825-4a03`.
6. Stanje sistema dobija red `Štampač`; žuto stanje ikone na Prodaji je „Upozorenje" i pali se i
   za štampač. Zatvaranje avansa (АР + ПП u jednoj komandi): dijalog imenuje oba, Kartica avansa
   se štampa ponovo slobodno (nije fiskalna).

U ADR-0020 amandman (korak 3) i ADR-0029. PLANNING 25 zatvoren. PURS 17 i 48 ostaju otvorena.

**Odluka 8, uzorci Obuke: zatvorena (23.12.).** Nema ponovnog pokretanja obuke, ni skrivenog
prekidača, ni u test buildu. ADR-0038 ostaje kakav je: obuka samo na prvom startu, najviše 3 dana,
menadžer je može završiti ranije, posle prvog fiskalnog računa nikad više. Uzorci П7, П8, П14
nastaju na svežoj sandbox instalaciji sa test PIB-om u njena prva tri dana; upisati u plan
uzoraka (korak 10) i u ADR-0017 (redosled sandbox testova: obuka prva).

**Odluka 10, pločice: zatvorena (23.12.).** Uređuju se na kasi (tabla `S9-BrziIzbor`), kasnije i na
webu. Šire (korisnik): **podešavanja svake kase treba da budu dostupna i na webu**, ne samo
pločice; nova stavka u PLANNING za web/back office. K-18 zatvoren: ADR-0022 „samo u back
officeu" se menja u „na kasi, web kasnije".

**Odluka 12, serijski broj: zatvorena (23.12.).** Serijski broj kase i L-PFR-a daje naš licencni
server pri aktivaciji (ADR-0018 ključ po uređaju): `E-nnnnnn` za ESIR, `L-nnnnnn` za L-PFR (≤ 32
znaka, ulazi u MRC), jednom i nepromenljiv po uređaju; pre aktivacije `Nije aktivirano`. Vidljiv
samo u O programu i na Monitoru, nikad na računu. Mock `ECRS-K1-000231` se menja (E-13).

**D-25, ИБ i kodovi proizvoda: gde stoje (23.12.).** `fiscal-docs`
(`answers/ib-mrc-codes-when-assigned.md`): ИБ ESIR-a, prva dva dela MRC-a i registracioni kod
SDC Analyzer-a dodeljuju se **kad se otvori prijava** na portalu, pre uzoraka i pregleda; svaka
nova verzija koja menja funkciju ili izgled je nova prijava i novi ИБ. Nema pravila ni za ni
protiv konfiguracije. Odluka: verzija u binarnom fajlu; ИБ, kodovi i registracioni kod u
**potpisanom fajlu proizvoda vezanom za tu verziju**, uz instalaciju i preko servera ažuriranja
(ADR-0016); bez ispravnog fajla kasa ne izdaje, L-PFR ne potpisuje. Upisati u ADR-0020 (ЕСИР
број = `<ИБ iz fajla>/<verzija jezgra>`), ADR-0015/LPFR.md (MRC), ADR-0017 (registracioni
kod). N-14 i r. 18 zatvoreni. **PURS pitanje 49:** da li Tehnički tim prihvata potpisan fajl
umesto ugrađene vrednosti.

**Odluka 11, bočni meni i POVRAĆAJ: zatvorena (24.12.).** Meni **ostaje na svim ekranima,
Prodaja uključena, takav kakav jeste**; ništa se na njemu ne menja od ekrana do ekrana. Ima tri
stanja: pun (ikona + tekst), skraćen (samo ikona) i potpuno uvučen. Dok je uvučen, svaki ekran
gore u zaglavlju ima isto dugme » (dvostruka strelica udesno) koje ga vraća, kao što Prodaja već
ima; jedna univerzalna funkcionalnost, stanje se pamti na kasi. Pravilo 18 (ecrs-screens) i
ADR-0031 „Side menu" ispravljeni 24.12.; K-22 zatvoren. Dugme `POVRAĆAJ` u panelu računa u
Dokumentima ostaje kao prečica na Prodaja → Refundacija. Agentu: proveriti da sve table sa
menijem imaju tri stanja i dugme » u zaglavlju kad je meni uvučen.

**Odluka 11, dopuna (24.12.):** agent je našao da meni nije isti svuda. Korisnik: **jedan meni,
svuda isti.** Osam stavki na svakom ekranu: Prodaja, Avansi, Dokumenti, Artikli, Klijenti, Kasiri,
Izveštaji, Podešavanja; stavka `Kartica` (vodila na tablu koje nema) se briše, Kartica je tab
Podešavanja → L-PFR (ADR-0028); Prodaja dobija Kasiri i radan link Izveštaji. Iste širine (72 px
skraćen), iste visine dugmadi, start pun. Sakrivanje samo sa Prodaje (naslov `Prodaja «`); ostali
ekrani ga samo vraćaju dugmetom » u zaglavlju, sakrivanje im ne treba. Platno `1798102353-48a6`
(tri stanja na 11 komponenti), izjednačavanje menija poslato agentu.

**Odluka 14, statusi ADR-ova: zatvorena (24.12.).** ADR 0003, 0004, 0010 i 0015–0033 (22 ADR-a)
prebačeni iz „Proposed" u „Accepted 2026-12-24" u jednom prolazu, bez promene sadržaja; postojeći
„Amended" datumi ostaju. Amandmani iz ove provere (0011, 0015, 0017, 0020, 0022, 0026, 0029,
0031, 0032) idu kao datirani odeljci kad se napišu. Red 34 zatvoren.

**Odluka 15, OS i test komplet za prvu prijavu: zatvorena (24.12.).** U prijavu ESIR-a idu
Windows 10/11 i Android; u prijavu L-PFR-a Windows i Android. Linux i macOS se ne prijavljuju u
prvoj verziji (gradimo ih dalje po ADR-0003/0020, prijava kasnije kao nova verzija). Test komplet
za PURS pregled: 15″ Windows kasa 1024×768, 80 mm termalni štampač, USB čitač pametnih kartica,
naša test kartica i dodatni sertifikat za drugi uređaj. Upisati u ADR-0017 (platforme u prijavi
≠ platforme koje gradimo) i u plan prijave (korak 10). Redovi 39, L-07, L-08 zatvoreni.

**D-16, opciono polje kupca: zatvorena drugačije (24.12.).** `fiscal-docs`
(`answers/optional-buyer-field.md`): polje je oznaka dokumenta koji bliže određuje namenu računa
(`20`/`21` SNPDV/LNPDV diplomate, `30`–`33` potvrde o poreskom oslobođenju, `50`/`60` korporativne
kartice), uvek uz ID kupca. PURS pomoć za testiranje ga veže za ПП, ali vodič v1.17 tačka 17 traži
ga na svakom uzorku sa ИД купца, Предрачун i Аванс uključeni. Odluka: **polje ostaje svuda** (Račun,
Avans, Predračun; Refundacija nasleđuje original). PURS pitanje 41 se dopunjuje sa oba izvora.
Uz to korisnik menja formu Kupac: vrsta dokumenta postaje **jedan red kao OPCIONO POLJE**
(`DOKUMENT KUPCA · Izaberi ▸` → isti dijalog `Vrsta dokumenta` kao Novi klijent, 19 vrsta; na
Avansu i `BEZ DOKUMENTA`), umesto šest dugmadi + OSTALO (ADR-0021, 2026-12-08 zamenjeno). Forma:
red dokument, broj, red opciono polje, broj; važi svuda gde je forma. Poslato agentu. Upisati u
ADR-0021 (amandman), ADR-0025/0029/0032 bez promene sadržaja o polju. K-23 ostaje do odgovora PURS-a.

