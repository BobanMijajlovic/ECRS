# Klijenti: šta sekcija sadrži

- Status: odlučeno i nacrtano, 2026-12-13 (ADR-0021, ADR-0025, ADR-0029 i ADR-0020 su još predlozi; ADR-0006 i ADR-0034 su prihvaćeni)
- Za: svakog ko pregleda sekciju, i agenta koji je programira
- Kanvas: „ECRS · Mali 1024×768 (15″)“, stranica **Klijenti** (mala ikonica za informacije ispred naslova stranice otvara ovaj tekst, u režimu Play)

Ovo je pregled sekcije Klijenti, tačku po tačku. Svaka tačka kaže šta korisnik može da uradi,
pravila, gde je to odlučeno, gde je nacrtano i koji issue to gradi. ADR-ovi su izvor istine: ako se
ovaj tekst i ADR ne slažu, važi ADR, a ovaj tekst se ispravlja.

Za pregled: čitajte tačku po tačku i napišite šta nedostaje ili je pogrešno uz broj tačke
(komentar na tabli na kanvasu, ili u četu). Izmena se prvo odluči, pa se upiše zajedno u ADR,
na kanvas i u ovaj tekst.

## 1. Otvaranje Klijenata i lista

- **Šta korisnik može:** da otvori Klijente iz glavnog menija (stavka posle Artikala), da vidi sve
  klijente radnje, da nađe jednog, da ga otvori i izmeni, da doda novog.
- Klijenti su baza klijenata radnje: **svaki kupac sa svojim dokumentom** (firma sa PIB-om, škola
  sa PIB-om i JBKJS, gazdinstvo, stranac sa pasošem). To su isti klijenti koje u Naplati nalazi
  `Traži klijenta` i dodaje `Novi klijent` (tačka 8).
- Zaglavlje: `Klijenti`, brojevi `N klijenata · M korporativnih kartica`, i `NOVI KLIJENT`
  (tačka 3).
- **Pretraga** u jednom polju: `Naziv, broj dokumenta, matični broj ili kartica`. Nalazi svaki broj
  dokumenta. Red nađen po nečemu što nije naziv ni broj kaže ispod naziva šta se poklopilo
  (`Matični broj …`, `Dodatno: …`, `Kartica … · <opis>`). Kada ništa nije nađeno:
  `Nema klijenta za „…“. Proveri naziv ili broj dokumenta, ili dodaj novog klijenta.`
- Kolone: `Naziv`, `Dokument`, `Računi`, `Korporativne kartice`.
  - `Dokument` je vrsta i broj: `10 · PIB 101234569`, `30 · Strani pasoš X1234567`; vrsta `12` se
    prikazuje kao `PIB:JBKJS`.
  - `Računi` i `Korporativne kartice` su brojevi (`2 računa`, `2 kartice · 1 blokirana`), ili `—`.
- Redovi su poređani po nazivu. Dodir bilo gde na red otvara klijenta (tačka 4).
- **Neaktivan klijent ostaje u listi**, siv, sa `neaktivan` posle naziva (tačka 7).
- Ispod liste: `Dodir na red otvara klijenta za izmenu · KUPAC i korporativna kartica u Naplati
  biraju iz ove liste`.
- Odlučeno: ADR-0021 „Klijenti“, „A client is deleted only if it was added on this till and no
  receipt carries it“. Nacrtano: table **Klijenti**, **PC-Klijenti** (sva tri rasporeda). Gradi:
  issue 1 (pretraga), 4.

## 2. Forma klijenta po vrsti dokumenta

- **Šta korisnik može:** da upiše klijenta; forma pokazuje samo polja koja njegovoj vrsti dokumenta
  trebaju.
- **Jedna forma.** Vrsta dokumenta određuje polja po svojoj grupi; naziv grupe je natpis prve
  kartice forme:

| Natpis kartice | Vrste | Broj | Polje za naziv | Matični broj / Dodatno | Računi | Korp. kartice |
|---|---|---|---|---|---|---|
| `Firma` | 10 | PIB, 9 cifara | `Naziv firme` | `Matični broj` | da | da |
| `Budžetski korisnik` | 12 | PIB 9 i JBKJS 5, dva polja | `Naziv ustanove` | `Matični broj` | da | da |
| `Poljoprivredno gazdinstvo` | 14, 16 | PIB 9 / BPG 12 | `Naziv gazdinstva` (14), `Nosilac gazdinstva` (16) | `Matični broj` | da | samo 14 |
| `Fizičko lice` | 13, 20, 21, 22, 23 | broj dokumenta | `Ime i prezime` | `Dodatno` | ne | ne |
| `Strano lice` | 30–36, 40 | broj dokumenta | `Ime i prezime` (40: `Naziv`) | `Dodatno` | ne | ne |

- `Vrsta dokumenta *` je jedno polje koje otvara prozor `Vrsta dokumenta` (tačka 3); nikad sistemska
  padajuća lista.
- Natpis polja koji je predug za svoju kolonu (`Diplomatska legitimacija *`) prelazi u drugi red,
  i dalje levo od polja; nikad se ne skraćuje sa `…`.
- **Oblik** broja (šifarnik vrsta, uputstvo v1.17 §9.8):
  - PIB 9 cifara (`10`, `14`) sa kontrolnom cifrom (ISO 7064 MOD 11,10);
  - `12` PIB 9 (sa istom kontrolnom cifrom) i JBKJS 5 cifara, u dva polja (`PIB *`, `JBKJS *`),
    prikazuje se i šalje kao `12:PIB:JBKJS`;
  - `16` BPG tačno 12 cifara;
  - `13`, `20`, `21`, `23` samo cifre, bez stalne dužine;
  - `22`, `30`–`36`, `40` slova i cifre, do 20, slova velika.
  - Pogrešan broj kaže zašto, ispod polja (`PIB ima 9 cifara.`,
    `PIB nije ispravan: proveri cifre.`, `JBKJS ima 5 cifara.`, `BPG ima 12 cifara.`,
    `Samo cifre.`, `Samo slova i cifre.`).
- **Obavezno: vrsta, broj, naziv** (`Naziv firme`, `Ime i prezime`… po grupi).
- **Jedno mesto, dva značenja:** `Matični broj` (8 cifara sa kontrolnom cifrom po modulu 11, nije
  obavezan; `Matični broj ima 8 cifara.`, `Matični broj nije ispravan: proveri cifre.`) za 10, 12,
  14, 16; `Dodatno` (slobodan tekst, do 50, nije obavezno) za ostale. `Dodatno`
  je beleška za radnju, nikad se ne štampa niti šalje PFR-u. U `esir.db` su to dve kolone,
  `maticni_broj` i `dodatno`. Kada se vrsta promeni u onu sa drugim mestom, mesto se briše; između
  vrsta sa istim mestom ostaje.
- **JMBG se ne čuva.** `11` JMBG preduzetnika i `15` JMBG fizičkog lica se vide u `Vrsta dokumenta`,
  ali su isključeni, sa `JMBG se ne čuva — upiši ga na računu.` Forma Kupac ih i dalje prima za jedan
  račun (tačka 8). Povraćaj nikad ne identifikuje fizičko lice po JMBG-u (ADR-0025).
- **Ista vrsta i broj ne mogu da se sačuvaju dva puta** (`Klijent sa ovim dokumentom već postoji.`).
- **Jedan PIB je jedan klijent u vrstama 10, 12 i 14**, računajući i neaktivnog: PIB koji je već
  sačuvan pod jednom od njih ne može ponovo pod drugom (`Klijent sa ovim PIB-om već postoji. Nađi
  ga u listi klijenata.`).
- **Na formi nema redova sa objašnjenjem** (šta ide na račun, koja polja se ne menjaju): ta
  objašnjenja se kasnije vraćaju iza ikonice za informacije (PLANNING 37).
- Odlučeno: ADR-0021 „Client form by type“, „Novi klijent from the search“, „Formats“, „A saved
  client keeps its identity“, ADR-0025 „The buyer's ID“. Nacrtano: table **Izmena klijenta**, **Novi klijent · ista strana, prazna**.
  Gradi: issue 1, 5.

## 3. Novi klijent

- **Šta korisnik može:** da doda klijenta, iz Klijenata ili sa bilo kog mesta u Naplati kome
  klijent treba.
- **Dva izgleda, ista pravila:** na Klijentima `NOVI KLIJENT` otvara formu klijenta kao posebnu
  stranu (ista forma kao Izmena, prazna); u Naplati prozor `Novi klijent` (naslov mu je zelena
  oznaka) otvaraju dugme za dodavanje u `Traži klijenta` (tačka 8) i `+ Dodaj klijenta` u prozoru
  Korporativna kartica. Oba imaju ista polja, pravila i poruke: i prozor pokazuje grupu vrste i
  čisti broj isto kao strana.
- **Prvo vrsta dokumenta**, kao jedno polje (`Izaberi vrstu dokumenta ▾`). Dodir otvara prozor
  `Vrsta dokumenta`: svih devetnaest vrsta u četiri kolone, svaka sa šifrom i za koga je, na jednom
  ekranu bez pomeranja; `◂ NAZAD` u poslednjem redu ga zatvara bez izbora. `11` i `15` su isključeni
  (tačka 2).
- Vrsta počinje na **10 · PIB**. Iz forme Kupac je unapred izabrana vrsta kupca, osim ako je 11 ili
  15, tada 10 · PIB. Iz korporativne kartice vrsta je zaključana na PIB
  (`10 · PIB · domaće pravno lice`, bez biranja).
- Zatim polja grupe te vrste (tačka 2), sa `Računi` (`+ Dodaj račun`) samo za 10, 12, 14, 16
  (tačka 5) i, za vrste sa karticama, `Korporativne kartice` (`+ Dodaj korporativnu karticu`). Kada
  novi klijent promeni vrstu u onu bez računa, do tada upisani računi se odbacuju. Isto na strani i
  u prozoru u Naplati.
- Ono što je otkucano u pretrazi prelazi u formu: cifre kao broj, tekst kao naziv.
- Prozor: `OTKAŽI` / `SAČUVAJ KLIJENTA`, na 20 px razmaka (strana: `NAZAD` / `SAČUVAJ`, tačka 4).
  `SAČUVAJ KLIJENTA` je isključeno dok vrsta, broj
  i naziv nisu ispravni i dok se nešto ponavlja.
- **Sačuvan sa računa**, klijent je odmah izabran (forma Kupac dobija njegovu vrstu i broj) i
  pretraga se zatvara. Iz korporativne kartice firma je izabrana u prozoru, sa svojom prvom karticom.
- Banka uz račun je ista u oba (tačka 5).
- Odlučeno: ADR-0021 „Novi klijent from the search“, „Klijenti“, „Korporativna kartica“.
  Nacrtano: table **Novi klijent · ista strana, prazna**, **Naplata** (`KUPAC` → `TRAŽI KLIJENTA`
  → dodaj, u režimu Play). Gradi: issue 1, 5 (strana), 6 (prozor).

## 4. Izmena klijenta

- **Šta korisnik može:** da otvori klijenta iz liste i da ga izmeni.
- Forma zauzima mesto liste, kao cela strana: gore `Klijenti / Izmena klijenta` i naziv, prekidač
  `Aktivan` (tačka 7), `NAZAD` i `SAČUVAJ`. Zatim kartice: kartica grupe (tačka 2), u desnoj koloni
  `Računi (N)` (tačka 5, vrste 10, 12, 14, 16) i ispod nje kartica `Brisanje klijenta` kada klijent
  može da se obriše (tačka 7), i, za vrste sa karticama, `Korporativne kartice (N)` (tačka 6).
- Forma koja nema ni `Računi` ni `Brisanje klijenta` nema desnu kolonu: njena prva kartica ide
  preko cele širine.
- `SAČUVAJ` je isključeno dok se nešto ne promeni i dok forma nije ispravna. Posle njega se vraća
  lista sa `Sačuvano: <naziv>`. `NAZAD` vraća na listu.
- **Sačuvan klijent zadržava svoj identitet**, sa računima ili bez njih: kada je sačuvan, njegov
  broj (PIB, BPG ili broj dokumenta) se više ne menja; forma ga prikazuje samo za čitanje, nacrtan
  kao polje za naziv (natpis gore, ispod njega polje cele širine).
  - Vrste sa `Matični broj` (**10, 12, 14, 16**) i dalje mogu da promene naziv i `Matični broj`
    (nije obavezan, često se upisuje kasnije, proverava se kao kod novog klijenta; PLANNING 35,
    odlučeno 2026-12-13).
  - Vrsta **12** može da promeni i `JBKJS`: i dalje je obavezan, 5 cifara, proverava se kao kod
    novog klijenta. PIB je ključ klijenta i ostaje samo za čitanje.
  - Vrsta može da se menja samo između PIB vrsta **10, 12 i 14**, jer PIB ostaje isti (12 tada traži
    JBKJS; kad se izađe iz 12, JBKJS se briše); ostale vrste su isključene u izboru, sa
    `Sačuvan klijent menja vrstu samo između 10, 12 i 14.` Sačuvana vrsta **16** zadržava vrstu,
    prikazanu samo za čitanje.
  - Ostale vrste (**13, 20–23, 30–36, 40**: bez PIB-a i bez matičnog broja) zadržavaju vrstu i
    broj, ali mogu da promene naziv (`Ime i prezime`, 40: `Naziv`): fiskalni račun nosi samo ID
    kupca, nikad naziv.
  - Uvek se menjaju: `Matični broj` (10, 12, 14, 16), `Dodatno`, računi u banci (10, 12, 14, 16),
    korporativne kartice (dodavanje, izmena, blokiranje) i `Aktivan`.
  - **Pogrešno otkucan PIB** ostaje uz svog klijenta: taj klijent može da se preimenuje (naziv,
    matični broj, JBKJS) u pravog vlasnika tog PIB-a, a pravi PIB se dodaje kao novi klijent.
  - Svaka druga greška se ispravlja tako što se klijent obriše dok to može i doda ponovo; inače se
    isključuje i dodaje se novi klijent (tačka 7).
- Klijent sa korporativnim karticama ne može da pređe u vrstu bez kartica: te vrste su isključene,
  sa `Klijent ima korporativne kartice.`
- Već izdati računi zadržavaju svoj ID kupca i naziv, šta god da se ovde promeni.
- Odlučeno: ADR-0021 „Klijenti“, „A saved client keeps its identity“, „Client form by type“,
  PLANNING 35. Nacrtano: table **Izmena klijenta**, **Izmena klijenta · budžetski korisnik (12)**,
  **Izmena klijenta · strano lice (30)**. Gradi: issue 1, 5.

## 5. Računi u banci

- **Šta korisnik može:** da klijentu vrste **10, 12, 14 i 16** doda koliko hoće računa u banci, i
  da ih ukloni.
- **Za fizičko i strano lice se ne čuva račun u banci** (13, 20–23, 30–36, 40): nijedan fiskalni
  dokument ne traži račun kupca, a to je lični podatak. Njihova forma nema karticu `Računi` (na
  Izmeni klijenta, Novom klijentu i u prozoru `Novi klijent` u Naplati), a lista u koloni `Računi`
  pokazuje `—`.
- Povraćaj avansa na račun uzima račun iz klijentovih `Računi` za 10, 12, 14, 16; za ostale se
  kuca u prozoru povraćaja, samo za taj povraćaj, i nikad se ne čuva uz klijenta (ADR-0029).
- `+ DODAJ RAČUN` otvara `Novi račun`: `Broj računa *` i `Banka`, `NAZAD` / `POTVRDI`. Račun se
  nikad ne menja na licu mesta: dodaje se ili uklanja.
- **Broj:** 3-13-2 cifre; kratki oblik (`160-123456-54`) se dopunjuje nulama; poslednje dve cifre su
  kontrolni broj po modulu 97 i proveravaju se pre čuvanja
  (`Neispravan broj računa: proveri cifre, poslednje dve su kontrolni broj.`).
- **Ne dva puta**, ni kod ovog klijenta ni kod drugog: `Ovaj račun je već upisan kod ovog
  klijenta.`, `Račun … već postoji kod klijenta …. Isti račun ne može da bude kod dva klijenta.`
- **Banka se popunjava po prve 3 cifre** (šifra banke), sa spiska banaka koji svaka kasa dobija sa
  weba. **Nije obavezna:** korisnik je upisuje samo kada šifre nema na spisku, a može i da je ostavi
  praznu. Isto na strani i u prozoru `Novi klijent` u Naplati.
- `OBRIŠI` na računu pita `Obrisati račun?` (`NAZAD` / `DA, OBRIŠI`); račun se uklanja kada se
  pritisne `SAČUVAJ`. Račun u banci uvek može da se ukloni, i onaj koji je ranije korišćen i kod
  klijenta koji ima izdate račune, jer ga nijedan (fiskalni) račun ne nosi.
- Odlučeno: ADR-0021 „Klijenti“, „Client form by type“, „A client is deleted only if it was added
  on this till and no receipt carries it“, ADR-0029 „Buyer ID on Otkaži avans and on the trash
  icon“, PLANNING 31, 39. Nacrtano: table **Izmena klijenta**, **Izmena klijenta · strano lice (30)**
  (bez `Računi`). Gradi: issue 1, 5 (strana), 6 (prozor u Naplati).

## 6. Korporativne kartice

- **Šta korisnik može:** da klijentu da kartice kojima njegovi ljudi plaćaju, da promeni opis
  kartice, da blokira karticu, i da obriše karticu kojom nikad nije plaćeno.
- **Samo za vrste sa PIB-om: 10, 12 i 14** (ne 16), jer mesečna Promet Refundacija skuplja račune
  po PIB-u firme.
- `+ DODAJ KARTICU` otvara `Nova korporativna kartica`: `Broj kartice *` i `Opis` (vozilo ili
  zaposleni, npr. `Kamion NS-123-AB`), `NAZAD` / `POTVRDI`.
- **Broj kartice ima samo cifre, najviše 13** (staje EAN-13 barkod).
- **Jedinstven među svim karticama radnje**, jer kartice izdaje sama radnja (Pravilnik 49/22
  čl. 2a): `Kartica … je već na spisku ove firme.`, `Kartica … već pripada firmi …. Proveri broj.`,
  iste reči na strani i u prozoru `Novi klijent` u Naplati. Zato skeniran ili otkucan broj u
  Naplati uvek nađe jednu firmu.
- Lista: `Broj kartice`, `Opis (vozilo ili zaposleni)`, `Status`; svaka kartica je jedan red, a
  status `Aktivna` ili `Blokirana` je običan tekst. Dodir na red otvara `Izmena kartice`. Kada
  kartica nema: `Klijent nema korporativnih kartica.` `+ DODAJ KARTICU` je na dnu kartice.
- **Blokirana kartica se ne nudi na kasi**, a otkucana ručno se odbija (tačka 8).
- **`Izmena kartice`:** broj se vidi, ali se nikad ne menja (`Broj se ne menja. Ako je pogrešan,
  obriši karticu i dodaj je ponovo.`); `Opis` uvek može da se promeni; `Aktivna` je prekidač
  (`Blokirana kartica se ne nudi na kasi.`); `OBRIŠI`; `OTKAŽI` / `SAČUVAJ`.
- **Kartica se briše samo dok njome nije ništa plaćeno:** `OBRIŠI` je uključeno
  (`Kartica nije korišćena za plaćanje, može da se obriše.`); kartica kojom je plaćano može samo da
  se blokira, `OBRIŠI` je isključeno (`Kartica je korišćena za plaćanje — može samo da se
  blokira.`), da je računi, mesečna refundacija i istorija zadrže.
- Kartice zadržavaju redosled kojim su sačuvane.
- Odlučeno: ADR-0021 „Klijenti“, „Client form by type“, „Korporativna kartica“. Nacrtano: table
  **Izmena klijenta**, **Izmena kartice · bez plaćanja**,
  **Izmena kartice · korišćena za plaćanje**. Gradi: issue 1, 5.

## 7. Brisanje ili isključivanje klijenta

- **Šta korisnik može:** da obriše klijenta koji je dodat na kasi i koga nijedan račun ne nosi; da
  svaki drugi klijent više ne bude ponuđen na kasi, a da ga ne izgubi.
- **Svaki klijent ima oznaku `dodat_na_kasi`:** da kada je dodat na kasi, ne kada je stigao sa
  servera (tačka 9).
- **Klijent se briše samo ako je dodat na ovoj kasi i nijedan račun ga ne nosi:** to postoji samo
  da se ispravi greška napravljena pri upisu klijenta, odmah posle nje. Kada je `dodat_na_kasi` da
  i u bazi kase nema računa sa tim klijentom, forma pokazuje karticu `Brisanje klijenta` u desnoj
  koloni ispod kartice `Računi`. U njoj je samo `OBRIŠI KLIJENTA` (tamnocrveno), a desno od njega
  objašnjenje `Klijenta je moguće obrisati samo dok mu nije izdat nijedan račun.`
- U svim ostalim slučajevima kartica se uopšte ne prikazuje (nije samo isključena), a klijent može
  samo da se isključi.
- `OBRIŠI KLIJENTA` prvo pita: `Obrisati klijenta?`, naziv, vrsta i broj,
  `Ovaj klijent će biti izbrisan.`, `OTKAŽI` / `OBRIŠI`. Zatim se vraća lista sa
  `Obrisano: <naziv>`.
- Prekidač `Aktivan` je u zaglavlju strane, levo od `NAZAD` / `SAČUVAJ`, bez reda sa objašnjenjem
  ispod njega.
- Neaktivan klijent ostaje u listi Klijenata (siv, `neaktivan`) i može ponovo da se uključi.
- Ne nudi se u `Traži klijenta`, u prozoru Korporativna kartica, ni kada se broj ručno otkuca u formi
  Kupac.
- Računi zadržavaju svoj ID kupca i naziv.
- Odlučeno: ADR-0021 „A client is deleted only if it was added on this till and no receipt carries
  it“, „A saved client keeps its identity“, PLANNING 38. Nacrtano: table **Klijenti**,
  **Izmena klijenta**, **Izmena klijenta · dodat na kasi, bez računa**,
  **Izmena klijenta · dodat na kasi, bez računa · potvrda brisanja**. Gradi: issue 1, 4, 5.

## 8. Gde se Klijenti koriste

- **Forma Kupac** (Naplata, `KUPAC`): vrste kao dugmad sa `OSTALO`, broj na našoj tastaturi. Broj
  otkucan ručno se traži u Klijentima: kada su vrsta i broj tamo, forma ispod broja pokazuje naziv
  klijenta, a traka kupca naziv uz dokument. Vrste 11 i 15 mogu da se otkucaju ovde, samo za ovaj
  račun.
- `TRAŽI KLIJENTA` otvara prozor `Traži klijenta`, jedan za svako mesto kome treba klijent:
  - preko celog ekrana, polje za pretragu gore i u fokusu, sistemska tastatura;
  - traži po svemu što klijent ima: naziv, broj dokumenta, PIB, matični broj, račun, korporativna
    kartica;
  - najviše 50 redova od 64 px (naziv; šifra, vrsta i broj) sa `Svi klijenti: N` (prazna pretraga)
    ili `Pronađeno: N`, i `… i još N — kucaj dalje da suziš.`;
  - dodir popunjava vrstu i broj tamo odakle je otvoren i zatvara ga; `ODUSTANI` ga samo zatvara;
  - dugme za dodavanje na kraju reda pretrage (`Dodaj novog klijenta`) otvara `Novi klijent`
    (tačka 3); kada ništa nije nađeno: `Nema klijenta za „…“. Novog dodaj dugmetom ＋.`
- `Podaci avansa` (avans) i `Podaci predračuna` (predračun) su ista forma, sa istim
  `TRAŽI KLIJENTA` i traženjem po broju; dokument tamo nije obavezan.
- **Prozor Korporativna kartica** (Naplata, `KORP. KARTICA`):
  - pretraga `Firma ili kartica` (naziv, PIB, broj kartice, registracija ili ime na kartici)
    pokazuje `Pronađeno: N` i najviše 5 firmi, pa `… i još N — kucaj dalje da suziš.`;
  - izabrana firma pokazuje naziv i PIB sa `Ukloni`, i svoje aktivne kartice kao dugmiće ispod
    `Izaberi karticu` (broj, ispod njega opis kartice); preko 6 aktivnih kartica filter i
    `Aktivnih kartica: N`;
  - pun broj kartice, skeniran ili otkucan, odmah bira i firmu i karticu;
  - `+ Nova kartica` kuca novu; `Sačuvaj karticu uz firmu u Klijentima` (podrazumevano isključeno)
    je čuva uz firmu; tada se broj proverava među svim sačuvanim karticama radnje, ne samo te firme
    (tačka 6): `Kartica … već pripada firmi ….`;
  - `+ Upiši PIB i karticu`: PIB i broj kartice su dovoljni za plaćanje, ništa se ne čuva;
  - `+ Dodaj klijenta` otvara `Novi klijent`, sa vrstom zaključanom na PIB;
  - blokirana kartica se odbija: `Kartica … je blokirana.`
- **Plaćanje korporativnom karticom** (`PLATI KARTICOM FIRME`): ceo račun, jedno plaćanje Vaučer,
  ID kupca je klijentov ID (`10:PIB`, `12:PIB:JBKJS` ili `14:PIB`; firma upisana kao nova: `10:PIB`)
  i `50:<broj kartice>` u opcionom polju kupca (`buyerCostCenterId`). Ranije unete uplate se
  poništavaju (`Unete uplate se poništavaju.`). Račun se odmah štampa i zatvara:
  `Račun izdat · kartica firme … · …`. Ne na avansu ni na računu iz avansa.
- Odlučeno: ADR-0021 „Buyer“, „TRAŽI KLIJENTA“, „Novi klijent from the search“, „Korporativna
  kartica“, ADR-0029 (`Podaci avansa`), ADR-0032 (`Podaci predračuna`). Nacrtano: table
  **Naplata**, **Naplata · Korporativna kartica**, **Podaci predračuna**. Gradi: issue 3 (račun),
  6 (prozori); sama forma Kupac i prozor Korporativna kartica: issue-i za Naplatu, još ih nema.

## 9. Sinhronizacija i podaci

- Klijenti, njihovi računi i kartice su u `esir.db` (tabela kupaca, sa `maticni_broj` i `dodatno`).
- Svaki klijent nosi oznaku `dodat_na_kasi` (tačka 7); artikli dobijaju istu oznaku
  (ADR-0034). Kako se ponaša posle sinhronizacije još je otvoreno (PLANNING 38).
- **Klijenti se menjaju i na kasi i na webu.** Kada je klijent izmenjen na oba mesta, važi kasnija
  izmena, po `updated_at` zapisa, gde god da je napravljena.
- **Lista se sinhronizuje samo preko našeg servera**, nikad sa kase na kasu: izmena na kasi ide gore
  kroz outbox odmah posle čuvanja, i silazi na ostale kase radnje kao katalog. Bez interneta kasa
  koristi svoju poslednju kopiju i šalje izmene kasnije.
- Svaki zapis koji se sinhronizuje ima `synced_at`: prazno znači da još nije poslat.
- v1 ima jednu kasu po radnji; više kasa dolazi u kasnijoj verziji.
- Spisak banaka (tačka 5) silazi sa weba na isti način.
- Ekran upisuje klijente kroz ESIR jezgro (`data.upsert`), koje ih proverava; ID kupca na računu
  jezgro proverava ponovo (`BUYER_ID_INVALID`).
- Odlučeno: ADR-0021 „Klijenti“, „A client is deleted only if it was added on this till and no
  receipt carries it“, ADR-0006 (sa izmenom od 2026-12-04; Consequences), ADR-0020 „How we change
  data“, ADR-0025, ADR-0034, PLANNING 20, 31, 38. Gradi: issue 1 (tabele), 2 (sinhronizacija), 3 (kupac
  na računu).

## 10. Nije u ovoj sekciji, ili kasnije

| Šta | Gde |
|---|---|
| Kopija naziva klijenta na računu (Računi traže po njemu) | predlog: audit A.5; ADR-0021 već kaže da računi zadržavaju svoj ID kupca i naziv |
| Da li matični broj sme da se ponovi kod dva klijenta | otvoreno: audit A.11 |
| Mesečna Promet Refundacija po firmi (ekran, meni, da li je u v1); po zakonu nije obavezna (Pravilnik 49/22 čl. 2a st. 3) | PLANNING 20, `answers/korporacijske-kartice.md` |
| Ugovor sa firmom koja ima kartice; PDV račun toj firmi, elektronska faktura u SEF-u, pravi se van kase | PLANNING 20, `answers/korporacijske-kartice.md` |
| Provera PIB-a preko interneta i popunjavanje naziva (pogrešan PIB šalje račun drugoj firmi kroz SEF) | PLANNING 12 |
| Ekran za banke na webu, prvi spisak (NBS), banka upisana na kasi | PLANNING 31 |
| Uvoz klijenata | nije odlučeno |
| Podaci za kontakt: adresa, telefon | otvoreno: audit A.7 (ne u v1). **E-mail je u v1** (2026-12-22): klijent dobija polje „E-mail" i izbor „Račun kupcu": „Samo štampan" (podrazumevano), „Samo elektronski", „Elektronski i štampan", poslednja dva samo uz ispravan e-mail (ADR-0021) |
| Stalno opciono polje po klijentu (ambasada `31:` sa `20:`/`21:`, refakcija `11:`) | PLANNING 23, 26 |
| Korporativna kartica klijenta vrste `12` ili `14`: koji ID kupca; kartice za kupce bez PIB-a | otvoreno: `answers/buyer-data-klijenti.md`, `answers/korporacijske-kartice.md`; još nema pitanja za PURS |
| ID kupca na povraćaju na karticu ili račun | PURS-QUESTIONS 21 |
| Oznaka `dodat_na_kasi`: da li ostaje da kada se klijent sinhronizuje i ostale kase ga imaju, kako brisanje stiže do servera i ostalih kasa, „nema računa“ se broji samo u bazi ove kase (račun na drugoj kasi ne sme da se previdi), kolona u `esir.db` i na serveru | PLANNING 38 |
| Računi u banci fizičkih i stranih lica: vraćaju se samo ako web počne da povezuje izvode iz banke sa predračunima po računu uplatioca, i tada kako se čuvaju i štite kao lični podatak | PLANNING 39 |
| Objašnjenja iza jedne ikonice za informacije u zaglavlju (šta ide na račun, koja polja se ne menjaju) | PLANNING 37 |
| Nije nacrtano: prazna lista, stanje sinhronizacije, greška pri čuvanju, izlazak sa nesačuvanim izmenama, duga lista | audit C |

## 11. Gde je šta

| Šta | Fajl |
|---|---|
| Klijenti, forma po vrsti, identitet, brisanje i isključivanje, Novi klijent, Traži klijenta, korporativne kartice | `doc/adr/0021-payment-screen.md` |
| Šifarnik ID kupca, JMBG nikad na povraćaju, provere u jezgru | `doc/adr/0025-refunds-returns-and-exchanges.md` |
| `Podaci avansa`, račun za povraćaj na račun | `doc/adr/0029-advances.md` |
| `Podaci predračuna` | `doc/adr/0032-proforma.md` |
| Sinhronizacija | `doc/adr/0006-sync-outbox-and-delta-pull.md` |
| Kupci u `esir.db`, kako se podaci menjaju | `doc/adr/0020-five-parts.md` |
| Oznaka `dodat_na_kasi` na artiklima | `doc/adr/0034-articles-screen.md` |
| Fiskalna pravila: ID kupca, opciono polje, korporativne kartice, SEF | `doc/fiscalization-serbia/answers/buyer-data-klijenti.md`, `answers/korporacijske-kartice.md` |
| Šta imamo i šta nedostaje | `doc/audit/2026-12-12-klijenti-gaps.md` |
| Testovi | `doc/testovi/klijenti/` (K-01–K-11, napisani 2026-12-12, pre izmena od 2026-12-13), `doc/testovi/prodaja/p-07-kupac-pib-jmbg.md`, `p-09-vaucer.md` |
| Pravila za ekrane (48 px, velika slova, boje) | `doc/adr/0031-screen-sizes-and-scaling.md`, skill `ecrs-screens` |
| Issues koji je grade | `doc/issues/klijenti/` (01 model u jezgru, 02 sinhronizacija, 03 kupac na računu, 04 lista, 05 forma, 06 prozori); spisak `doc/issues/README.md` |
| Otvorena pitanja | `doc/PLANNING.md` (12, 20, 23, 26, 31, 35 odlučeno, 37, 38, 39), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (21) |
