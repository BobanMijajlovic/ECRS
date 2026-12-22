# Artikli: šta sekcija sadrži

- Status: odlučeno i nacrtano, 2026-12-12 (ADR-0034, ADR-0035, ADR-0036 prihvaćeni)
- Za: svakog ko pregleda sekciju, i agenta koji je programira
- Kanvas: „ECRS · Mali 1024×768 (15″)“, stranica **Artikli** (mala ikonica za informacije ispred naslova stranice otvara ovaj tekst, u režimu Play)

Ovo je pregled sekcije Artikli, tačku po tačku. Svaka tačka kaže šta korisnik može da uradi,
pravila, gde je to odlučeno, gde je nacrtano i koji issue to gradi. ADR-ovi su izvor istine: ako se
ovaj tekst i ADR ne slažu, važi ADR, a ovaj tekst se ispravlja.

Za pregled: čitajte tačku po tačku i napišite šta nedostaje ili je pogrešno uz broj tačke
(komentar na tabli na kanvasu, ili u četu). Izmena se prvo odluči, pa se upiše zajedno u ADR,
na kanvas i u ovaj tekst.

## 1. Lista artikala

- **Šta korisnik može:** da vidi sve artikle radnje; da otvori jedan i izmeni ga; da započne novi.
- Zaglavlje: brojevi, dugme upozorenja `⚠ N` (samo dok neki artikli ne mogu da se prodaju, tačka 4),
  zupčanik (otvara Podešavanja artikala, tačka 7) i `NOVI ARTIKAL`.
- Red je dugme za izmenu: dodir bilo gde na redu otvara artikal. Nema kolone sa olovkom.
- Barkod je prikazan sitno i sivo ispod PLU; nema kolone za barkod.
- Kategorija je običan tekst: kategorije nemaju svoje boje.
- Suspendovan artikal ima žutu značku `Suspendovan` posle naziva.
- Odlučeno: ADR-0034 „The list“. Nacrtano: tabla **Artikli**. Gradi: issue 4.

## 2. Pretraga i filteri

- **Pretraga** po nazivu, PLU ili barkodu.
- **Filteri**, svaki je padajuća lista: **Kategorija**, **Oznaka** (sa `· ne prodaje se` posle oznake
  koja ne može da se prodaje) i **Status** (`Svi`, `Aktivni`, `Suspendovani`).
- Još jedan filter, samo kada se lista otvori iz dijaloga Vaga: značka `barkod počinje sa 23`,
  uklanja se sa ×.
- Odlučeno: ADR-0034 „The list“. Nacrtano: tabla **Artikli**. Gradi: issue 4.

## 3. Novi artikal i izmena artikla

- **Obavezno:** naziv, cena, poreska oznaka, i PLU ili barkod (bar jedno od ta dva).
  `SAČUVAJ ARTIKAL` ostaje neaktivno dok se oni ne unesu. Kategorija i jedinica mere nisu obavezne.
- **Naziv:** najviše 40 znakova. Ne sme da počinje jednom ili dve cifre i dvotačkom (`10:`,
  `00 :`): to su PURS kodovi (avans, poklon, vaučer) koje samo ESIR dodaje stavkama računa.
  Odbijaju ga forma, uvoz, jezgro i baza podataka.
- **PLU:** broj od 1 do 99 999 999, jedinstven; `0001` je `1`.
- **Barkod:** jedan po artiklu, samo cifre, najviše 15, jedinstven. Barkod od 13 cifara koji počinje
  prefiksom vage koji je uključen (tačka 8) odbija se na `SAČUVAJ`: upozorenje
  `Ovaj barkod je za vagu` samo sa `OK`; polje za barkod postaje tamnožuto i ništa se ne čuva.
- **Kategorija:** bira se u dijalogu koji ima red za dodavanje. Novi artikal počinje sa `Bez kategorije`.
- **Jedinica mere:** padajuća lista sa redom za dodavanje. Prva i podrazumevana je `kom (bez štampe)`:
  jedinica se ne čuva, na računu je samo naziv. Zatim `kom` (štampa se `Naziv /kom`), `kg`, `l`, `m`
  i jedinice koje je radnja sama dodala. Napomena ispod polja objašnjava razliku i da roba koja se
  prodaje na meru mora da ima `kg`, `l` ili `m`.
- **Poreska oznaka:** svaka oznaka koju PFR vrati (`/status`). Oznaka koja nije dozvoljena za firmu
  (tačka 10) prikazana je kao neaktivna i ne može da se izabere. **Podrazumevano na novom artiklu:**
  oznaka poslednjeg artikla unetog na ovoj kasi ako je još dozvoljena, inače prva dozvoljena.
- **Cena:** bruto, cifre i jedan zarez, najviše 2 decimale; ispod nje se prikazuju osnovica i PDV.
- **Pregledi:** pločica tačno kao na Prodaji (dva reda, naziv i cena, bez senke) i stavka na računu
  (jedinica samo kada postoji).
- **Na Izmeni:** kategorija i jedinica mogu da se promene ili uklone (`Bez kategorije`,
  `kom (bez štampe)`).
- Nije na formi: podešavanje promene cene po artiklu (cena svakog artikla može da se promeni pri
  prodaji; to pripada sekciji Račun, PLANNING 29 b), „prikaži na ekranu prodaje“ (pločice se prave
  u Brzom izboru, ADR-0022), zalihe (vode se na webu, PLANNING 29 c).
- Odlučeno: ADR-0034 „The article form“, ADR-0013, ADR-0036. Nacrtano: table **Novi artikal**,
  **Izmena artikla**, **Novi artikal · barkod počinje sa 21**. Gradi: issue 1 i 5.

## 4. Artikli koji ne mogu da se prodaju

- Artikal ne može da ide na račun kada njegova poreska oznaka nije dozvoljena (tačka 10) ili je PFR
  više ne vraća (posle promene stope).
- Žuto dugme `⚠ N` na listi otvara `Artikli koji ne mogu da se prodaju`: svaki artikal, njegov PLU i
  razlog (`Oznaka Ж: PFR je više ne vraća`, `Oznaka А: nije dozvoljena`), i `ZATVORI`. Na listi je
  značka njihove oznake crvena.
- Radnja ih ispravlja tako što promeni oznaku na formi ili kroz uvoz.
- Odlučeno: ADR-0034 „The list“. Nacrtano: tabla **Artikli**. Gradi: issue 1 i 4.

## 5. Suspendovanje i brisanje

- **Aktivan | Suspendovan** na formi. Suspendovan artikal zadržava sve svoje podatke i ne može da ide
  na račun (sezonska roba, roba koje privremeno nema). Na Prodaji njegova pločica ostaje, siva.
- **`OBRIŠI ARTIKAL`** (samo na Izmeni) prvo pita, uz spisak šta nestaje a šta ostaje, savet da se
  artikal radije suspenduje, i `OTKAŽI` / `SUSPENDUJ` / `OBRIŠI`.
- Brisanje samo označi artikal kao obrisan: izveštaji zadržavaju njegov naziv, a PLU i barkod se
  oslobađaju. Izdati računi čuvaju svoju kopiju stavke, pa se na njima ništa ne menja.
- Odlučeno: ADR-0034 „Suspending and deleting“. Nacrtano: tabla **Izmena artikla**. Gradi:
  issue 1 i 5.

## 6. Uvoz i izvoz (CSV)

- Obavezno za odobrenje (vodič v1.17 Deo 11 П6). U Podešavanjima artikala: `PREUZMI ŠABLON`,
  `IZVEZI`, `UVEZI`.
- **Fajl:** `plu;barkod;naziv;jedinica;oznaka;cena;kategorija`, `;`, decimalni zarez. Artikal se
  traži po PLU, inače po barkodu; ako se ne nađe ni po jednom, to je novi artikal.
- **Zameni ili zadrži:** prazna ćelija zadržava staru vrednost; `-` je briše (kategorija, barkod,
  jedinica). `-` u obaveznoj koloni (naziv, oznaka, cena) je greška. Novi artikal mora da ima
  naziv, oznaku i cenu.
- **Korak 1, ceo fajl mora da bude ispravan:** svaka greška je navedena sa redom, kolonom i šta treba
  uraditi; ništa se ne čuva dok ijedna greška postoji.
- **Nove kategorije i jedinice** u fajlu: jedno da-ili-ne za ceo fajl. **Suspendovani artikli**
  u fajlu: pita se pre koraka 2.
- **Korak 2, kontrola svake izmene:** tabela artikala, novi redovi zeleni, izmenjene ćelije plave sa
  precrtanom starom vrednošću. Svaka izmena se prihvata ili se stara vrednost zadržava, jedna po jedna
  ili za celo polje (`PRIHVATI SVE IZMENE` → `Izmene po poljima`). `POTVRDI UVOZ` tek kada je o svima
  odlučeno, i još jednom pita.
- Poreska oznaka koja nije dozvoljena je upozorenje, ne greška: artikal se uvozi, ali ne može da se
  prodaje (tačka 4).
- Uvoz nikad ne briše niti suspenduje artikal kog nema u fajlu. Izvoz upisuje svaki aktivan
  artikal, pa izvezeni fajl uvek može da se uveze nazad.
- Može da se izabere samo `.csv` (sistemski prozor za izbor fajla).
- Odlučeno: ADR-0035 (sa primerom fajla i njegovim rezultatom). Nacrtano: table **Uvoz artikala**
  (greške, nove kategorije, suspendovani, izmene). Gradi: issue 3 i 7.

## 7. Podešavanja artikala: kategorije i jedinice mere

- Zupčanik na listi. Jedan ekran bez skrolovanja: **Uvoz i izvoz**, **Kategorije**,
  **Jedinice mere**, **Vaga** (tačka 8).
- **Kartice samo prikazuju:** broj (`12 od 20 kategorija`), `+ DODAJ` u gornjem desnom uglu,
  prvih 5 naziva sa brojem artikala, zatim `… i još N · prikaži sve`.
- `+ DODAJ` otvara mali dijalog: jedno polje, njegova poruka, `OTKAŽI` / `DODAJ`.
- Dodir na spisak otvara sve stavke u dijalogu, u dve kolone, bez skrolovanja: naziv se menja kucanjem,
  onaj koji se ne koristi briše se sa ×, `ZATVORI`. Tamo nema `+ DODAJ`.
- **Kategorije:** najviše 20 po radnji, svaki naziv najviše 20 znakova, na artiklu nije obavezna.
  **Jedinstvene po značenju:** velika i mala slova, `č`/`c`, razmaci, `_` i `-` se ne računaju, pa je
  `Piće` = `PIĆE` = `pice` i `Kućna hemija` = `kucna_hemija`. Briše se samo kada je nijedan artikal
  ne koristi.
- **Jedinice mere:** `kom`, `kg`, `l`, `m` su ugrađene i nikad se ne brišu. Radnja dodaje svoje:
  najviše 3 znaka, prvi je slovo, ostali slova ili cifre (`pak`, `m2`), jedinstvene na isti način,
  brišu se samo kada se ne koriste. Svaka jedinica može da se prodaje sa do 3 decimale.
- Izmene se čuvaju odmah i šalju na sve kase.
- Odlučeno: ADR-0034 „Podešavanja artikala“. Nacrtano: table **Podešavanja artikala**,
  **Kategorije**, **Nova kategorija**, **Jedinice mere**. Gradi: issue 1 i 6.

## 8. Vaga: etikete sa vage i roba koja se prodaje na težinu

- **Prefiksi 20–29:** kartica **Vaga** pokazuje koji prefiksi su etikete sa vage; `PODESI` otvara
  prekidač za svaki prefiks (`Vaga · masa u gramima` ili `Ne koristi · običan barkod artikla`).
- Jedan format etikete: `2X CCCCC MMMMM K` (šifra artikla od 5 cifara, masa u gramima, kontrolna
  cifra). Šifra se prvo traži kao barkod, zatim kao PLU. Nikad etikete sa cenom.
- Uključivanje prefiksa se odbija dok postoje artikli sa barkodom koji počinje njime: upozorenje kaže
  koliko ih je, a `PRIKAŽI ARTIKLE` otvara listu sa tim filterom.
- **Prekidač `Artikal na kg ili g samo sa otkucanom masom`** (na kartici, podrazumevano isključen):
  kada je uključen, artikal koji se prodaje na kg ili g, a unet je bez otkucane mase, ne dodaje se,
  i Prodaja kaže `„Jabuke“ se prodaje na kg. Unesi masu, pa ×.`; kada je isključen, dobija 1 kg.
  Nema dijaloga za kucanje mase.
- Kod od 13 cifara koji počinje sa 20–29 nikad se ne šalje PFR-u kao `gtin`.
- Odlučeno: ADR-0036. Nacrtano: table **Etikete sa vage**, **Prodaja · artikal na kg bez mase**.
  Gradi: issue 2 i 6.

## 9. Stavka na računu

- Naziv sa dodatim ` /jedinica` kada artikal ima jedinicu (`Mleko /l`), samo naziv kada je nema
  (`kom (bez štampe)`). Jedinica ne može da se pošalje posebno: polje `unit` u TaxCore-u je pitanje
  za PURS (PURS-QUESTIONS 33).
- Odlučeno: ADR-0013, ADR-0034. Gradi: issue 1.

## 10. Poreske oznake: dozvoljene ili ne

- Svaka oznaka koju PFR vrati ima podatak da li je dozvoljena za firmu ili nije. To je sve što Artikli
  znaju: dozvoljena može da se izabere, nedozvoljena je neaktivna na formi, upozorenje u uvozu, a
  artikal sa njom ne može da se prodaje.
- Kako se taj podatak postavlja (automatski, iz PIB-a firme) odlučuje se kasnije, van Artikala
  (PLANNING 24; PURS-QUESTIONS 34 pita da li PFR može da ga da).
- Odlučeno: ADR-0034, PLANNING 24. Gradi: issue 1.

## 11. Podaci

- `items`: PLU, barkod, naziv, jedinica (prazno = `kom (bez štampe)`), kategorija (nije obavezna),
  poreska oznaka, cena, aktivan, obrisan, koja kasa ga je napravila i kada.
- `categories` (najviše 20), `units` (četiri ugrađene plus jedinice radnje), poreske oznake sa
  podatkom da li su dozvoljene, `shop_settings` (deset prefiksa vage, prekidač za masu).
- Jezgro u `pos-domain` drži svako pravilo; ekrani samo šalju komande (ADR-0020). Kasa sinhronizuje
  sve sa serverom (ADR-0006).
- Odlučeno: ADR-0013, ADR-0034, ADR-0036. Gradi: issue 1 i 2.

## 12. Nije u ovoj sekciji, ili kasnije

| Šta | Gde |
|---|---|
| Poruke na Prodaji: etiketa sa vage, nepoznata šifra (`Dodaj novi artikal`), suspendovan artikal, oznaka koja nije dozvoljena | PLANNING 34, kada se bude radila Prodaja |
| Promena cene pri prodaji, i ko sme da je menja | sekcija Račun, PLANNING 29 b |
| Kako se poreska oznaka postavlja kao dozvoljena | PLANNING 24, PURS-QUESTIONS 34 |
| Zalihe, artikli na webu i njihova sinhronizacija sa kasama | PLANNING 29 c, 33 |
| Šta Srbija propisuje za 20–29, vaga povezana sa kasom | PLANNING 32 |
| Da li PLU mora da bude na računu; polje `unit` | PURS-QUESTIONS 32, 33 |

## 13. Gde je šta

| Šta | Fajl |
|---|---|
| Lista, forma, podešavanja, suspendovanje i brisanje | `doc/adr/0034-articles-screen.md` |
| Uvoz i izvoz | `doc/adr/0035-article-import-export.md` |
| Vage | `doc/adr/0036-scales.md` |
| Tabela `items`, PLU i barkod, jedinica na računu | `doc/adr/0013-catalog-multiple-barcodes.md` |
| Količine i novac | `doc/adr/0012-money-and-tax.md` |
| Pravila za ekrane (48 px, velika slova, boje) | `doc/adr/0031-screen-sizes-and-scaling.md`, skill `ecrs-screens` |
| Issues koji je grade | `doc/issues/artikli/01–07` |
| Otvorena pitanja | `doc/PLANNING.md` (24, 29, 32, 33, 34), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (32–34) |
