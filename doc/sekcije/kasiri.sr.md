# Kasiri: šta sekcija sadrži

- Status: odlučeno i nacrtano, 2026-12-12 (ADR-0023 i ADR-0020 su još predlozi)
- Za: svakog ko pregleda sekciju, i agenta koji je programira
- Kanvas: „ECRS · Mali 1024×768 (15″)“, stranica **Kasiri** (mala ikonica za informacije ispred naslova stranice otvara ovaj tekst, u režimu Play)

Ovo je pregled sekcije Kasiri, tačku po tačku. Svaka tačka kaže šta korisnik može da uradi,
pravila, gde je to odlučeno, gde je nacrtano i koji issue to gradi. ADR-ovi su izvor istine: ako se
ovaj tekst i ADR ne slažu, važi ADR, a ovaj tekst se ispravlja.

Za pregled: čitajte tačku po tačku i napišite šta nedostaje ili je pogrešno uz broj tačke
(komentar na tabli na kanvasu, ili u četu). Izmena se prvo odluči, pa se upiše zajedno u ADR,
na kanvas i u ovaj tekst.

## 1. Otvaranje Kasira

- **Šta korisnik može:** da otvori Kasire iz menija, da bi uređivao kasire (Menadžer) ili video
  svoje podatke (Kasir).
- Kasiri imaju dva ekrana: listu (tačka 2) i jednu formu kasira (tačke 5 do 7). Novi kasir,
  izmena kasira i podaci Kasira o sebi su sve ta jedna forma.
- Stavka menija `Kasiri` je **uvek tu**, i dok je prijava isključena. Podešavanja nemaju Kasire.
- **Prijava isključena:** Kasiri odmah otvaraju listu, bez PIN-a.
- **Prijava uključena:** Menadžer dobija listu, Kasir dobija svoju formu (`Moj nalog`, tačka 7).
  Kada niko nije prijavljen, Kasiri prvo traže PIN, da bi znali šta od ta dva da pokažu. To je
  tastatura sa ekrana `Prijava`; nema svoju tablu na stranici Kasiri.
- Prečica iz zaglavlja ekrana prodaje može da dođe kasnije.
- Odlučeno: ADR-0023 „Login is needed only for the sale screen“, „The menu item Kasiri“, „Kasiri
  has two screens“. Nacrtano: table **Kasiri**, **Kasir**, **Prijava kasira** (tastatura, na
  stranici Prodaja). Gradi: još nema issue-a.

## 2. Lista kasira (samo Menadžer)

- **Šta korisnik može:** da vidi sve kasire radnje; da otvori jednog i izmeni ga; da doda novog.
- Zaglavlje: `Prijava kasira` (prekidač za prijavu, tačka 3) pored `NOVI KASIR`.
- Kolone: `Ime i prezime`, `Ime na računu`, `Nivo`, `Poslednja prijava`, `Status`, i olovka.
  Kasir koji se nikad nije prijavio ima `—` pod `Poslednja prijava`.
- Red neaktivnog kasira je siv, sa statusom `Neaktivan`.
- **Pretraga** po imenu (`Ime kasira`). **Filter** `Status:` `Svi`, `Aktivni`, `Neaktivni`, svaki sa
  svojim brojem. To je naša padajuća lista, ne sistemski `<select>`; dodir van nje ili Esc je
  zatvara. Pored njih: `N kasira · M aktivnih`.
- Dodir na red, ili na njegovu olovku, otvara `Izmeni kasira`; `NOVI KASIR` otvara istu formu,
  praznu.
- Lista ne prikazuje sate, račune ni promet: izveštaji po kasirima su samo na webu (tačka 11).
- Poruke iznad liste: upozorenje za PIN 1111 (tačka 4), zašto prijava ne može da se uključi
  (tačka 3), a posle čuvanja `Kasir <ime> je dodat. Prijavljuje se PIN-om na ekranu prodaje.`
  ili `Kasir <ime> je izmenjen.`
- Tekst ispod liste kaže šta prijava radi u trenutnom stanju (tačka 3).
- Odlučeno: ADR-0023 „Kasiri page (Menadžer only)“, „The till has no reports by cashier“.
  Nacrtano: tabla **Kasiri**. Gradi: još nema issue-a.

## 3. Prijava kasira: prijava uključena ili isključena

- **Šta korisnik može:** da uključi ili isključi prijavu kasira za celu radnju.
- Prekidač `Prijava kasira` u zaglavlju liste, pored `NOVI KASIR`. **Podrazumevano isključen.**
- **Uključena:** ekran prodaje počinje prijavom PIN-om, i svaki račun pamti kasira. Listu vidi samo
  Menadžer, pa samo Menadžer može da isključi prijavu. Poslednji aktivni Menadžer ne može da se
  učini neaktivnim. Poruka kada se uključi:
  `Prijava kasira je uključena. Ekran prodaje počinje prijavom PIN-om.`
- **Isključena: kasa radi kao da kasiri ne postoje.** Svako otvara svaki ekran, ništa ne traži
  PIN, računi nemaju kasira, ništa se ne beleži, i nema izveštaja po kasirima. Kasiri se čuvaju i
  vraćaju se kada se prijava ponovo uključi. Poruka:
  `Prijava kasira je isključena. Kasa radi bez kasira: računi nemaju kasira i ništa se ne beleži.`
- **Za uključivanje treba bar jedan aktivan Menadžer.** Bez njega prekidač je neaktivan i lista
  kaže `Za uključivanje prijave uključite ili dodajte bar jednog aktivnog menadžera.`
- Svaka promena ovog podešavanja se čuva sa vremenom i korisnikom koji ju je napravio; izveštaj na
  webu po tome pokazuje kada je prijava bila isključena. Kasa ne prikazuje te promene.
- Odlučeno: ADR-0023 „Cashier login is a shop setting, on or off“. Nacrtano: table **Kasiri**,
  **Kasiri · jedini menadžer je neaktivan**. Gradi: još nema issue-a.

## 4. Početni kasir Menadžer

- **Jedan kasir uvek postoji**, napravljen zajedno sa radnjom: ime `Menadžer` (i na računu), nivo
  Menadžer i PIN `1111`. To je prvi korisnik iz ADR-0020 („nikad ESIR bez menadžera“).
- Zato uključivanje prijave ne traži nijedan dodatni korak. Ostali se zatim dodaju u Kasirima.
- Menadžer može kad god hoće da promeni njegovo ime i PIN. Dok aktivan kasir još ima PIN `1111`,
  lista upozorava: `<ime> još koristi početni PIN 1111. Promeni ga u izmeni kasira.`
- Nova kasa prikazuje samo ovog kasira, prijavu isključenu i upozorenje za PIN.
- Odlučeno: ADR-0023 „One cashier always exists“, ADR-0020 „By role“. Nacrtano: tabla
  **Kasiri · nova kasa**. Gradi: još nema issue-a.

## 5. Novi kasir i izmena kasira

- **Šta korisnik može:** Menadžer dodaje kasira (`NOVI KASIR` → `Novi kasir`) ili menja jednog
  (`Izmeni kasira`).
- Forma dolazi na mesto liste; nije prozor preko nje. Staje u 1024×768 bez skrolovanja.
  `ODUSTANI` i `SAČUVAJ`; Esc radi kao `ODUSTANI` (prvo zatvori otvorenu padajuću listu).
- `Ime i prezime`, obavezno, jedno polje (`Jovan Nikolić`).
- `Ime na računu`, obavezno, najviše 16 znakova (`Jovan Nikolić` → `Jovan N.`), sa brojačem
  `n/16`. Pored njega pregled `Na fiskalnom računu` · `Касир: Jovan N.`. Ako ostane prazno, odbija
  se na `SAČUVAJ` porukom `Upišite ime na računu`.
- `PIN (4 cifre)`, obavezno (tačka 6), sa `Prikaži` / `Sakrij` i `Novi slobodan PIN`.
- `Nivo` (`Menadžer`, `Kasir`, svaki sa redom koji kaže šta sme) i `Status`
  (`Aktivan` | `Neaktivan`) u jednom redu. `Nivo` je naša padajuća lista, ne sistemski
  `<select>`; dodir van nje ili Esc je zatvara.
- `SAČUVAJ` ostaje neaktivno dok se ne unesu ime i prezime i slobodan PIN od 4 cifre.
- **Kasa nema broj (ID) kasira.** ESIR jezgro svakom kasiru daje svoj unutrašnji ključ, i računi i
  prijave čuvaju taj ključ, ali nijedan ekran ne prikazuje broj (tačka 10).
- **Neaktivan:** kasir ne može da se prijavi. Kasiri se čine neaktivnim, nikad se ne brišu, pa
  njihovi računi i evidencija rada ostaju.
- Čuva se samo vreme poslednje izmene, bez istorije izmena.
- Izmene stižu na ostale kase i na web sinhronizacijom, u oba smera.
- Odlučeno: ADR-0023 „A Menadžer defines cashiers“, „Kasiri page (Menadžer only)“, „Kasiri has two
  screens“. Nacrtano: tabla **Kasiri** (dodir na red ili `NOVI KASIR`). Gradi: još nema issue-a.

## 6. PIN

- **Tačno 4 cifre, jedinstven u radnji** (ne po kasi, jer se kasiri sinhronizuju na svaku kasu i
  na web). Sam PIN kaže ko se prijavljuje.
- Pri svakom čuvanju (novi kasir ili promenjen PIN) PIN se proverava prema svim ostalim kasirima.
  Zauzet PIN se odbija, bez reči čiji je. Ispod polja: `Unesi PIN od 4 cifre.`,
  `PIN mora imati tačno 4 cifre.`, `PIN je slobodan.`
- `Novi slobodan PIN` upisuje napravljen slobodan PIN i prikaže ga.
- **PIN neaktivnog kasira ostaje zauzet**, pa kasir koji ponovo postane aktivan nikad ne deli PIN.
- **Dve kase bez interneta mogu da daju isti PIN.** Kada se sinhronizuju, važi izmena koja prva
  stigne na server. Drugi kasir zadržava svoj stari PIN, a njegova kasa prikazuje upozorenje da
  izabere novi (upozorenje još nije nacrtano).
- **Zaboravljen PIN:** Menadžer ga menja na webu, a novi PIN stiže na kasu sinhronizacijom; to radi
  i kada je jedini Menadžer zaboravio svoj. Na kasi može da ga promeni drugi Menadžer u Kasirima.
- 4 cifre se brzo kucaju, ali su slaba zaštita: kolega koji vidi PIN može da prodaje pod njim. Služi
  da se zna ko je radio, ne kao zaštita.
- Odlučeno: ADR-0023 „PIN: exactly 4 digits, unique in the shop“, „A forgotten PIN“. Nacrtano:
  tabla **Kasiri** (forma). Gradi: još nema issue-a.

## 7. Nivoi: ko šta menja

- Dva nivoa, `Menadžer` i `Kasir` (kasnije može još). To su uloge Manager i Cashier iz ADR-0020;
  Support nije nivo kasira.
- **Za sada se nivoi razlikuju samo u kasirima.** Kasir otvara svaki drugi ekran; šta je još samo za
  Menadžera odlučuje se kasnije (tačka 12).
- **Menadžer, novi ili drugi kasir:** sva polja mogu da se menjaju, i nivo Menadžer može da se da.
- **Menadžer, svoji podaci:** sve osim `Nivo` i `Status` (prikazani kao neaktivni, sa
  `Svoj nivo ne možeš da menjaš.` i `Sebe ne možeš da isključiš.`). Tako radnja uvek ima bar
  jednog aktivnog Menadžera.
- **Kasir, svoji podaci** (`Moj nalog`): ista forma, menja se samo PIN. Ime, ime na računu (sa
  pregledom `Касир`), `Nivo` i `Status` su samo za čitanje, sa
  `Ime i ime na računu menja samo menadžer.`, `Nivo menja samo menadžer.`,
  `Status menja samo menadžer.` Nema liste, ni spiska njegovih prijava i odjava.
- Na `Moj nalog`: `SAČUVAJ` kaže `Sačuvano · kase dobijaju izmene pri sledećoj sinhronizaciji`;
  `ODUSTANI` kaže `Izmene su poništene`.
- ESIR jezgro proverava nivo za svaku komandu; ekran samo sakriva ono što korisnik ne sme.
- Odlučeno: ADR-0023 „Cashier levels“, „Kasiri has two screens“, ADR-0020 „By role“. Nacrtano:
  table **Kasiri**, **Kasir**. Gradi: još nema issue-a.

## 8. Prijava i promena kasira

- Prijava je potrebna samo za ekran prodaje (prodaja i naplata), i za Kasire kada niko nije
  prijavljen (tačka 1).
- Numerička tastatura (1–9, 0, C, ⌫) i četiri tačke. Četvrta cifra prijavljuje, bez Enter. Pogrešan
  PIN briše tačke i prikaže `Pogrešan PIN`.
- PIN drugog kasira odjavljuje trenutnog i prijavljuje novog, u jednom koraku; isti PIN ponovo samo
  nastavlja. Ekran za prijavu pokazuje ko je prijavljen, od kada, `Odjava` i `Nastavi na prodaju`.
- Ekran prodaje i njegovo zaglavlje pripadaju sekciji Prodaja; ovde su samo zato što Kasiri koriste
  istu tastaturu.
- Odlučeno: ADR-0023 „Login on the till“, „Changing the cashier“. Nacrtano: tabla **Prijava kasira**
  (stranica Prodaja). Gradi: još nema issue-a.

## 9. Šta se čuva dok je prijava uključena

- Svaki račun pamti kasira koji ga je izdao: unutrašnji ključ i ime koje se štampa kao `Касир`.
- Svaka prijava i odjava, sa vremenom, kasom i načinom kako se završila: odjava, ili preuzimanje od
  strane drugog kasira (sa imenom). Obavezno, uvek, dok je prijava uključena. Čuva se prvo na kasi i
  sinhronizuje kao računi, pa radi i bez interneta; broj kase se čuva i kada ga nijedan ekran ne
  prikazuje.
- Iz toga web dobija radno vreme, broj računa i promet po kasiru.
- Odlučeno: ADR-0023 „What is stored“, ADR-0006. Gradi: još nema issue-a.

## 10. Kasir na računu

- Red `Касир` na fiskalnom računu je `Ime na računu` prijavljenog kasira. Kada je prijava
  isključena, računi nemaju kasira.
- Fiskalna pravila ne traže broj kasira: polje `Касир` nije obavezno, slobodan je tekst, najviše 50
  znakova, i ime je dovoljno (vodič v1.17, 16 П3). Naša granica od 16 je stroža.
- Odlučeno: ADR-0023 „A Menadžer defines cashiers“, ADR-0020 „The cashier on the receipt“,
  `answers/cashier-field.md`. Nacrtano: tabla **Kasiri** (pregled `Касир`). Gradi: još nema issue-a.

## 11. Podaci

- `cashiers`: unutrašnji ključ, ime i prezime, ime na računu, PIN, nivo, aktivan, vreme poslednje
  izmene. Pripadaju serveru, a menjaju se i na kasi, sinhronizuju se u oba smera (ADR-0006).
- `cashier_sessions`: prijave i odjave (vreme, kasa, kako se završila). Sopstveni podaci kase,
  šalju se odmah posle svakog događaja.
- Podešavanje prijave i svaka njegova promena (vreme, korisnik).
- ESIR jezgro proverava PIN (`auth.login`) i drži sesiju; kasiri se menjaju kroz `users.*`. Ekran
  samo šalje cifre i komande (ADR-0020).
- Odlučeno: ADR-0023, ADR-0020, ADR-0006. Gradi: još nema issue-a.

## 12. Nije u ovoj sekciji, ili kasnije

| Šta | Gde |
|---|---|
| Izveštaj `Rad kasira` (period, jedan ili više kasira, smene, `Bez kasira`, štampa, CSV) | web, ADR-0023, ADR-0024 |
| Kasiri na webu: dodavanje, izmena, novi PIN umesto zaboravljenog | web, ADR-0023 |
| Ekran prodaje sa prijavom, kasir u njegovom zaglavlju, prozor `Kasir` | sekcija Prodaja, ADR-0023 |
| Otvoren račun kada se kasir promeni; odjava posle neaktivnosti; smene i razduženje po kasiru | ADR-0023 Consequences, otvoreno |
| Koji drugi ekrani su samo za Menadžera; da li ostaju dozvole po kasiru iz ADR-0020 (promena cene, povraćaj) | ADR-0023 Consequences, otvoreno; PLANNING 29 b |
| Istorija izmena kasira | ADR-0023 Consequences, otvoreno, kasnije |
| Zaključavanje posle pogrešnih PIN-ova; kartice ili ključevi (RFID, iButton) | ADR-0023 Consequences i Alternatives, kasnije |
| Upozorenje kasiru čiji je PIN izgubio sukob posle rada bez interneta | ADR-0023, još nije nacrtano |

## 13. Gde je šta

| Šta | Fajl |
|---|---|
| Prijava, podešavanje, lista, forma, nivoi, pravila za PIN, šta se čuva | `doc/adr/0023-cashier-pin-login.md` |
| Uloge, prvi korisnik, kasir na računu, `auth.login`, `users.*` | `doc/adr/0020-five-parts.md` |
| Polje `Касир` u fiskalnim pravilima | `doc/fiscalization-serbia/answers/cashier-field.md` |
| Sinhronizacija kasira i prijava | `doc/adr/0006-sync-outbox-and-delta-pull.md` |
| `Rad kasira` na webu, izveštaji na kasi | `doc/adr/0024-sales-reports-and-day-closing.md` |
| Kratak pregled u jednom redu | `doc/adr/central-adr.md` „Cashiers and login“ |
| Pravila za ekrane (48 px, velika slova, boje) | `doc/adr/0031-screen-sizes-and-scaling.md`, skill `ecrs-screens` |
| Issues koji je grade | još nema (`doc/issues/`) |
| Otvorena pitanja | ADR-0023 Consequences; `doc/PLANNING.md` 29 b |
