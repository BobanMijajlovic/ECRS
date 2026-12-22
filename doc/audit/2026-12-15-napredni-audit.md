# ECRS kao ESIR klase Napredni: šta još nedostaje

Pregled od 15.12.2026. Nastavak audita od 10.12. (`2026-12-10-gap-audit.md`).

Upoređeno je:
- **Zahtevi PURS-a:** uputstvo v1.17 §7.2.3, ESIR upitnik §7.4.2, sekcije 1–17.
  Odgovor je u `fiscalization-serbia/answers/esir-napredni-class-requirements.md`.
- **Naša dokumentacija:** ADR-0001 do ADR-0036, PLANNING (40 stavki), PURS-QUESTIONS,
  SANDBOX-TESTS i svi testovi.
- **Platno** „Mali 1024×768“, verzija 1797314896-1d0e, sa 10 strana.

## Zaključak

- **Od 10.12. je rešeno:** РР (Otkaži predračun), ceo predračun, Klijenti, Artikli sa uvozom i
  izvozom, vaga, kasiri, Poništavanje, probna strana štampača i Promet bez naknade.
  Uzoraka sa sačuvanim zahtevom ima **8 od 15** (10.12. ih je bilo 4).
- **Šest obaveznih stvari za klasu Napredni još nema rešenje.**
  1. **Obuka (ОП/ОР).** Nijedan ekran ne izdaje taj račun.
  2. **Ograničenje načina plaćanja.** Nema ni ADR-a ni table.
  3. **Opciono polje kupca.** Unosi se samo `50:`, preko korporativne kartice. Svaki uzorak sa
     kupcem mora da ga prikaže, a nijedan sačuvani zahtev ga nema.
  4. **Polje za reklamu ispod КРАЈ.** Postoji samo za predračun. ADR-0020 ga daje ESIR Plus-u,
     a ESIR sekcija ne sme da zavisi od ESIR Plus-a.
  5. **Elektronski račun.** Nema ni QR-a ni linka na ekranu posle izdavanja.
  6. **Prvi start.** Nije nacrtan; iza „Podesi V-PFR“ nema ekrana.
- **Na PURS strani nema novih zahteva.** Nema novog uputstva posle v1.17 ni novih šifara kupca.
  Šifre `10:`, `11:` i `40:`, koje koristi drugi ESIR, nisu u zvaničnom šifarniku, pa
  PLANNING 26a može da se zatvori. Zakon 80/2026 uvodi zabranu rada na godinu dana ako QR nije
  iz PURS sistema. Za nas to znači test da je QR uvek tačno ono što je PFR vratio (N-15).
- **Proizvod i dalje ne postoji.** Kod, pravno lice, sandbox nalog i uputstva su isti kao
  10.12. (G-01, G-02, G-06, G-08). Pet odluka iz prošlog audita još čeka (odeljak 6).

| Oblast | ✓ | ◐ | ✗ |
|---|---|---|---|
| Upitnik 10 (operativne funkcije), obavezne stavke | 10 | 2 | 1 |
| Upitnik 11–12 (cene, porez) | 11 | 2 | 0 |
| Upitnik 16 (izgled računa) | 12 | 1 | 1 |
| Uzorci, sekcija 17 (15) | 8 | 0 | 7 |
| Ekrani ESIR sekcije iz ADR-0020 (13) | 8 | 3 | 2 |

## 1. Upitnik, samo ono što nije ✓

| Stavka | Obav. | Danas | Status | Šta fali |
|---|---|---|---|---|
| 10 П7 Isključenje kartice, čeka i instanta (unose se kao gotovina) | O | Uloga u ADR-0020; Naplata nudi svih 7 načina | ✗ | **N-02** |
| 10 П10 Elektronski **i** štampani račun | O | ADR-0020 (`receipt.render`, QR na displeju); nije nacrtano | ◐ | **N-05** |
| 10 П13 Referenca na ПП posle avansa i predračuna | O | Kroz naše lance ✓. Ručni unos ne postoji | ◐ | N-16 (opciono) |
| 11 П3 Promena cene | **N** | ADR-0012, p-12, S9-Izmena (popust) | ◐ | Na tabli potvrditi polje za cenu i dozvolu kasiru (PLANNING 29b) |
| 12 П4 Stope na zahtev | O | Samo Podešavanja → PFR veza (menadžer) | ◐ | **N-07** |
| 16 П4 ИД купца + Опционо поље купца | O | ИД ✓; opciono polje samo `50:` | ◐ | **N-03** |
| 16 П12 QR; u e-računu link | O | Štampa ✓, e-račun ✗ | ◐ | N-05 |
| 16 П14 Polje za reklamu | **N** | Samo „Tekst na dnu predračuna“ | ✗ | **N-04** |

Ostalo je ✓ kao 10.12: zabranjene funkcije, autentikacija, svih 7 načina plaćanja, GTIN,
žurnal od 30 dana, HTTP i HTTPS, uvoz i izvoz artikala, zaokruživanje, poruka „ОВО НИЈЕ
ФИСКАЛНИ РАЧУН“ i O programu.

## 2. Uzorci (15 za Napredni)

Svaki uzorak sa ID kupca mora da prikaže i **opciono polje kupca**. Sačuvani zahtevi u
`testovi/` nemaju ni jedan `buyerCostCenterId`, pa ni jedan od П1–П10 danas nije potpun.

| # | Vrsta | Zahtev u `testovi/` | Status |
|---|---|---|---|
| П1 | ПП sa kupcem | prodaja (2) | ◐ nema opciono polje |
| П2 | ПР sa kupcem | refundacija (7) | ◐ isto |
| П3 | КП sa kupcem | – | ✗ |
| П4 | КР sa kupcem | 12 | ◐ nema opciono polje |
| П5 | РП sa kupcem | predracun.md, bez JSON-a | ✗ |
| П6 | РР sa kupcem | – | ✗ |
| П7 | ОП sa kupcem | – | ✗ (nema ni ekrana) |
| П8 | ОР sa kupcem | – | ✗ (nema ni ekrana) |
| П9 | АП sa kupcem | 4 | ◐ nema opciono polje |
| П10 | АР sa kupcem | 9 | ◐ isto |
| П11 | ПП | 10 | ✓ |
| П12 | КП | r-02 | ✓ |
| П13 | РП | – | ✗ |
| П14 | ОП | – | ✗ |
| П15 | АП | 13 | ✓ |

## 3. Nedostaci i rešenja

**P0** blokira prijavu za Napredni. **P1** upitnik traži, a nije nacrtano ili odlučeno.
**P2** kvalitet.

### P0

**N-01 Obuka (G-04).**
Stanje: Računi imaju tab Obuka sa dva ОП reda, ali bez akcija („nije odlučeno“). ОР, traka na
prodaji i podešavanje ne postoje. Bez toga nema uzoraka П7, П8 i П14.
*Predlog (kao 10.12):* obuka je **režim kase** (Podešavanja → Kasa → Režim obuke), sa
ljubičastom trakom `OBUKA · računi nisu fiskalni` preko vrha prodaje.
- Svaki račun je ОП, povraćaj ОР, a kopija ostaje КП/КР.
- Ne ulazi u izveštaje, presek stanja ni lance avansa.
- Isključenje traži PIN menadžera.
- Treba novi ADR i table: prodaja u obuci, ОР iz Računa, akcije na ОП u Računima.

**N-02 Ograničenje načina plaćanja (G-05).** Pravilnik čl. 6 st. 2; 10 П7.
Stanje: samo red u tabeli uloga (ADR-0020). Nema ADR-a ni table.
*Predlog:*
- Bira se na Prvom startu, a posle toga u Podešavanja → Kasa, uz potvrdu menadžera i zapis u
  audit.
- U tom režimu Naplata nudi samo Gotovinu, Prenos, Vaučer i Drugo. Na mestu KARTICE stoji siva
  pločica „Kartica se unosi kao gotovina“, a INSTANT i ČEK nestaju iz Ostalih plaćanja.
- ADR-0030 (novac nazad istim putem) tada vraća sve u gotovini.
- Jezgro odbija `Card`, `Check` i `MobileMoney` sa kodom greške.
- Treba novi ADR (zajedno sa N-01), varijanta Naplate i test.

**N-03 Opciono polje kupca (novo).** 16 П4; uzorci П1–П10.
Stanje: obrazac Kupac ima samo vrstu i broj dokumenta. Šifre `20`, `21`, `30`–`33` i `60` ne
mogu da se unesu, a `50:` postoji samo kroz korporativnu karticu.
*Predlog:*
- U obrascu Kupac, ispod broja dokumenta, red „Opciono polje“ (nije obavezan): vrsta iz
  šifarnika v1.17 (`20` SNPDV, `21` LNPDV, `30`–`33`, `60`, uz `50` kad se ne bira kartica),
  pa broj na keypadu.
- Isto u Povraćaju, Avansu i Predračunu.
- U svaki uzorak sa kupcem dodati `buyerCostCenterId` i proveriti štampu
  (`Опционо поље купца:`).
- PLANNING 26a zatvoriti: zvanični šifarnik je potvrđen 15.12.

**N-04 Polje za reklamu ispod КРАЈ (G-10).** 16 П14, obavezno za Napredni.
Stanje: postoji samo „Tekst na dnu predračuna“. ADR-0020 opšti tekst daje ESIR Plus-u
(`receipt.footer`), a ESIR sekcija ne sme da zavisi od ESIR Plus-a.
To se sudara i sa PLANNING 40 („štampaj samo ono što pravila traže“).
*Predlog:*
- Jezgro samo ima Podešavanja → Firma → „Tekst ispod računa“, do 5 redova, za sve vrste
  računa. Tekst za predračun postaje deo te iste opcije.
- **Podrazumevano je prazno,** pa ništa preko propisanog ne štampamo dok ga firma ne upiše.
- Funkcija postoji, kako upitnik traži, a PLANNING 40 i dalje važi.
- Redosled: obavezni redovi avansa i predračuna prvo, pa tekst firme, pa `receipt.footer`
  ESIR Plus-a.

**N-05 Elektronski račun (G-14).** 10 П10, 16 П12.
Stanje: posle izdavanja nema QR-a ni linka. „Pošalji mejlom“ postoji samo u OBAVEŠTENJU KUPCU,
a Uređaji kažu „stiže kasnije“.
*Predlog za v1:*
- Posle izdavanja, pored štampe, dugme **QR NA EKRANU**: račun iz `receipt.render` sa linkom za
  proveru umesto QR-a, pa QR veliki za telefon kupca.
- E-pošta ide kasnije, preko backend-a (PLANNING 27).
- Uredba 32/21 čl. 5: u radnji je e-račun dodatak, papir ostaje (ADR-0020).
- Treba jedna tabla i usklađen tekst u Uređajima.

**N-06 Prvi start (G-11).**
Stanje: postoje Licenca, PFR veza i Nova kasa (menadžer sa PIN-om 1111), ali čarobnjak ne
postoji, a dugme „Podesi V-PFR“ nema ekran iza sebe.
PURS ga vidi kroz uputstva za instalaciju i konfiguraciju (prenosivo odobrenje).
*Predlog:* pet koraka kao 10.12:
1. Licenca.
2. PFR: L-PFR, `.p12` + lozinka + PAK.
3. Ograničenje plaćanja (N-02).
4. Prvi menadžer.
5. Probna štampa.

Uz to i stanja: nema mreže, pogrešan kod, PIB licence nije PIB kartice.

**N-07 Uzorci (G-07).** Za 7 vrsta nema zahteva: П3, П5, П6, П7, П8, П13, П14. Za 7 ih fali
opciono polje (N-03). Sledeće se piše u `testovi/uzorci/`, ali tek kad to tražite
(CLAUDE.md).

**Isto kao 10.12:** G-01 (nema koda), G-02 (pravno lice), G-06 (četiri uputstva), G-08 (TAP
sandbox, sertifikati, test kartica).

### P1

**N-08 Poreske stope za kasira (G-09).** Danas su samo kod menadžera.
*Predlog:* stavka „Poreske stope“ u bočnom meniju ili ⓘ na prodaji, samo za čitanje, iz
`taxes.current`.

**N-09 Status i problemi (G-12).**
Stanje: ikona na prodaji ima samo L-PFR, Mrežu i Sinhronizaciju. Kartica, audit, sertifikat i
štampač su na drugim ekranima ili nigde.
*Predlog:* jedna lista iz `problems.list`, sa tekstom „šta da uradim“ za svaki problem.
Dodati:
- karticu i PIN;
- audit koji nije poslat (rok od 5 dana, PLANNING 10);
- istek sertifikata (ADR-0028);
- štampač (kodovi iz ADR-0020).

**N-10 Izdavanje na V-PFR kad L-PFR ne odgovara (G-13).**
Stanje: PFR tab to obećava, ali PfrDown samo gasi NAPLATI.
*Predlog:* dijalog [IZDAJ NA V-PFR] [POKUŠAJ PONOVO], samo kad je V-PFR podešen.

**N-11 Štampač otkaže posle potpisa (G-15).**
Stanje: nacrtano samo za КР. Za ПП nema „Štampaj kopiju / Pokaži QR“.
**Protivrečnost:** ADR-0020 kaže da štampač nikad ne blokira izdavanje, a PLANNING 25 predlaže
proveru štampača pre potpisa i odbijanje. Treba odluka (odeljak 6).

**N-12 Podešavanja → Kasa (novo).** Taj tab ne postoji. Tu treba da budu Obuka (N-01),
ograničenje plaćanja (N-02), način štampe (`printer` / `electronic`, ADR-0020) i Dozvoli
podršku (G-19, nije nacrtano).

**N-13 Promena cene na prodaji (11 П3, obavezno za Napredni).** Odluka da je to deo sekcije
Račun postoji (PLANNING 29b), ali još nije zapisano gde se cena menja i ko sme. Proveriti
S9-Izmena i dopisati u ADR-0012.

**N-14 ESIR broj na uzorcima (G-17).** O programu ima `XXXX/1.0.3`, a pitanje za PURS (šta ide
pre odobrenja) još nije poslato.

**N-15 Zakon 80/2026: QR samo iz PURS sistema.** Dodati u `propisi.md` pravilo da je QR na
papiru, ekranu i u PDF-u bajt po bajt ono što je PFR vratio (`verificationQRCode`) i da vodi na
isti račun. Kopija, ponovljena štampa i e-račun nikad ne prave svoj QR. (Test se piše kad ga
tražite.)

### P2

**N-16 Ručno uneta referenca (G-16).** Prodaja po predračunu iz drugog sistema ili po starom
računu. Uputstvo kaže da je opciono, pa ne ide u v1.

Ostalo:
- Ekran kupca (PLANNING 22).
- Provera PIB-a preko interneta (PLANNING 12).
- PDF i e-pošta za predračun (PLANNING 27).
- Mesečna refundacija za korporativne kartice (PLANNING 20).
- Posebni slučajevi PDV-a (PLANNING 23).
- Dokument za jednonamenski vaučer (PLANNING 19).

**L-PFR:** ništa novo od 10.12. Sve je odlučeno u LPFR.md, ali nema koda. Odobrenje mu je
posebno i teže od ESIR-ovog.

## 4. Greške u dokumentaciji

1. `testovi/slanje.md` (redovi 6, 112) i ADR-0011 (red 77) zovu ОП „pro forma“. ОП je Obuka
   prodaja (`invoiceType` 3), a predračun je РП (`invoiceType` 1).
2. ADR-0012, red 32: promena cene je §11 **П3**, ne П1.
3. ADR-0031 i dalje u naslovu ima „tri rasporeda“; od 09.12. postoji samo 1024×768 (G-24).
4. Skoro svi ADR-ovi posle 0020 su još `Proposed` (G-24).
5. Memorija „retail first“ pominje parkirane račune, a Parkiraj je uklonjen 14.12.
   (ADR-0021, ADR-0029).

## 5. Neslaganja na platnu

1. Isti posao se zove tri imena: Povraćaj, Refundacija i Promet refundacija.
2. „Pošalji mejlom“ postoji u OBAVEŠTENJU KUPCU, a Uređaji kažu da e-pošta stiže kasnije.
3. S9-Izmena „Na isečku“ štampa napomenu o popustu ispod КРАЈ, a to se sudara sa PLANNING 40
   (ADR-0012 je to odlučio pre PLANNING 40). Treba odlučiti.
4. Ikona stanja na prodaji ne pokazuje karticu ni audit (N-09).
5. Bočni meni nije isti na svim ekranima: „Kartica“ postoji u PC-Kartica, a nema je u
   PC-Podesavanja. Tabla Kartica stoji na strani Prodaja.
6. Obuka ima ОП redove sa pravim plaćanjima, a akcije nisu odlučene (N-01).
7. Strana Komponente ima table 1366×768 i 1366×1080, a pravilo je 1024×768 (to su izvori, ne
   ekrani; ostaje kako jeste ako se tako slažete).

## 6. Vaše odluke

Iz audita od 10.12, još otvoreno:
1. Da li se prodaje bez našeg L-PFR-a dok on ne bude odobren?
2. Obuka kao režim kase (N-01)?
3. Ograničenje plaćanja na Prvom startu i u Kasi (N-02)?
4. Koji OS-ovi idu u prvu prijavu?
5. Ko je pravno lice dobavljača?

Nove:

6. Polje za reklamu: jezgro ima opciju, a podrazumevano je prazno (N-04)?
7. Elektronski račun u v1: samo QR/link na ekranu, e-pošta kasnije (N-05)?
8. Opciono polje kupca u obrascu Kupac, sa šifrarnikom v1.17 (N-03)?
9. Štampač pre potpisa: proveriti i odbiti (PLANNING 25) ili nikad ne blokirati (ADR-0020)
   (N-11)?
10. Napomena o popustu ispod КРАЈ: ostaje (ADR-0012) ili se briše (PLANNING 40)?
