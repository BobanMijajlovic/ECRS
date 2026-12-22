# Avansi: šta sekcija sadrži

- Status: odlučeno i nacrtano, 2026-12-15 (ADR-0029, ADR-0025, ADR-0032, ADR-0033, ADR-0030 još Proposed)
- Za: svakoga ko pregleda sekciju, i agenta koji je programira
- Kanvas: „ECRS · Mali 1024×768 (15″)“, strana **Avans** (meni Avansi i primeri avansa); Refundacija avansa i Poništavanje avansa su na strani **Prodaja**, pitanje o predračunu na strani **Predračun**

Ovo je pregled sekcije Avansi, tačku po tačku. Svaka tačka kaže šta korisnik može da uradi,
pravila, gde je to odlučeno, gde je nacrtano i koji issue to gradi. Merodavni su ADR-ovi: ako se
ovaj tekst i ADR ne slažu, važi ADR, a ovaj tekst se ispravlja.

Kako se pregleda: čitaj tačku po tačku i napiši šta fali ili nije dobro, uz broj tačke
(komentar na tabli na kanvasu, ili u četu). Izmena se prvo odluči, pa se zajedno upiše u ADR,
na kanvas i u ovaj tekst.

## 1. Meni Avansi

- **Šta korisnik može:** da otvori Avanse iz bočnog menija (odmah posle Prodaje), nađe avans,
  vidi njegove artikle i račune i pokrene sledeći korak na njemu.
- Prikazuje se samo kad kasa ima licencu za napredni (Advanced) ESIR (АП i АР su obavezni za tu
  klasu, kontrolna lista П9, П10, П15, П20).
- Zaglavlje: `Avansi`, ispod `za novu uplatu, isporuku robe ili povraćaj novca`, i
  `+ NOVI AVANS` (tačka 6).
- Dugmad, naslovi i poruke kažu `avans`; oznake АП, АР, ПП su samo na malim oznakama vrste i na
  odštampanim računima.
- **Bez našeg broja:** avans se zove po PFR broju svog prvog АП (ceo u prikazu avansa, kraj
  `…-20` u napomenama i dijalozima). Ništa naše se za njega ne štampa.
- **Jedna kasa:** kasa vidi i koristi samo svoje avanse; kancelarija ih vidi preko sinhronizacije.
- Odlučeno: ADR-0029 „The advance chain is a record in the ESIR core“, „Issuing an advance (АП)“,
  „Several tills“. Nacrtano: table **Avansi (meni)**, **PC-Avans**. Gradi: još nema issue-a.

## 2. Traženje avansa: pretraga i lista

- **Pretraga:** `Skeniraj QR sa bilo kog računa avansa ili ukucaj`, u polju
  `ПФР broj, ime, telefon ili PIB`. Ceo avans se nađe po PFR broju bilo kog njegovog računa (ceo ili
  deo, ili skeniran QR kod), po imenu kupca, telefonu ili dokumentu kupca. `×` briše pretragu.
- **Filteri:** `Otvoreni (n)` i `Svi`. Zatvoren avans se vidi pod `Svi`, ali za njega ne može
  ništa da se veže.
- **Red:** PFR broj prvog АП, kupac, artikli, `N računa · poslednji dd.mm.`, koliko je na
  raspolaganju i stanje (`Otvoren`, `Zatvoren`); kad je nađen po računu, red dodaje
  `pronađen po АП2 …-34`.
- Lista ide od najnovijeg.
- Ništa nije izabrano dok kasir ne dodirne red; pretraga ili skeniranje sa jednim pogotkom ga bira.
- **Skeniran račun koji nije poslednji:** traka `Skeniran je АП1 …-20 od 24.11. To nije
  poslednji račun u avansu. Sledeći račun poziva se na poslednji: АП3 …-34 od 28.11.`; taj račun je
  označen `SKENIRAN`, a avans se otvara na svojim računima.
- **Nema za šta da se veže:** `Račun …-18440 nije deo avansa` (račun koji nije avans), ili
  `Nema avansa za „…“` sa predlogom šta da se proba.
- Odlučeno: ADR-0029 „Finding a chain (Avansi)“. Nacrtano: tabla **Avansi (meni)**. Gradi: još nema issue-a.

## 3. Avans: zaglavlje i stanje novca

- **Zaglavlje:** samo PFR broj prvog АП, u jednom redu; ispod red o kupcu: ime, telefon,
  dokument kupca i `po predračunu …-17` kad je avans napravljen iz predračuna.
- **Stanje:** `Uplaćeno`, `Iskorišćeno`, `Vraćeno`, `Na raspolaganju`.
- **Red ispod zaglavlja:** levo crveno uokvireno dugme sa kantom (najmanje 56 px), to je
  Refundacija avansa (tačka 9), vidi se samo dok je avans otvoren i ima novca; desno
  `Uplaćeno: Gotovina · Kartica`, načini kojima je plaćeno.
- Nema oznake stanja: stanje se vidi u listi i, za zatvoren avans, u traci `Avans …-15001
  je zatvoren 01.10. Na njega se ne može vezati novi račun. Za novu uplatu kupca izdaje se novi avans.`
- **Na Malom (1024×768):** artikli i računi su dva taba, `Artikli · n` i `Računi · n`. Avans se
  otvara na Artiklima, ili na Računima kad je nađen skeniranjem računa. Avans bez artikala nema
  listu artikala.
- **Primeri avansa na tablama**, svaki izabran: `…-17902` jedan АП; `…-20` tri АП; `…-150390`
  delimično isporučen (Ormar isporučen, Krevet i Komoda čekaju, na raspolaganju 20.000,00);
  `…-150400` 2 stolice, jedna isporučena, na raspolaganju 200,00; `…-15001` zatvoren, pod `Svi`.
- Odlučeno: ADR-0029 „Finding a chain (Avansi)“, „Refundacija avansa in the Vrsta računa list“.
  Nacrtano: table **Avans samo kreiran**, **Avans sa doplatama**, **Delimično isporučen avans**,
  **Avans posle prve isporuke**, **Zatvoren avans**. Gradi: još nema issue-a.

## 4. Artikli u avansu

- `n artikala · cene iz avansa`, pa svaki red kao na računu: naziv, `količina × cena` (cena
  zapamćena na avansu, ne današnja iz šifarnika) i iznos. Bez poreske oznake, bez kolone za
  isporuku, bez Ukloni.
- Isporučen artikal dobija jedan mali red ispod, `Isporučeno: 1` (samo isporučena količina,
  bez „od“); ništa dok sve čeka.
- Na dnu: `Ukupno … · isporučeno …` i `Preostalo za uplatu …` (artikli − uplaćeno + vraćeno).
- **Lista se u otvorenom avansu ne menja:** dolazi iz prvog АП; artikli se nikad ne dodaju i ne
  uklanjaju. Kupac koji više ne želi neki artikal izostavi ga pri preuzimanju u Računu po avansu
  (tačka 8), ili uzme novac nazad Refundacijom avansa (tačka 9).
- Odlučeno: ADR-0029 „Finding a chain (Avansi)“ (Artikli u avansu), „Articles are not added to an
  open chain“, „Articles are not removed from an open chain“. Nacrtano: table **Delimično isporučen
  avans**, **Avans posle prve isporuke**. Gradi: još nema issue-a.

## 5. Računi u avansu: niz računa

- Svaki račun od prvog naniže: oznaka vrste, datum i vreme, PFR broj, način plaćanja, iznos
  (АР crveno, sa minusom) i na šta se poziva (`poziva se na АП1 …-20`, prvi
  `prvi u avansu, bez veze`).
- Linija АП/АР je nacrtana kao niz tačaka; ПП visi ispod АР na koji se poziva. АП i АР su
  zeleni, ПП je u plavoj boji Računa `#075985`.
- Poslednji račun je označen `POSLEDNJI`; ispod njega, dok je avans otvoren, isprekidan red
  `Sledeći račun poziva se na АП3 …-34 · 28.11. 10:12` i `Nova uplata, isporuka ili povraćaj.
  Kasa bira poslednji račun u avansu, kasir ne bira vezu.`
- Dodir na račun ga otvara u Dokumentima.
- **Kasir nikad ne bira vezu:** svaki sledeći račun se poziva na poslednji račun avansa, koji
  bira jezgro, pa se račun nikad ne veže dvaput.
- Odlučeno: ADR-0029 „Finding a chain (Avansi)“, „Issuing an advance (АП)“ (Next АП), ADR-0033
  „Decided the same day, recorded elsewhere“ (svaki dokument zadržava svoju boju). Nacrtano: table
  **Avans sa doplatama**, **Delimično isporučen avans**, **Avans posle prve isporuke**.
  Gradi: još nema issue-a.

## 6. Radnje: svaka vodi na Prodaju

- `+ NOVI AVANS` otvara Prodaju sa `Vrsta računa` = Avans, prazna korpa, ništa drugo podešeno.
- `NOVA UPLATA` (otvoren avans) otvara Prodaju sa **Doplata avansa** na tom avansu (tačka 7).
- `RAČUN` (otvoren avans) otvara Prodaju sa **Račun po avansu** na tom avansu (tačka 8).
- Dugme sa kantom otvara **Refundacija avansa** na tom avansu (tačka 9).
- Do istih ekrana se stiže i iz liste `Vrsta računa` na Prodaji (`Iz postojećeg`:
  Doplata avansa, Račun po avansu, sa biračem `Izaberi avans`; `Povraćaj` → `Avans`:
  Refundacija avansa, Poništavanje avansa). Oba puta vode na isti ekran.
- Aplikacija prelazi na meni Prodaja; nema NAZAD nazad u Avanse. Posle izdavanja, ili posle
  OČISTI (dugme sa kantom na Prodaji), Prodaja ostaje na Računu.
- U Avansima za ovo nema dijaloga: nema dijaloga Nova uplata, nema dijaloga Otkaži avans.
- `ŠTAMPAJ KARTICU`: Kartica avansa, svaki račun avansa sa PFR brojem, datumom, iznosom po
  poreskoj oznaci i adresom za proveru kao običnim tekstom, kupac i stanje, sa oznakom
  `OVO NIJE FISKALNI RAČUN`; ima svoj naslov, bez QR koda, bez reda `КРАЈ ФИСКАЛНОГ РАЧУНА`; nije
  fiskalna, ništa ne ide u SUF. Dijalog čekanja kaže `Štampa se kartica avansa…`.
- Avansne radnje u `Vrsta računa` postoje samo uz napredni ESIR; četiri radnje `Iz postojećeg`
  i radnje povraćaja su isključene na Naplati.
- Odlučeno: ADR-0029 „Issuing an advance (АП)“ (+ NOVI AVANS in Avansi opens Prodaja; Nova uplata
  and Isporuka also start from Prodaja), „Kartica avansa“, ADR-0032 „Issuing: Prodaja and
  Naplata“. Nacrtano: table **Avansi (meni)**, **Prodaja · Novi avans**, **Prodaja · Doplata avansa …-20**,
  **Prodaja · Račun po avansu …-20**, **Prodaja · vrsta računa: lista otvorena**,
  **Prodaja · Račun po avansu: izbor avansa**, **Prodaja · izbor avansa: PREGLED avansa …-150455**.
  Gradi: issue predracun 5 (sama lista; avansne stavke dolaze sa issue-ima za avans).

## 7. Novi avans i Doplata avansa (na Prodaji)

- **Novi avans (prvi АП):** kasir kuca samo primljen iznos i naplaćuje kao inače; svi načini
  plaćanja. Artikli nisu obavezni i samo su predlog: postaju lista artikala avansa i štampaju se
  na АП (podrazumevano uključeno, kasir može da isključi).
- Jezgro samo pravi avansne stavke `10:`–`13:`, nikad se ne kucaju: iznos se deli po poreskim
  oznakama srazmerno artiklima (zaokruživanje ide oznaci sa najvećim delom; kod jednakih Ђ, Е, Г, А);
  bez artikala jedna stavka po oznaci koju kasir izabere, podrazumevano Ђ.
- Avans se izdaje na ono što je plaćeno, i kad je manje od artikala: `ŠTAMPAJ AVANS` se uključi
  čim se unese jedna uplata.
- Na Naplati kartica Avans (`UPLAĆENO`, `KUPAC`, `NAPOMENA`) otvara `Podaci avansa`: `Uplaćeno
  dana`, dokument kupca, napomena (dva reda, 500 znakova, štampa se kao `Напомена: …`).
- **Doplata avansa:** samo novac, na izabranom avansu, nikad nov artikal. Ide po jednoj poreskoj
  oznaci koja već postoji na avansu (kad ih ima više, unapred je izabrana ona sa najvećim zbirom
  artikala; bez artikala, oznaka prvog АП) i poziva se na poslednji račun avansa.
- **Nikad više od preostalog:** iznad `preostalo` crveni red `Najviše <preostalo>` isključuje
  `ŠTAMPAJ AVANS`. Avans bez artikala nema granicu.
- **`Uplaćeno dana`** za svaki način plaćanja: od danas do 30 dana unazad, nikad posle današnjeg
  dana, nikad pre poslednjeg računa avansa. Posle roka (sledeći radni dan od uplate) žuto
  upozorenje i još jedna potvrda; presek broji `Avansi posle roka`.
- **Dokument kupca:** unet na prvom АП, ide na svaki sledeći račun avansa, zaključan.
- Odlučeno: ADR-0029 „Issuing an advance (АП)“, „Payment date“. Nacrtano: table
  **Prodaja · Novi avans**, **Prodaja · Doplata avansa …-20**. Gradi: još nema issue-a.

## 8. Račun po avansu: isporuka (na Prodaji)

- Prodaja učita svaki artikal avansa koji još čeka, po ceni zapamćenoj na avansu, sa redom o
  izvoru `Avans <PFR broj>`.
- **Stavke su zaključane:** dodir nudi samo `UKLONI STAVKU`; ne menja se količina, cena ni popust;
  delimična isporuka je manje stavki. Ništa ne može da se doda: Brzi izbor i Traži izgledaju
  jasno isključeno (prigušen sivi tekst, bez pozadine, okvira i pritiska); tab `Stavke` zadržava
  zelenu, nacrtan isključen kao isključen taster PLU.
- **Poslednja stavka ostaje:** kad je ostala jedna stavka, dodir pokaže `Poslednja stavka ne može da se ukloni`
  / `Račun po avansu mora da ima bar jednu stavku.` i `OK`. Kupac koji ništa ne uzima dobija
  Refundaciju avansa.
- **Naplata:** zaključan prvi red `Avans …` za iskorišćen avans (= manje od raspoloživog i
  iznosa računa); kupac plaća samo ostatak.
- **`ŠTAMPAJ RAČUN` izdaje jednom komandom** АР za iskorišćen avans (po poreskim oznakama iz onoga
  što avans drži, poziva se na njegov poslednji račun, ne daje se kupcu) i ПП sa robom, koji se
  poziva na taj АР.
- **Račun manji od novca na avansu** pita `Na avansu ostaje …`:
  `Ostavi … na avansu · avans ostaje otvoren` (podrazumevano dok neki artikal čeka),
  `Vrati … kupcu · avans se zatvara` (podrazumevano kad ništa ne čeka; prvo АР povraćaj, dokument
  kupca, КР za gotovinu), ili `Nazad na račun`.
- **Delimična isporuka:** svaka isporuka je jedan par АР + ПП; ostatak ostaje na raspolaganju,
  artikli koji nisu uzeti čekaju (`Isporučeno` u Avansima). Avans se zatvara kad ništa nije na raspolaganju.
- **Prekid posle АР:** jezgro nastavlja od zapamćenih ID-jeva zahteva; Prodaja pokazuje avans kao
  problem sa `Nastavi`; menadžer može da poništi zatvaranje samo kad ПП sigurno ne postoji.
- Odlučeno: ADR-0029 „Using the advance: the final receipt“, „Partial delivery“, „Račun from the
  chain: the delivery screen“, „Advance larger than the goods, and cancelled orders“, „Several
  receipts in one command: recovery“, ADR-0032 „Issuing: Prodaja and Naplata“ (stavke samo za pregled).
  Nacrtano: table **Prodaja · Račun po avansu …-20**,
  **Prodaja · račun po avansu …-18388: tap na stavku nudi samo UKLONI STAVKU**. Gradi: još nema issue-a.

## 9. Refundacija avansa

- **Šta korisnik može:** da kupcu vrati sav ili deo novca koji je još na avansu, pre ili posle
  isporuke.
- **Dva puta:** `Vrsta računa` → `Povraćaj` → `Avans` → `Refundacija avansa` → `Nađi avans`
  (otvoreni avansi sa novcem na raspolaganju; PFR broj bilo kog računa, ime ili PIB, ili skeniran
  QR); ili dugme sa kantom u Avansima. Izbor zatvara birač i otvara ekran; nazad na birač se ne
  može (izlazi se preko `Vrsta računa` ili dugmeta sa kantom na Prodaji).
- **Isti tok i isti ekrani kao Refundacija računa**, sa `Avans` gde piše `Račun`
  (`Refundacija avansa · …-150400`), u crvenoj boji povraćaja.
- **Otvara se na Isplati,** unapred popunjenoj svim što je na raspolaganju (ceo avans pre
  isporuke, ostatak posle nje). Redovi plaćanja samo u načinima kojima je plaćeno, svaki do onoga
  što je u njemu plaćeno, a još nije vraćeno (`Gotovina do 200,00`); kasir kuca koliko se vraća u
  svakom, nikad više ukupno, bez kusura. Drugi način samo preko izuzetka iz ADR-0030.
- **Kartica Kupac:** dokument kupca je obavezan, unapred iz avansa i može da se promeni;
  bez njega piše `Potreban je dokument kupca`.
- **NAZAD / ◂ STAVKE** pokazuje artikle avansa, samo za pregled, kao na računu, sa `Isporučeno: 1`
  ispod isporučenog; ništa se ne briše i ne menja.
- **Manje od raspoloživog:** `Avans ostaje otvoren sa …`. **Sve:** `Avans se zatvara`, a artikli
  koji još čekaju izlaze iz avansa.
- **`IZDAJ REFUNDACIJU`** izdaje jedan АР povraćaj na ukupan iznos, koji se poziva na poslednji АП
  avansa, podeljen po poreskim oznakama u srazmeri u kojoj ih avans još drži; КР za deo u gotovini.
  Bez PFR-a dugme je isključeno sa razlogom, a kad potpis ne uspe ništa se ne izdaje.
- Nema kante na jednoj uplati, nema „samo pre prve isporuke“.
- **Ko:** svaki kasir, kao za svaki povraćaj.
- Vrati višak pri poslednjoj isporuci ostaje na Naplati Računa po avansu (tačka 8).
- Odlučeno: ADR-0029 „Refundacija avansa in the Vrsta računa list“, ADR-0025 „Refundacija računa on
  Prodaja“ (opens on the payout, the payout, the buyer's document, who may), ADR-0030, ADR-0026 pravilo 10.
  Nacrtano: table **Prodaja · Vrsta računa · Refundacija avansa: Nađi avans**,
  **Prodaja · Refundacija avansa …-150400: prvi ekran Isplata**,
  **Prodaja · Refundacija avansa …-150400, ekran sa stavkama**,
  **Prodaja · Refundacija avansa · Isplata avansa …-150400**,
  **Prodaja · Refundacija avansa · Isplata avansa …-18388 pre isporuke**. Gradi: još nema issue-a.

## 10. Avans iz predračuna, vraćen u celini

- Kad Refundacija avansa vrati ceo avans napravljen iz predračuna, kasir dobija pitanje
  `Predračun …-17: otkazati ga ili ostaviti otvoren?`
  - **Otkaži:** РР bez štampe (`ŠTAMPAJ РР` kasnije u Dokumentima), predračun `Otkazan`.
  - **Ostavi otvoren:** predračun ponovo `Otvoren`, sa vraćenim avansom u istoriji.
- Delimičan povraćaj ništa ne pita.
- Odlučeno: ADR-0032 „Advance from a predračun returned in full“. Nacrtano: tabla
  **Prodaja · Refundacija avansa …-18388 (iz predračuna …-17), ceo avans vraćen**.
  Gradi: issue predracun 3.

## 11. Poništavanje avansa

- **Šta je to:** greška same radnje na АП (iznos, kupac, način plaćanja). Kad kupac želi novac
  nazad, to je Refundacija avansa, ne ovo.
- `Vrsta računa` → `Povraćaj` → `Avans` → `Poništavanje avansa` → `Nađi avans`, koji pokazuje samo
  АП: čist (poslednji račun avansa, ništa vezano posle njega) je uključen, svaki drugi isključen
  sa razlogom (`Prvo poništi kasniju uplatu …-34.`, `Avans ima račun …-41.`).
  Poništavanje računa ne pokazuje АП.
- **Jedan ekran,** kao Poništavanje računa, u crvenoj boji povraćaja, ništa se ne menja, i `PONIŠTI AVANS`.
  Izdaje АР sa `10:<naš PIB>`, koji se poziva na pogrešan АП, sa svim njegovim stavkama.
- **Nema dijaloga posle:** Prodaja je posle prazna; nova uplata, ako treba, pravi se iz
  `Vrsta računa` (Avans, Doplata avansa). Kupac firma dobija `OBAVEŠTENJE KUPCU` iz Dokumenata.
- **Unazad, jedan po jedan:** posle poništavanja prethodni АП je opet poslednji račun.
  Kad se poništi i prvi АП, avans nema novca i `Poništen` je, bez radnji; predračun iz kog je
  napravljen vraća se u `Otvoren` (poništavanje samo kasnije uplate ostavlja ga `U avansu`).
- **Poništavanje računa za ПП posle avansa** vraća avansu ono što je ta isporuka iskoristila;
  njeni artikli opet čekaju, a nov račun se pravi Računom po avansu, sa pozivom na isti
  АР (ako PFR odbije, bez poziva; SANDBOX-TESTS 35).
- Na koji račun se poziva sledeći АП ili АР posle poništenog АП je otvoreno (PURS 27, SANDBOX-TESTS 27).
- Odlučeno: ADR-0029 „Cancelling a wrong АП“, ADR-0025 „Poništavanje računa on Prodaja“, ADR-0032
  „Refund or cancellation of a receipt made from a predračun“. Nacrtano: table
  **Prodaja · Vrsta računa · Poništavanje avansa**, **Prodaja · Poništavanje ПП posle avansa …-32**.
  Gradi: još nema issue-a.

## 12. Iz Dokumenata u Avanse

- Dokumenti nemaju tab Avansi. Redovi АП i АР su samo pod `SVE` i u pretrazi, sa
  `KOPIJA` i zelenom vezom koja otvara avans u Avansima.
- Račun avansa pokazuje `Poziva se na …` i `Na njega se poziva …`, svaka otvara taj račun.
- Stanje avansa i njegove radnje su samo u Avansima.
- Odlučeno: ADR-0033 „Kind: one tab at a time“, „The detail panel“. Nacrtano: na strani **Dokumenti**
  (njen opis). Gradi: još nema issue-a.

## 13. Podaci i jezgro

- `advance_chain` u `esir.db`, jedan po poslu: kupac (dokument kupca nije obavezan; ime i telefon
  samo naši, nikad se ne šalju), lista artikala (svaki АП čuva svoju kopiju), primljeno i
  iskorišćeno po poreskoj oznaci (na raspolaganju = primljeno − iskorišćeno), novac po načinu
  plaćanja (primljeno, vraćeno, iskorišćeno zatvaranjem), poslednji račun (PFR broj, vreme,
  datum uplate), stanje (`open`, `closing`, `closed`).
- Svaki АП, АР i ПП avansa pokazuje na njega. Jezgro drži sva pravila: pozive, stavke,
  podelu, granice; ekrani samo šalju komande (`advance.issue`, `advance.find`,
  `advance.refund`, `cart.attach_advance`, `advance.resume`, `advance.print_card`).
- Nikad ПП koji se poziva na АП, i nikad ПП posle avansa bez АР
  (`ADVANCE_NEEDS_REFUND`).
- Izveštaji: АП se broji kao primljen novac, АР zatvaranja poništava promet, АР povraćaj je
  povraćaj, ПП nosi robu; presek ima deo Avansi.
- Odlučeno: ADR-0029 „The advance chain is a record in the ESIR core“, „`esir-api`“, „Reports and
  presek“. Gradi: još nema issue-a.

## 14. Nije u ovoj sekciji, ili kasnije

| Šta | Gde |
|---|---|
| Avansi primljeni pre e-fiskalizacije | PLANNING 41 |
| Avans na drugoj kasi | PLANNING 18 |
| Šta štampamo ispod kraja računa (deo АП/ПП) | PLANNING 40 |
| Gde Doplata avansa pokazuje `Uplaćeno dana`, poresku oznaku i `Artikli · uplaćeno · preostalo` | otvoreno u ADR-0029 |
| Plaćanje na АР zatvaranja i na ПП plaćenom ceo avansom | PURS-QUESTIONS 24, SANDBOX-TESTS 24 |
| Dokument kupca na АР zatvaranja | PURS-QUESTIONS 25 |
| Poziv drugog АР (delimična isporuka) | PURS-QUESTIONS 26 |
| Pozivi posle poništenog АП | PURS-QUESTIONS 27, SANDBOX-TESTS 27 |
| Avans po jednoj stopi, roba po drugoj | PURS-QUESTIONS 28 |
| Povraćaj ostatka posle isporuke; poreske oznake delimičnog povraćaja | SANDBOX-TESTS 38, 39 |
| Nov ПП na isti АР posle poništenog ПП | PURS-QUESTIONS 35, SANDBOX-TESTS 35 |
| Refundacija ПП-a koji je došao posle avansa | sekcije Dokumenti i Prodaja, ADR-0025 |

## 15. Gde je šta

| Šta | Datoteka |
|---|---|
| Avans, izdavanje, isporuka, povraćaj, poništavanje, Kartica avansa | `doc/adr/0029-advances.md` |
| Tok povraćaja i poništavanja na Prodaji | `doc/adr/0025-refunds-returns-and-exchanges.md` |
| Lista `Vrsta računa`, stavke samo za pregled, pitanje o predračunu | `doc/adr/0032-proforma.md` |
| Novac se vraća samo kako je došao | `doc/adr/0030-money-goes-back-the-way-it-came.md` |
| Dokumenti (bez taba Avansi, veza ka Avansima) | `doc/adr/0033-racuni-finding-a-receipt.md` |
| Test scenariji | `doc/testovi/avansi.md`, `doc/testovi/avansi/` (slučajevi), `doc/testovi/refundacija/rf-06-ponistavanje.md` |
| Issue-i koji to grade | za avans još nema; `doc/issues/predracun/03`, `05` |
| Otvorene stavke | `doc/PLANNING.md` (18, 40, 41), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (24–28, 35), `doc/fiscalization-serbia/SANDBOX-TESTS.md` (24, 27, 35, 38, 39) |
