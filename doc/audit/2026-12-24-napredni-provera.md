# Napredni ESIR: šta još nije definisano do kraja (24.12.2026)

Nov pun prolaz posle `2026-12-22-konacna-provera.md` (sa odlukama do 24.12. u njenom §8). Redovi
ranijih provera zadržavaju brojeve (r. xx, U-xx, N-A…N-J, D-xx). Novi nalazi su **N-K…N-R**,
nove table **U-18…U-25**, nove odluke **D-26…D-28**, nova PURS pitanja **50–51**.

**Pročitano:**
- `fiscal-docs`, novi odgovor `answers/esir-napredni-complete-requirements.md` (24.12.): 68
  numerisanih zahteva za Napredni iz vodiča v1.17, ručnog testiranja, TaxCore protokola,
  Pravilnika 31/21 (prečišćen 49/22, 57/22), Zakona i PURS help stranica, sa ponovnom proverom
  servera;
- ADR 0001–0038, `PLANNING.md` (52), `PURS-QUESTIONS.md`, `SANDBOX-TESTS.md`, `testovi/*`,
  poslednja provera;
- platno `1798143958-3535`, agent `ecrs-screens`, samo čitanje (22 komponente i `canvas.json`;
  bez rendera, `S9-*` omotači suđeni po naslovu i kodu komponenti).

**Zaključak.**
1. **Na serveru Poreske uprave nema ničeg novog.** Vodič je i dalje v1.17, ručno testiranje ima
   iste slučajeve i uslove za uzorke kao 22.12. Nepročitano ostaje: četiri korisnička uputstva
   PURS-a (stranice ne daju tekst) i sve što je iza prijave na portal.
2. **Od 68 zahteva jedan nemamo nigde** (broj drugog dokumenta na računu, N-K), **tri su
   delimična** (font teksta ispod КРАЈ, matrica referenci kao pravilo jezgra, šifre koje ne
   podržavamo: N-L, N-M, N-N). Sve ostalo ima odluku.
3. **Najveća rupa nije u odlukama nego u upisu:** 14 odlučenih stvari nije upisano u ADR-ove,
   PURS pitanja 41–47 i 49 nisu u `PURS-QUESTIONS.md`, sandbox test S40 nije u
   `SANDBOX-TESTS.md` (§2).
4. **Platno:** od U-01…U-17 zatvoreno je 5, delimično 6, bez table 6; uz to 8 novih stvari bez
   table, najvažnije izgled nefiskalnih dokumenata (КП, КР, РП, РР, ОП, ОР) (§3).
5. **Ne postoji uopšte:** četiri uputstva, 15 uzoraka, testovi sa PURS slučajevima; i sve van
   softvera (pravno lice, portal, sandbox nalog, kartice).

## 1. Novi nalazi iz dokumenata Poreske uprave

Br. = broj zahteva u `esir-napredni-complete-requirements.md`.

| # | Nalaz | Izvor (br.) | Kod nas | Uraditi | Pr. |
|---|---|---|---|---|---|
| **N-K** | **Broj drugog dokumenta na računu.** Ako kupac uz fiskalni račun dobija i drugu fakturu ili sličan dokument (e-faktura, otpremnica), fiskalni račun nosi njegov broj ili drugu oznaku | Pravilnik čl. 11 st. 2–3 (44) | nema ni u jednom ADR-u ni na platnu; pomenut samo u `answers/proforma-print-content.md` | **D-26** | P1 |
| **N-L** | **Tekst ispod КРАЈ u drugačijem i manjem fontu** od podataka računa | Pravilnik čl. 12 st. 2 (43) | ADR-0032 r. 132 to kaže za predračun; ADR-0020 r. 754 („Advertising text … below the end line") i A2 (tekst firme) ne; na 58 mm račun već ide manjim fontom, pa treba još manji ili drugi | rečenica u ADR Z2 i ADR-0020 „Printer types": sve ispod КРАЈ (tekst firme, `Последњи аванс`, `Аванс за`, `Уплаћено дана`, `Промет без накнаде`, `Важи до`) ide fontom B na svakoj širini; tabla pregleda (U-21) | P1 |
| **N-M** | **Matrica referenci po vrsti** (help „Референтни број"): КП samo na ПП/АП, КР samo na ПР/АР, РР samo na РП, ОР samo na ОП, ОП nikad, АП samo na АП/АР, ПП ne na ПП/ПР/АП | help (48) | pravila su rasuta po ADR-0025/0029/0032/0033/0038; nema jedne tabele ni jedne greške jezgra; tri sukoba izvora već su PURS 22, 26, 30 | jedna tabela u ADR-0011 („šta sme na šta") + greška `REFERENCE_KIND_NOT_ALLOWED`; `Štampaj ponovo` za РП ostaje naš otisak iz žurnala (nije КП) | P1 |
| **N-N** | **Šifre koje ne podržavamo:** nazivi `30:`–`34:` (nepokretnosti), kasir `10:ЈБКЈС` (prodavac korisnik javnih sredstava), avansi primljeni pre eFiskalizacije (ADR-0029 r. 836 ih ima) | vodič (60, 53) | ADR-0034 r. 123 nabraja `00`, `10–13`, `20`; `30–34` i kasir `10:` nigde | rečenica u ADR-0034 i u opisu proizvoda: ne podržavamo u v1 (maloprodaja) | P2 |
| **N-O** | **Format vremena** `dd.mm.yyyy HH:mm:ss` za sve što ESIR sam formatira (ЕСИР време, `Уплаћено дана`, `Важи до`) | Pravilnik čl. 7 (39) | datumi ✓ (ADR-0029, 0032); pravilo nije upisano za `receipt.render` | rečenica u ADR-0020 | P2 |
| **N-P** | **Elektronska dostava svake vrste koju podržavamo**, kroz svaki kanal koji deklarišemo | ručno testiranje (34) | samo sa Naplate; D-19 i dalje čeka, U-13 bez table | zatvoriti D-19 | P1 |
| **N-Q** | **Lokalna kopija Pravilnika 31/21 je zastarela** (nema čl. 2a, čl. 11 st. 4–5, čl. 13 st. 2) | fiscal-docs | `sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt` | `fiscal-docs`: zameniti prečišćenim tekstom | P2 |
| **N-R** | **Četiri PURS uputstva nisu pročitana** (obnova bezbednosnog elementa 10377, poreske oznake za produkciju 8067, PURS Android ESIR 8061, povraćaj PDV stranom putniku 9651) | fiscal-docs | — | preuzeti ručno (PDF) u `sources/`, pa `fiscal-docs` | P2 |

**Provereno i pokriveno** (novo u listi, ali ADR ga već ima): PIB kupca pravnog lica (ADR-0021);
napomena „plaćeno avansom" i `Последњи аванс` (ADR-0029 r. 534); stavke `10:`–`13:` i rok
„naredni radni dan" (ADR-0029); poništavanje sa `10:<naš PIB>` (ADR-0025); КР sa potpisom
(ADR-0025, 0033); korporativna kartica samo ПП i mesečna ПР sa `60:` (ADR-0021); jednonamenski
vaučer po jednoj stopi (ADR-0021 r. 284); promet bez naknade sa `00:` i napomenom (ADR-0021
r. 259); obuka ОР samo na ОП (ADR-0038); stope samo iz `/status` (ADR-0011).

**Nije zahtev, iako je agent platna to naveo kao manu:** izvoz ili štampa žurnala (vodič traži
pretragu i 30 dana, 27); podešavanje pisma (dovoljan je `Accept-Language`, N-J).

## 2. Odlučeno, a nije upisano

| # | Šta | Odluka od | Gde treba da stoji | Stanje |
|---|---|---|---|---|
| 1 | Režim ograničenja plaćanja (A1) | 22.12. | ADR Z2 + ADR-0021/0030 | samo red u tabeli ADR-0020 r. 166 |
| 2 | Tekst firme ispod КРАЈ (A2), Prvi start kao tok (A4) | 22.12. | ADR Z2, amandman ADR-0020 | nema |
| 3 | `messages` PFR-a (N-C) | 22.12. | ADR-0011 | nema |
| 4 | 250 stavki i dužine polja (N-D) | 22.12. | ADR-0011/0026, ADR-0034 (naziv) | nema |
| 5 | `Accept-Language` (N-J) | 22.12. | ADR-0011 | nema |
| 6 | ЕСИР време samo na АП (N-I) | 22.12. | ADR-0029, ADR-0032 | nema |
| 7 | ЕСИР број `<ИБ iz potpisanog fajla>/<verzija>` (D-25) | 23.12. | ADR-0020, 0015, 0016, 0017 | nema |
| 8 | Serijski `E-nnnnnn` / `L-nnnnnn` (odluka 12) | 23.12. | ADR-0018, ADR-0015 | nema |
| 9 | Obuka samo na svežoj instalaciji, uzorci П7/П8/П14 (odluka 8) | 23.12. | ADR-0017 | nema |
| 10 | Platforme u prijavi: Windows + Android (odluka 15) | 24.12. | ADR-0017 (r. 140 još kaže Linux) | nema |
| 11 | Forma Kupac: red `DOKUMENT KUPCA` + `OPCIONO POLJE` (D-16) | 24.12. | ADR-0021 | na platnu ✓, upisano 24.12. (amandman „the Kupac form“) |
| 12 | Štampač: papir, kopija, čip `Poslednji račun` (odluka 7) | 23.12. | ADR-0020 ✓ (amandman 23.12.), ADR-0029 | ADR-0029 nema |
| 13 | PURS pitanja 41–47, 49 (D-21) | 22.–23.12. | `PURS-QUESTIONS.md` | upisano samo 48 |
| 14 | Sandbox test S40 (gotovina sa kusurom, N-E) | 22.12. | `SANDBOX-TESTS.md` | nema |
| 15 | `Šalji račune mejlom` zaostao (K-31) | 22.12. | `sekcije/README.md` | nije proveravano ponovo |

## 3. Platno

### 3a. U-01…U-17 danas

| Red | Stanje | Šta fali |
|---|---|---|
| U-03 Račun, U-04 Naplata elektronski, U-09 opciono polje, U-10 Izmena, U-16 Artikli | **zatvoreno** | `S9-Naplata-Oba` više nije prazna; dijalog „Tekst ispod računa" samo u kodu; na Artiklima nema napomene „oznake iz PFR-a" |
| U-01 Prvi start | delimično | korak 1, start obuke, probna štampa, ZAVRŠI |
| U-08 Stanje sistema | delimično | red Štampač dodat; fale Kartica/PIN, Iščitavanje, tabla za 1100 |
| U-11 Finansijski i Presek | delimično | 5 od 7 načina, bez Promet / Avans, Presek samo danas; `S9-IzvFinansije` skroluje (pr. 27) |
| U-12 Obuka | delimično | tabla ОР; POVRAĆAJ na ОП vodi na običnu Refundaciju |
| U-15 količina | delimično | `fmtQty` briše nule; pregled u `PC-Racuni` bez jm i oznake |
| U-17 linkovi | delimično | `S9-Racuni-AvansiAP` (ne postoji) u `Main:4044`, `PC-NovaUplata:28,123` |
| U-02 Podešavanja → Kasa | **nema** | tab |
| U-05 Račun izdat | **nema** | samo toast |
| U-06 Naplata u režimu ograničenja | **nema** | ni tabla ni kod |
| U-07 Poreske stope na zahtev | **nema** | ni tabla ni put |
| U-13 `Pošalji mejlom` u Dokumentima | **nema** | čeka D-19 |
| U-14 O programu | **nema** | `XXXX/1.0.3`, `ECRS-K1-000231` umesto `<ИБ>/<verzija>` i `E-nnnnnn`; pregled kopije piše `ЕСИР број: 123/1.0` |

Odluke 23.–24.12. na platnu odgovaraju (papir, čip, Štampač, Brzi izbor, jedan meni, forma Kupac).

### 3b. Novo: zahtevi bez table

| # | Zahtev (br.) | Platno | Treba |
|---|---|---|---|
| **U-18** | „ОВО НИЈЕ ФИСКАЛНИ РАЧУН" duplim slovima na КП, КР, РП, РР, ОП, ОР (41) | nema pregleda nijedne od ovih vrsta | pregled računa po vrsti (ekran = papir), bar po jedna tabla |
| **U-19** | ЕСИР време na АП (51) | samo u dijalogu datuma, ne u pregledu | red u pregledu АП |
| **U-20** | Broj drugog dokumenta (44) | nigde | po D-26 |
| **U-21** | Tekst ispod КРАЈ manjim i drugim fontom (43) | pregledi ga ne prikazuju; tab Račun ga crta kao Inter 16 | prikaz u pregledu i na tabu Račun |
| **U-22** | Promena poreskih stopa (64) | samo rečenica u zameni kartice | poruka „Poreske stope su promenjene od …" (uz U-07) |
| **U-23** | Netačno vreme (L-PFR staje na ±15 min, ADR-0015) | ništa | red u Stanju sistema i poruka |
| **U-24** | ПП posle avansa i Kartica avansa (52) | blok `Последњи аванс` samo u kodu (`Main:3943`); Kartica je dugme bez pregleda | dve table |
| **U-25** | Mesečna ПР korporativne kartice (57); jednonamenski vaučer (58) | bez table i toka | PLANNING 20 (odloženo); poruke vaučera iz ADR-0021 r. 284 nisu nacrtane |

Sitno: `Prijava:52` Odjava 44 px; tekst ispod 14 px na sedam komponenti (E-19, bez promene).

## 4. Odluke koje čekaju

| # | Odluka | Predlog |
|---|---|---|
| D-17 | `/api/v3` našeg L-PFR-a na LAN adresi | podesivo, podrazumevano `127.0.0.1` + LAN uključeno |
| D-18 | Brisanje audit paketa | tek posle proof of audit |
| D-19 | Elektronska dostava ostalih vrsta (N-P, U-13) | `POŠALJI MEJLOM` na svakom dokumentu u Dokumentima |
| D-20 | Šifra „nema licence" na `/api/v3` | `2400` + opis u uputstvu, do odgovora PURS-a |
| D-22 | 10 П4 popust: deklarisati? | ne deklarisati u prvoj prijavi |
| D-23 | 10 П8 podeljeno plaćanje uz spajanje istog tipa | deklarisati, opisati, PURS 45 |
| D-24 | Gotovina sa kusurom ka PFR-u | ostaje „što ostaje u kasi" do S40 |
| **D-26** | **Broj drugog dokumenta na računu (N-K)** | jedno opciono polje `Broj dokumenta` u formi Kupac (do 50 znakova), štampa se ispod КРАЈ kao `Документ: …`; ne šalje se PFR-u. Alternativa: ne u v1, uz PURS 50 |
| **D-27** | **Račun izdat (U-05): ekran ili toast** | ekran samo kad ima elektronskog računa, `messages` PFR-a ili kad štampa ne radi; inače toast kao danas (predlog iz 22.12. §3, nepotvrđen) |
| **D-28** | **Presek: Promet / Avans i 7 načina (U-11)** | jedna tabela sa kolonama Promet · Avans · Ukupno, period Od–do i na Preseku |

**Nova PURS pitanja:** **50** obuhvat čl. 11 st. 2–3: koji je „сличан документ" (otpremnica,
e-faktura sa SEF-a, interna faktura) i gde na računu stoji broj. **51** matrica referenci protiv
Pravilnika čl. 11 st. 1 tač. 5 i vodiča 9.3 (dopuna pitanja 22 i 30).

## 5. Ne postoji uopšte

| Šta | Zahtev | Stanje |
|---|---|---|
| Opis proizvoda, korisničko, instalaciono i konfiguraciono uputstvo, na srpskom | 3, 4, 5 | nijedno; sekcije Artikli, Kasiri, Klijenti, Avansi, Računi su polazni tekst; poglavlje o tri zabranjene funkcije ne postoji |
| Deklaracije upitnika (tip, instalacija, OS, test komplet, širine, dostava, opcione stavke) | 6 | odlučene, nigde popisane kao odgovor |
| 15 uzoraka računa sa uslovima iz ručnog testiranja | 66, 67 | 8/15 sa zahtevom, 0 sa opcionim poljem, 0 slika; čeka sandbox nalog |
| Testovi sa PURS slučajevima (N-F): GTIN, 7 načina plaćanja, 5 primera zaokruživanja, 3 decimale, V-PFR potpis, „duplo" za 5 vrsta | 24, 19, 29, 67 | pišu se kad zatražiš |
| Van softvera: pravno lice, portal, sandbox nalog, test kartice, odgovori PURS-a | 2 | bez pomaka; jedino što stvarno blokira prijavu |

## 6. Redosled

1. Odluke iz §4 (10 redova, svaki ima predlog).
2. Upis iz §2 u jednom prolazu: ADR Z2, amandmani 0011, 0015–0018, 0020, 0021, 0029, 0032, 0034;
   PURS pitanja 41–47, 49–51; S40. Uz to N-L, N-M, N-N, N-O.
3. Table: U-18, U-06 + U-02, U-07 + U-22, U-05, U-11, U-01, U-14, pa ostalo iz §3.
4. Uputstva i deklaracije (§5), posle table Prvi start (osnova instalacionog uputstva).
5. Testovi i uzorci, kad zatražiš i kad stigne sandbox nalog.

## 7. Odlučeno 24.12. (iz tabele §4)

**D-17, L-PFR na mreži: zatvorena.** `/api/v3` sluša lokalno i na mrežnoj adresi uređaja, port
**7711** kao početna vrednost, podesiv u Monitoru (polje `Port`); `Dostupan na mreži` uključen
posle instalacije (moja pretpostavka, korisnik nije prigovorio); Monitor ispisuje adrese
(`Na ovom uređaju`, `Na mreži`); zauzet port je greška, ne bira se drugi; `/mgmt/v1` ostaje samo
lokalno. Naš ESIR zove `127.0.0.1:7711`. „Samo sa našim ESIR-om" ostaje pravilo licence (D-20),
protokol nema prijavu ESIR-a. Upisati u ADR-0015.

**D-18, audit paketi: zatvorena.** Po upitniku: brišu se tek na proof of audit, odmah posle
toga, bez dužeg čuvanja; status 4 samo označava „primljen". Ispraviti ADR-0015 „Retention" i
LPFR.md §5, §8. PURS 13 ostaje kao potvrda.

**D-19, elektronska dostava: zatvorena.** Svaki dokument mora da ima elektronsku dostavu, i
onaj koji dodamo kasnije (ADR-0021 amandman 24.12.). Ista procedura kao na Računu za Avans,
Predračun i Refundaciju; naknadna dostava je kopija, modal Kopija dobija isti red; predračun
kroz ŠTAMPAJ PONOVO. Slanje preko našeg servera sa jedne adrese. Platno: predato agentu.
Otvoreno za server (u PLANNING): adresa pošiljaoca i ime firme, odgovor na e-mail firme,
provajder, ograničenje po kasi, lični podaci, šta radi ESIR bez veze sa serverom.

**D-20, šifra „nema licence": zatvorena.** Na `/api/v3` ostaje zvanična `2400` („Not configured",
TaxCore *Status and Error Codes*), u statusu i na odbijen zahtev za potpis ili PIN. Razlog
(`LICENSE_EXPIRED`, nije aktivirano) ide našim kanalom `/mgmt/v1`, koji čitaju Monitor i naš
ESIR (ADR-0015, ADR-0018); tako rade i drugi L-PFR-ovi (`answers/lpfr-admin-channel-other-vendors.md`).
Uputstvo L-PFR-a: `2400` se javlja i kad L-PFR nije aktiviran ili licenca ne važi. Sopstvena
šifra u `gsc` (npr. `9401`, dozvoljena po 18 П1 ako je u uputstvu) je moguća, za sada se ne
uvodi; vratiti se na nju kad ESIR i L-PFR budu na različitim uređajima, jer je `/mgmt/v1` samo
lokalan. PURS 5 i 6 ostaju.

**D-22, popust na stavku: zatvorena drugačije od predloga.** Korisnik: popust **deklarišemo**
(10 П4); nedeklarisana funkcija nije prihvatljiva, a vodič (deo 10) ionako traži da su sve
operativne funkcije deklarisane i opisane u uputstvu. Funkcija na kasi ostaje kakva jeste
(procenat ili RSD po jedinici). Popust se ponovo štampa: odluka A2 od 22.12. („bez napomene o
popustu") se povlači za ovaj slučaj. `fiscal-docs` (`answers/line-discount-and-zero-price.md`):
mesto i tekst nisu propisani, primera u vodiču nema, polja za popust u protokolu nema; test
traži samo da je popust „присутан на рачуну". Predlog (čeka potvrdu): redovi ispod КРАЈ
ФИСКАЛНОГ РАЧУНА kao do 22.12. (ADR-0012 r. 63), samo na računu sa popustom. **Cena 0,00:**
propisi ne kažu ni da sme ni da ne sme; predlog (čeka potvrdu): jezgro ne dozvoljava popust
koji cenu svodi na 0,00, davanje bez naplate ide kroz BEZ NAKNADE (ADR-0021). Novo: sandbox
test (stavka 0,00 i račun 0,00) i PURS pitanje 52 (mesto popusta, popust 100 %); pitanje 46 se
dopunjuje.

## 8. Odlučeno 25–26.12. (platno, §3)

- **Elektronska dostava do kraja (D-19):** obuka (ОП, ОР) i РР imaju isti red; otkazan predračun
  ima `POŠALJI MEJLOM` pored `ŠTAMPAJ RR`. Obuka nema kopiju (ADR-0038), pa u obuci nema ni
  kopije za potpis kod gotovinske refundacije.
- **Ograničeni načini plaćanja (A1, U-02, U-06):** prekidač se zove `Ograničeni načini plaćanja`
  (ne „Ugostiteljstvo i pekara"), sa redom `Obavezno za ugostiteljstvo i pekare. Kartica, ček i
  instant se unose kao gotovina.` **Nema taba Kasa:** prekidač i `Povraćaj drugim načinom` (sa PIN-om
  za izuzetke, unos dva puta) su u Podešavanja → Račun; ADR-0030 još kaže „Podešavanja → Povraćaj".
  U tom načinu se svuda (Naplata, uplata avansa, refundacija, poništavanje) nude samo Gotovina,
  Prenos, Vaučer, Drugo; `BEZ NAKNADE` ostaje na Naplati; `Povraćaj drugim načinom` je tada
  onemogućen. Dokument plaćen karticom, čekom ili instant pre uključivanja: kasa pita `Povraćaj
  samo kao gotovina` (`ODUSTANI` / `NASTAVI`), iznos ide kao gotovina, pristanak ide u dnevnik
  promena (ko, kada). Bez pitanja za PURS.
- **Bez naknade na refundaciji:** nema dugmeta; original određuje. Refundacija i poništavanje
  računa izdatog bez naknade idu kao original (`00:`, Drugo bezgotovinsko, bez novca, bez kopije
  za potpis). `answers/free-supply-when-and-refund.md`. Novo PURS pitanje **53**: osnovica
  besplatnog prometa (Zakon o PDV čl. 18: nabavna cena; primer u vodiču: puna prodajna cena).
- **Poreske stope (U-07, U-22):** dijalog `Poreske stope` iz Stanja sistema i Podešavanja →
  Fiskalni procesor. Poruka o promeni je naš dizajn, propisi je ne traže ni ograničavaju
  (`answers/tax-rate-change-notification.md`): najava `Poreske stope se menjaju od …` od trenutka
  kad kasa sazna, posle `ZNAM` ponovo za 5 dana, u poslednjih 5 dana svakog dana pri prvom
  uključenju; na dan promene jednom `Poreske stope su promenjene od …`. Po kasi, ne po kasiru.
- **D-22 zatvorena do kraja (26.12.):** popust se štampa ispod КРАЈ ФИСКАЛНОГ РАЧУНА, red po
  sniženoj stavci i `Ukupan popust`, samo na računu sa popustom (vraća se ADR-0012 r. 63). Cena
  0,00 **ostaje dozvoljena** (propisi je ne zabranjuju; korisnik: što nije zabranjeno, dozvoljavamo);
  sandbox test stavke 0,00 i računa 0,00; uputstvo: besplatna roba ide kroz BEZ NAKNADE.
- **Novo iz `answers/receipt-discount.md`:** duvanski proizvodi ne smeju ispod deklarisane cene
  (Zakon o duvanu čl. 67 st. 3), važi i za popust na stavku: treba oznaka artikla „bez popusta".
  Popust na ceo račun: čeka odluku (predlog: samo procenat, isti na sve stavke).
- **Opšte pravilo (korisnik, 26.12.):** kasa sprovodi ono što propisi o fiskalizaciji traže od
  kase. Zakone koji obavezuju prodavca u prometu (npr. Zakon o duvanu, PDV tretman popusta od
  100 %) kasa ne sprovodi: samo upozorava i opisuje u uputstvu. Analogija: automobil može 200 km/h,
  čita znake i upozorava na prekoračenje, ali ne usporava. Upisati kao opšte pravilo u
  `central-adr.md`. Posledica: nema oznake „bez popusta" kao obaveze (PLANNING, kao kasnija pogodnost).
- **Popust na ceo račun:** samo procenat, primenjuje se posle popusta stavke (15 % pa 10 % =
  × 0,85 × 0,90), štampa se kao poseban red `Popust 10% na ceo račun` ispod КРАЈ, uz redove
  popusta po stavci i `Ukupan popust`. Iznos u RSD na ceo račun: kasnije.
- **Ograničeni način, izgled (26.12., menja gornji red o četiri dugmeta):** ekran je isti kao
  obična Naplata. `GOTOVINA` je uvek pored `C`, `KARTICA` iznad, pored `OSTALO`, na svim mestima
  plaćanja (i na isplati refundacije; ADR-0025 „GOTOVINA is the first offer" važi za iznose, ne za
  mesto tastera). U ograničenom načinu taster je `KARTICA · kao gotovina` i unosi gotovinu;
  `OSTALO` nudi Prenos, Vaučer, Drugo, Bez naknade. Gornji red (ukupno + NAPLATI + korpa) je jedna
  kartica. Korpa i dugme kupca su ispod displeja (platno `5df0`, 26.12.); displej 66 px, bez reda `Preostalo`.

## 9. Odlučeno 27.12. (iz tabele §4)

- **D-23, podeljeno plaćanje: zatvorena drugačije od predloga.** Korisnik: kasa više ne sabira
  uplate istog načina; svaka uplata je svoj red na ekranu, na računu i ka PFR-u (ADR-0027,
  dopuna 27.12.). Kusur se i dalje računa iz ukupne gotovine (račun 1.000: gotovina 100 + 200,
  kartica 800 prolazi uz kusur 100, kartica 1.000 prolazi uz povraćaj 300, kartica 1.001 ne
  prolazi). `fiscal-docs` (`answers/split-payment-and-change.md`): ponovljen način je dozvoljen
  (vodič 10 П8) i ručni test ga traži; pravilo o kusuru nije ni propisano ni zabranjeno. PURS
  pitanje 45 otpada. Otvoreno u D-24: koji red gotovine se umanjuje za kusur i da li se red od
  0,00 šalje.
- **D-24, gotovina sa kusurom: zatvorena (27.12.).** Korisnik: sve računanje uplata ostaje po
  zbiru načina (preostalo, kusur, granice povraćaja, izveštaji); redovi se prikazuju zbog
  pravila o ponovljenom načinu. Kusur se oduzima od gotovine zbirno, ne od jednog reda; red
  gotovine od 0,00 se ne šalje. PFR dobija uplate kako su otkucane, red po red; samo kad ima
  kusura, gotovina ide kao jedan red sa iznosom koji ostaje u kasi (ili nijedan, ako ne ostaje ništa). Kako PFR štampa `Уплаћено` /
  `Повраћај`: test kartica (PURS pitanje 47 iz audita 22.12.).
- **D-26, broj drugog dokumenta: zatvorena (27.12.).** Korisnik: jedno opciono polje `Napomena`
  u prozoru kupca (slobodan tekst, do 50 znakova, bez obaveznog kupca), štampa se ispod `КРАЈ
  ФИСКАЛНОГ РАЧУНА` manjim fontom, ne šalje se PFR-u (ADR-0021, dopuna 27.12.). `fiscal-docs`:
  čl. 11 st. 2–3 ne misli na avans; predračun ima svoja pravila; `Реф. број` i opciono polje
  kupca ne mogu da prime broj otpremnice ili fakture; mesto i oznaka nisu propisani. Da li red
  ispod КРАЈ ispunjava st. 3: PURS pitanje 50 (upisano).
- **D-27, Račun izdat: zatvorena po predlogu (27.12.).** Ekran `Račun izdat` samo kad ima
  elektronskog računa, `messages` PFR-a ili kad štampa ne radi; inače kratka poruka kao danas,
  sa kusurom kad ga ima (ADR-0021, dopuna 27.12.).
- **D-28, Presek: zatvorena drugačije od predloga (27.12.).** Korisnik vraća **Dnevni izveštaj**
  po uzoru na stare fiskalne kase: zatvara stanje (od prethodnog do sada), čuva se i štampa
  ponovo; `Presek stanja` isto to bez zatvaranja. Sadržaj: datum, sve poreske oznake i stope
  (i nekorišćene, 0,00), promet i porez po oznaci, prvi i poslednji račun, 7 načina plaćanja
  Promet · Avans · Ukupno. Bez broja izveštaja, bez blokade kad se preskoči, lako vidljiv i
  dostupan. Period Od–do na Preseku otpada. ADR-0024, dopuna 27.12. (menja odluku od 11.12.).

## 10. Upis iz §2 (27.12.)

Upisano: red 3, 4, 5 (ADR-0011; ADR-0034: naziv artikla najviše 48 znakova, korisnik 27.12.), 6 (ADR-0029, ADR-0032), 7
(ADR-0020, 0015, 0016, 0017), 8 (ADR-0018, ADR-0015), 9 i 10 (ADR-0017), 12 (ADR-0029), 13 (PURS
41–44, 47, 49, 51; 45 je otpalo po D-23, 46 je postalo pitanje 52), 14 (kao SANDBOX test 54, jer
je broj 40 zauzet). **Nije upisano:** red 1 i 2 (novi ADR „Kasa, Račun i Prvi start" i amandman
ADR-0020 za tekst ispod КРАЈ i Prvi start) i red 15 (K-31, čeka proveru table Klijenti).
Dopuna istog dana: redovi 1 i 2 upisani kao **ADR-0039** (Podešavanja → Račun i Prvi start), uz
pokazivače u ADR-0020 i ADR-0030. Red 15 (K-31): nijedna tabla više ne crta `Šalji račune
mejlom`; u dnevnik tabli dopisana napomena.

