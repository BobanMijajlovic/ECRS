# Računi: šta sekcija sadrži

- Status: odlučeno i nacrtano, 2026-12-13 (ADR-0033, ADR-0025, ADR-0029, ADR-0030, ADR-0031, ADR-0032, ADR-0020 i ADR-0026 su još predlozi; ADR-0011 je prihvaćen)
- Za: svakog ko pregleda sekciju, i agenta koji je programira
- Kanvas: „ECRS · Mali 1024×768 (15″)“, stranica **Računi** (mala ikonica za informacije ispred naslova stranice otvara ovaj tekst, u režimu Play); stanja predračuna su na stranici **Predračun**

Ovo je pregled sekcije Računi, tačku po tačku. Svaka tačka kaže šta korisnik može da uradi,
pravila, gde je to odlučeno, gde je nacrtano i koji issue to gradi. ADR-ovi su izvor istine: ako se
ovaj tekst i ADR ne slažu, važi ADR, a ovaj tekst se ispravlja.

Za pregled: čitajte tačku po tačku i napišite šta nedostaje ili je pogrešno uz broj tačke
(komentar na tabli na kanvasu, ili u četu). Izmena se prvo odluči, pa se upiše zajedno u ADR,
na kanvas i u ovaj tekst.

## 1. Otvaranje Računa i lista

- **Šta korisnik može:** da otvori Račune iz glavnog menija i nađe **jedan** račun: da odštampa
  kopiju (tačka 6), da ga vrati (tačke 7 do 9), ili da uradi sledeći korak avansa (tačka 11) ili
  predračuna (tačka 10).
- U Računima su svi fiskalni dokumenti izdati na ovoj kasi: prodaje i refundacije, avansi, kopije,
  predračuni i računi obuke.
- **Računi služe da se nađe račun; ništa se tu ne sabira.** Nema zbirova, podnaslova, reda sa
  statusima ni filtera po kupcu. Zbirovi su samo u Izveštajima i preseku (ADR-0024); niz avansa
  jednog kupca je samo u Avansima (ADR-0029), a Računi vode do njega (tačka 11).
- Ekran: naslov `Računi` sa jezičcima vrsta u istom redu (tačka 2); ispod jedno polje za pretragu
  i dugme za period (tačka 3); lista (tačka 4); desno panel izabranog računa (tačka 5).
- Dodir na red bira taj račun i prikazuje ga u panelu.
- **Ko sme:** dnevnik (pretraga, kopija) je otvoren kasiru i menadžeru; podrška ga samo čita.
  Povraćaj sme svaki kasir (tačka 9). ESIR jezgro proverava ulogu na svakoj komandi;
  ekran samo krije ono što korisnik ne sme.
- Odlučeno: ADR-0033 „Decision“, ADR-0020 „By role“ (Journal). Nacrtano: table
  **Računi · SVE · ПП izabran**, **PC-Racuni**. Gradi: još nema issue-a.

## 2. Jezičci vrsta

- **Šta korisnik može:** da vidi sve račune, ili samo jednu vrstu.
- Vrste su jezičci u redu zaglavlja, u istom redu sa `Računi`:
  `SVE · Promet · Refundacije · Avansi · Kopije · Predračuni · Obuka`.
- **Jedan jezičak u isto vreme.** `SVE` je podrazumevan i jedini je velikim slovima, malo veći.
  Dve vrste ne mogu zajedno (Promet + Refundacije); za to služi `SVE`.
- **Boje vrsta:**

| Vrsta | Boja |
|---|---|
| Promet | azurna `#075985` |
| Refundacije | crvena `#B91C1C` |
| Avansi | zelena `#0F766E` |
| Kopije | siva `#4B5563` |
| Predračuni | tamnožuta `#A16207` |
| Obuka | ljubičasta `#6D28D9` |

- Neizabran jezičak ima svoju boju kao traku od 5 px ispod naziva. Izabran jezičak je ispunjen tom
  bojom i ima beli tekst. Jezičci nemaju bočne ivice.
- Svaki dokument ima svoju boju gde god se pojavi: Račun azurna, Avans zelena, Predračun tamnožuta,
  Obuka ljubičasta.
- **Jezičak Predračuni nosi broj otvorenih predračuna** (otvoreni i nisu istekli), kao podsetnik;
  kad nijedan nije otvoren, broja nema. Nijedan drugi jezičak nema broj. Nema posebne stavke
  Predračuni u meniju.
- Odlučeno: ADR-0033 „Kind: one tab at a time“, „Decided the same day, recorded elsewhere“,
  ADR-0031 „Four colours, few per screen“, ADR-0032 „Where predračuni live“. Nacrtano: table
  **Računi · SVE · ПП izabran**, **Računi · tab Promet**, **Računi · tab Refundacije**,
  **Računi · tab Avansi · АП izabran**, **Računi · tab Kopije**, **Računi · tab Predračuni**,
  **Računi · tab Obuka**, **Računi, tab Predračuni · broj na tabu**. Gradi: još nema issue-a.

## 3. Pretraga i period

- **Šta korisnik može:** da nađe račun po onome što kupac donese ili kaže, ili da suzi listu na
  period.
- **Jedno polje** iznad liste (`Broj računa, firma, PIB ili skeniraj QR`) nalazi račun po:
  - njegovom broju, ili celom ПФР broju `requestedBy-signedBy-counter`;
  - nazivu firme kupca ili PIB-u;
  - **skeniranom QR kodu** (`verificationUrl` odštampan na računu, traži se po delu `vl=`).
- U polje se kuca ili skenira; nema posebnog dugmeta Skeniraj ni posebnog polja za broj.
- **Pretraga gleda sve datume**, pa dugme za period pokazuje `Svi datumi` dok u polju ima teksta.
  `×` briše polje.
- **Dugme za period**, desno od polja: `Sve` (podrazumevano), `Danas`, `7 dana`, `30 dana`,
  `6 meseci`, `Godina`; svaki izbor ima manji drugi red (`poslednjih 7 dana`, …). Izbor perioda
  briše pretragu.
- Esc zatvara listu perioda, a i dodir van nje. Esc zatvara samo ono što je najgore.
- Nema brzih perioda Juče ni Ova nedelja, ni para Od–Do.
- Odlučeno: ADR-0033 „One search field and a period button“, „Alternatives considered“, ADR-0025
  (račun se nalazi po broju, PFR broju ili QR kodu), ADR-0026 „Esc never throws work away“.
  Nacrtano: table **Računi · SVE · pretraga PIB-a**, **Računi · SVE · pretraga bez rezultata**,
  **Računi · SVE · lista perioda otvorena**. Gradi: još nema issue-a.

## 4. Lista

- **Šta korisnik može:** da na prvi pogled vidi koji je račun u svakom redu.
- **Prvi red:** mala oznaka na samom početku sa šifrom vrste računa (`ПП`, `АП`, `РП`, …) u boji
  vrste, beli tekst, 11 px; zatim datum i vreme; zatim vrsta rečima (`Promet · prodaja`,
  `Promet · refundacija`, `Avans · prodaja`, `Kopija · prodaja`, …).
- **Drugi red:** broj i kasir.
- **Srednja kolona:** kupac (`bez kupca` kad ga nema) i napomena. Za predračun napomena je njegovo
  stanje i `važi do` (`Otvoren · važi do 04.01.`).
- **Desna kolona:** iznos, ispod njega način plaćanja.
  - Kopije, predračuni i računi obuke imaju iznos sivom bojom, jer ne pomeraju novac.
  - Negativni iznosi su crveni.
- Slova: glavni tekst 16 px, sporedni 14 px, debljina najmanje 500. Oznaka vrste je jedini izuzetak
  od najmanjih 14 px.
- Odlučeno: ADR-0033 „The list“, ADR-0031 „Readable type, at least 14 px“. Nacrtano: tabla
  **Računi · SVE · ПП izabran**. Gradi: još nema issue-a.

## 5. Panel računa

- **Šta korisnik može:** da vidi izabrani račun, prati njegove veze i uradi nešto sa njim.
- **Gore (stoji):** šifra vrste u njenoj boji, vrsta rečima i ceo ПФР broj; zatim `Izdat` i
  `Kupac`, a za predračun još `Važi do`, `Uplata` i `Poziv`; poslednji red je `Ukupno`, istim
  slovima kao ostali. Ukupno se ne ponavlja dole.
- **Sredina (jedini deo koji se pomera):**
  - bela kutija sa stavkama, pa kako je plaćeno; zelena napomena kad je račun plaćen avansom;
  - ispod kutije `Veze`: veze na račune na koje se ovaj poziva i na one koji se pozivaju na njega
    (`Poziva se na …`, `Na njega se poziva …`, original, kopije). Veza bira taj račun i upisuje
    njegov broj u pretragu;
  - prodaja vraćena jednom ili više puta ima vezu na svaki ПР, a u kutiji sa stavkama svaka
    vraćena stavka ima oznaku `vraćeno · ПР <broj>`, vezu na taj ПР;
  - za avans, zeleno dugme vodi na ceo niz u Avansima (tačka 11).
- **Dole (stoji, uvek se vidi):** kratko objašnjenje kad radnja nije dozvoljena, pa dugmad za
  radnje, velikim slovima:

| Račun | Radnje |
|---|---|
| ПП | `KOPIJA`, `POVRAĆAJ` (otvara Povraćaj; isključeno kad su sve stavke vraćene) |
| ПР | `KOPIJA` (КР), `OTVORI ORIGINAL` |
| КП, КР | `OTVORI ORIGINAL` |
| АП | `NOVA UPLATA` (АП), `ISPORUKA` (АР + ПП), `KOPIJA` |
| АР | `KOPIJA` |
| РП | po stanju (tačka 10): `→ RAČUN`, `→ AVANS`, `ŠTAMPAJ PONOVO`, `OTKAŽI` |

- Odlučeno: ADR-0033 „The detail panel“, ADR-0031 „Detail panels: total on top, buttons always
  reachable“, „Action buttons in capitals“, ADR-0025 „Afterwards“, ADR-0029 „Finding a chain“.
  Nacrtano: table **Računi · SVE · ПП izabran**, **Računi · tab Promet**,
  **Računi · tab Refundacije**, **Računi · tab Kopije**, **Računi · tab Avansi · АП izabran**,
  **Računi · tab Avansi · АР izabran**, **Računi · tab Predračuni**. Gradi: još nema issue-a.

## 6. Kopija

- **Šta korisnik može:** da kupcu da još jedan papir nekog računa.
- **Kopija prvo pita:** svako `KOPIJA` (na ПП, ПР, АП ili АР) otvara prozor `Štampati kopiju?` sa
  računom (šifra vrste, vrsta, ПФР broj, datum, iznos) i
  `Kopija nije fiskalni račun. Izdaje se nova kopija (КП) i štampa.` (КР za ПР ili АР).
  - `OTKAŽI`, Esc i dodir van prozora ga zatvaraju; ništa se ne šalje i ne štampa.
  - `ŠTAMPAJ KOPIJU` izdaje jednu kopiju, novi dokument koji potpisuje PFR i koji se poziva na
    original, i štampa je. Isključuje se od prvog dodira, pa dupli dodir daje jednu kopiju.
  - Panel zatim kaže `Kopija КП <broj> odštampana`, a kopija se pojavi pod `Veze` i na jezičku
    Kopije.
- Zašto pita: svaka kopija je novi PFR dokument; pogrešan dodir ne sme da košta jedan. Broj kopija
  nije ograničen; svaka se potvrđuje.
- **Sačuvani žurnal originala se nikad ne štampa kao kopija.** Kupac koji traži još jedan papir
  uvek dobija КП ili КР preko PFR-a.
- Račun koji se nije odštampao daje se ponovo na isti način, kao kopija preko PFR-a; dnevnik ga
  vodi kao `not printed` dok se kopija ne odštampa.
- КП ili КР ima samo `OTVORI ORIGINAL`.
- Testovi: `doc/testovi/racuni/` R-01 (prozor), R-02 (КП po propisima); pravila K u
  `doc/testovi/propisi.md`.
- Odlučeno: ADR-0033 „Kopija asks first“, ADR-0020 „One paper per receipt“, „When a receipt didn't
  print“. Nacrtano: table **Računi · tab Promet**, **Računi · Promet · KOPIJA: potvrda**,
  **Računi · tab Kopije**, **Računi · tab Refundacije**. Gradi: još nema issue-a.

## 7. Povraćaj: otvaranje, razlog i stavke

- **Šta korisnik može:** da vrati račun, ceo ili neke njegove stavke.
- **Povraćaj je deo Računa**, nije stavka u bočnom meniju. Uvek kreće od originala:
  Računi → ПП → `POVRAĆAJ`. `NAZAD` vraća u Račune sa istim izabranim računom.
- Vratiti se mogu samo računi iz dnevnika ove kase (i oni potpisani zamenjenom PURS karticom ove
  kase).
- **Kasir prvo bira razlog;** od njega zavisi šta jezgro izdaje:

| Razlog | Jezgro izdaje | ID kupca | Stavke |
|---|---|---|---|
| `Vraćanje robe` (novac nazad) | ПР sa pozivom na original | dokument kupca (tačka 8) | izabrane stavke, svaka cela |
| `Zamena robe` (zamena) | ПР za vraćene stavke, pa Prodaja za novu robu (običan ПП) | kao kod vraćanja | izabrane stavke |
| `Greška na računu` (poništavanje) | ПР sa `10:<naš PIB>`, pa ispravan račun | naš PIB, upisan i zaključan | sve stavke, zaključane |

- **Stavke dolaze samo sa originalnog računa:** naziv, GTIN, jedinična cena, popust i poreska
  oznaka tačno kao na originalu, nikad iz današnjeg kataloga.
- **Delimičan povraćaj samo po celim stavkama.** Stavka se vraća sa celom količinom ili nikako.
  Dodir na stavku (ceo red) je bira, drugi dodir poništava izbor. Nema količine za kucanje, pa
  Povraćaj **nema tastaturu**. `Vrati ceo račun` bira sve stavke koje još nisu vraćene.
- **Račun može da se vraća više puta**, svaki put druge stavke; stavka se nikad ne vraća dvaput.
  Već vraćena stavka ostaje u listi, siva i ne može da se izabere, sa vezom na svoj ПР.
- Račun vraćen u celosti se i dalje otvara, ali piše `Ceo račun je vraćen` i ništa ne može da se
  izabere; `POVRAĆAJ` na njemu u Računima je isključen, sa tom rečenicom kao razlogom.
- Kupac koji vraća 1 od 2 komada u jednoj stavci: `Zamena robe`, cela stavka se vraća, a komad koji
  zadržava prodaje se ponovo na novom ПП.
- Odlučeno: ADR-0025 „Decision“, „Consequences“. Nacrtano: tabla **Povraćaj · vraćanje robe**
  (**PC-Povracaj**). Gradi: još nema issue-a.

## 8. Povraćaj: ID kupca i kako se novac vraća

- **Šta korisnik može:** da upiše dokument kupca i vidi gde novac ide.
- **ID kupca:**
  - obavezan kad se novac vraća u gotovini;
  - vidi se, ali nije obavezan kad se vraća na karticu ili račun (PURS pitanje 21);
  - fizičko lice se nikad ne označava JMBG-om;
  - vrsta iz šifarnika (svih 19 šifara), broj proverava jezgro (PIB 9 cifara sa kontrolnom cifrom,
    JMBG 13 sa kontrolnom cifrom, ostali ne smeju biti prazni; `BUYER_ID_INVALID`);
  - ako je original imao ID kupca, upisan je. Promena vrste briše broj.
- **Novac se vraća samo kako je došao:** samo na načine plaćanja kojima je original plaćen, i nikad
  više po načinu nego što je u njemu ostalo. Ekran nikad ne nudi drugi način
  (`REFUND_PAYMENT_TYPE_NOT_PAID`).
  - Jedan način plaćanja: jedan red koji se samo čita, `Vraća se: Kartica 1.250,00`.
  - Više načina, a povraćaju ne trebaju svi: po jedan red za način koji ide prvi, svaki sa celim
    ishodom (`Prvo gotovina`, `Prvo kartica`); podrazumevano Gotovina kad original ima gotovinu.
    Ništa se ne kuca, nema slobodne podele.
  - Kad povraćaju trebaju svi načini u celosti, izbora nema: plaćanja su kao na originalu.
- **Izuzetak `Drugi način plaćanja…`** (malo dugme ispod redova), kad način sa originala nije
  moguć: prvo upozorenje `Novac se vraća kako je naplaćen …` sa `Odustani` kao podrazumevanim
  (Enter, Esc), pa razlog (`Kupac nema karticu`, `Kartica ugašena`, `Terminal odbija povraćaj`,
  `Drugo` + tekst), pa menadžerov PIN za izuzetke od 6 cifara ako podešavanje to traži, pa načini
  kojima original nije plaćen, prvo Gotovina.
  - Podešavanje (Podešavanja → Povraćaj, samo menadžer): `Uz PIN za izuzetke` (podrazumevano),
    `Bez PIN-a`, `Zabranjeno` (nema dugmeta).
  - Svaki izuzetak ide u dnevnik izmena i na presek (`Povraćaj drugim načinom: 1 · 700,00`).
- **Deo u gotovini:** fioka se otvara, a КР za potpis kupca štampa se odmah posle ПР.
  **Deo na kartici:** kasir vraća na terminalu (`Vrati na terminalu: Kartica 100,00`); nema КР kad
  ništa ne ide u gotovini.
- Iznos je uvek zbir izabranih stavki.
- Odlučeno: ADR-0025 „The buyer's ID“, „How the money goes back“, ADR-0030. Nacrtano: tabla
  **Povraćaj · vraćanje robe** (**PC-Povracaj**). Gradi: još nema issue-a.

## 9. Povraćaj: zamena, poništavanje, ko sme, posle

- **Zamena:** ПР se isplaćuje kao kod vraćanja; zatim se otvara Prodaja sa
  `Zamena: 1.250,00 RSD vraćeno` iznad računa, a nova roba je običan ПП. Kasir naplaćuje ili vraća
  samo razliku.
- **Poništavanje (`Greška na računu`):** samo ceo račun, stavke i ID kupca su zaključani. Ekran
  pokazuje pravilo iz uputstva: ponovno izdavanje sa ID kupca koji original nije imao dozvoljeno je
  samo odmah posle prodaje. Posle ПР otvara se Prodaja sa istim stavkama za ispravan račun.
  - Kad original nosi `10:` PIB, na kraju se nudi `Obaveštenje kupcu`: odštampano ili poslato
    mejlom obaveštenje sa oba broja računa, čuva se u dnevniku.
  - Pogrešan povraćaj se poništava na isti način (još jedan ПР sa našim PIB-om); samo menadžer dok
    ne stigne odgovor na PURS pitanje 22.
- **Ko sme:** svaki kasir, bez dozvole i bez PIN-a menadžera (korisnik, 2026-12-14, potvrđeno
  2026-12-17; ADR-0020, ADR-0025). ПР nosi prijavljenog kasira.
- **Koji PFR:** aktivni (PURS pitanje 15).
- **Posle:** na kraju se vidi PFR broj ПР-a i, za gotovinu, da je КР odštampan i da ga kupac
  potpisuje. U Računima ПР ima vezu na original, a original na svaki ПР (tačka 5). Roba se vraća na
  stanje (ADR-0020); povraćaj se računa na dan kad je urađen (ADR-0024).
- Odlučeno: ADR-0025 „Exchange“, „Cancellation (Greška na računu)“, „Who may“, „Which PFR“,
  „Afterwards“, ADR-0020 (uloge, stanje robe). Nacrtano: tabla **Povraćaj · vraćanje robe**
  (**PC-Povracaj**). Gradi: još nema issue-a.

## 10. Predračuni u Računima

- **Šta korisnik može:** da nađe predračun, vidi njegovo stanje, napravi od njega račun ili avans,
  odštampa ga ponovo, ili ga otkaže.
- Jezičak Predračuni ima svaki predračun izdat na ovoj kasi, u bilo kom stanju; stanje piše u redu
  (tačka 4). Predračun se vidi i koristi samo na kasi koja ga je izdala.
- **Stanja i radnje:**

| Stanje | Značenje | Radnje |
|---|---|---|
| `Otvoren` | izdat, ništa nije vezano | `→ RAČUN`, `→ AVANS`, `ŠTAMPAJ PONOVO`, `OTKAŽI` |
| `Otvoren · istekao` | otvoren, `važi do` je prošao (prikazuje se, ne čuva) | kao `Otvoren`; → Račun i → Avans posle `Predračun je istekao 15.01. Nastaviti?` |
| `U avansu` | od njega je izdat АП; prati se u Avansima | `OTVORI AVANS`, `ŠTAMPAJ PONOVO`; `OTKAŽI` isključeno, sa razlogom |
| `Realizovan` | izdat je konačni ПП | `ŠTAMPAJ PONOVO`; `OTKAŽI` isključeno, sa razlogom |
| `Otkazan` | otkazan, sa svojim РР | `ŠTAMPAJ PREDRAČUN`, `ŠTAMPAJ РР` |

- Predračun nema zakonski rok: ostaje otvoren dok se ne iskoristi ili otkaže.
- **`→ RAČUN`** prenosi stavke i kupca u Prodaju (zaglavlje `RAČUN · po predračunu <counter>`);
  **`→ AVANS`** u + NOVI AVANS (samo uz Naprednu klasu). Svaka izmena stavki prvo pita
  `Izmena prekida vezu sa predračunom <counter>. Nastaviti?`; promena kupca ne pita.
- **`OTKAŽI`**, samo dok ništa nije vezano, otvara `Otkazati predračun?`:
  `Otkazati predračun <counter>? Poreskoj se šalje storno (РР).` sa `OTKAŽI I ŠTAMPAJ`,
  `OTKAŽI BEZ ŠTAMPE` i `NAZAD`. Oba prvo šalju РР (iste stavke i ID kupca, poziv na РП, bez novca,
  bez poreza); prvo ga zatim i štampa. Stanje postaje `Otkazan`. Otkazivanje samo na kasi se ne
  nudi.
  - Prozor se zatvara sa `NAZAD`, Esc i dodirom van njega; Esc prvo zatvara ono što je najgore.
- **`ŠTAMPAJ PONOVO`:** ponovo sačuvani tekst žurnala, sa `ПОНОВЉЕНА ШТАМПА` ispod završnog reda.
  Nema novog РП, i nije Копија.
- **`ŠTAMPAJ РР`** na otkazanom predračunu, bilo kad: sačuvani tekst РР; prva štampa nosi
  `Predračun <counter> je otkazan.`, od druge `ПОНОВЉЕНА ШТАМПА`.
- Predračun nije ni u jednom zbiru prodaje, gotovine ili poreza, i ne menja stanje robe.
- Testovi: `doc/testovi/predracun.md`.
- Odlučeno: ADR-0032 „Where predračuni live“, „A predračun record“, „Actions on an opened
  predračun“, ADR-0033 „The detail panel“, ADR-0029 (`Otvori avans` u Računima). Nacrtano: table
  **Računi · tab Predračuni**, **Računi, tab Predračuni · broj na tabu**,
  **Predračun u avansu**, **Istekao predračun**, **Realizovan predračun**,
  **Otkaži predračun · potvrda**, **Otkazan predračun**, **→ Račun po predračunu K1-20**,
  **→ Avans po predračunu K1-20**. Gradi: još nema issue-a.

## 11. Avansi u Računima

- **Šta korisnik može:** da nađe račun avansa, nastavi njegov niz, ili odštampa kopiju.
- АП nudi `NOVA UPLATA` (novi АП u nizu), `ISPORUKA` (АР + ПП) i `KOPIJA`; АР samo `KOPIJA`
  (tačka 5).
- `Veze` pokazuje oba smera: na šta se račun poziva i šta se poziva na njega (više njih kad АР ima
  i ПП i kasniji АР), svaka otvara taj račun.
- Zeleno dugme (`Ceo avans K1-14 …`) otvara ceo niz u Avansima. Sam niz, njegovi artikli i zbirovi
  su samo u Avansima.
- ПП plaćen avansom ima zelenu napomenu o avansu u kutiji sa stavkama.
- **Pogrešan АП** (greška kasira) ispravlja se iz Računa, ne iz Avansa: АР sa `10:<naš PIB>`, sa
  pozivom na pogrešan АП, sa svim njegovim stavkama; dozvoljeno samo dok je pogrešan АП poslednji u
  nizu. Gde je njegovo dugme u Računima nije odlučeno (tačka 12).
- Odlučeno: ADR-0033 „The detail panel“, ADR-0029 „Finding a chain (Avansi)“, „Cancelling a wrong
  АП“. Nacrtano: table **Računi · tab Avansi · АП izabran**, **Računi · tab Avansi · АР izabran**.
  Gradi: još nema issue-a.

## 12. Podaci i jezgro

- **Pretraga:** jezgro traži kroz sve račune ove kase: broj, ПФР broj, naziv kupca, PIB i link za
  proveru, sa indeksom u `esir.db`, nezavisno od perioda.
- **Dnevnik:** svaki račun sa tekstom žurnala i linkom za proveru čuva se u `esir.db`, može da se
  pretražuje na uređaju, najmanje poslednjih 30 dana; ponovna štampa, povraćaji i izveštaji koriste
  ga. Izdati računi i dnevnik se nikad ne menjaju: greška se ispravlja računom povraćaja ili
  poništavanja.
- **`esir-api`:** `journal.search`, `receipt.copy`; `receipt.find { pfrNumber | verificationUrl }`,
  `receipt.refundable { receiptId }`, `receipt.refund { receiptId, reason, lines, buyerId,
  firstPaymentType? }`. Greške: `RECEIPT_NOT_FOUND`, `REFUND_LINE_ALREADY_REFUNDED`,
  `REFUND_PAYMENT_TYPE_NOT_PAID`, `BUYER_ID_REQUIRED`, `BUYER_ID_INVALID`, `NOT_ALLOWED`,
  `MANAGER_PIN_INVALID`.
- Jezgro pamti, za svaku stavku originala, ПР koji ju je vratio, a za svaki originalni račun novac
  već vraćen po načinu plaćanja.
- Zapis predračuna čuva potpisan РП, važi do, podatke za uplatu, napomene, sačuvani tekst žurnala
  i veze na ПП / АП napravljene od njega.
- Kopije, predračuni i računi obuke nisu prodaja i ne menjaju stanje robe.
- Svaki račun pamti koji PFR ga je potpisao; povraćaj ili kopija se poziva na original po njegovom
  broju.
- Odlučeno: ADR-0033 „Consequences“, ADR-0011 „The ESIR's electronic journal“, ADR-0020 (dnevnik,
  vrste računa, `esir.db`), ADR-0025 „`esir-api`“, ADR-0030 „One check in the ESIR core“,
  ADR-0032 „A predračun record“. Gradi: još nema issue-a.

## 13. Nije u ovoj sekciji, ili kasnije

| Šta | Gde |
|---|---|
| Režim obuke (ОП, ОР): odlučen u ADR-0038 (režim kase u prvim danima; u Računima ОП ima POVRAĆAJ dok obuka traje, posle ništa) | ADR-0038 |
| Gde je dugme za poništavanje pogrešnog АП; kako se niz nastavlja posle njega | ADR-0029; PURS-QUESTIONS 27 |
| Povraćaj računa koji nije u dnevniku ove kase (druga kasa ili ESIR, stara fiskalna kasa) | PLANNING 36, 6 |
| Rok za povraćaj u radnji, prikazan ili sproveden u Povraćaju | PLANNING 7 |
| Povraćaj računa izdatog pre promene poreske stope | PLANNING 8, PURS-QUESTIONS 20 |
| ID kupca na povraćaju na karticu ili račun | PURS-QUESTIONS 21 |
| Zamena kao ПР + ПП | PURS-QUESTIONS 19 |
| Poništavanje pogrešnog povraćaja | PURS-QUESTIONS 22 |
| Povraćaj ili kopija na drugom PFR-u, ne onom sa originala | PURS-QUESTIONS 15 |
| Ponovna štampa posle kvara štampača je Копија | PURS-QUESTIONS 17; provera štampača pre potpisa: PLANNING 25 |
| Koliko dnevnik ostaje na kasi posle 30 dana | PLANNING 9 |
| Predračun: plaćanje na РП i РР, poziv АП → РП, ID kupca na РР | PURS-QUESTIONS 29, 30, 31 |
| Predračun van štampača računa (`Štampaj na…`, PDF, mejl) | PLANNING 27 |
| Predračun ili avans na drugoj kasi | PLANNING 28, 18 |
| Zbirovi dana ili perioda | Izveštaji i presek (ADR-0024), ne Računi |

## 14. Gde je šta

| Šta | Fajl |
|---|---|
| Računi: jezičci, pretraga, period, lista, panel, radnje, Kopija | `doc/adr/0033-racuni-finding-a-receipt.md` |
| Povraćaj: razlozi, stavke, ID kupca, vraćanje novca, zamena, poništavanje, `esir-api` | `doc/adr/0025-refunds-returns-and-exchanges.md` |
| Novac se vraća kako je došao, izuzetak i njegovo podešavanje | `doc/adr/0030-money-goes-back-the-way-it-came.md` |
| Predračuni: stanja, radnje, Otkaži i РР | `doc/adr/0032-proforma.md` |
| Avansi: niz, veze, pogrešan АП | `doc/adr/0029-advances.md` |
| Dnevnik, kopije, uloge, stanje robe po vrsti računa | `doc/adr/0020-five-parts.md`, `doc/adr/0011-pfr-integration.md` |
| Zbirovi i presek | `doc/adr/0024-sales-reports-and-day-closing.md` |
| Esc i zaštićen unos | `doc/adr/0026-guarded-input-and-plain-messages.md` |
| Pravila za ekrane (48 px, velika slova, boje, paneli, 14 px) | `doc/adr/0031-screen-sizes-and-scaling.md`, skill `ecrs-screens` |
| Šta imamo i šta nedostaje | `doc/audit/2026-12-10-gap-audit.md` |
| Testovi | `doc/testovi/racuni/` (R-01, R-02), `doc/testovi/predracun.md`, `doc/testovi/propisi.md`, `doc/testovi/avansi/` (slučajevi 4, 7: КР) |
| Issues koji je grade | još nema (`doc/issues/README.md`) |
| Otvorena pitanja | `doc/PLANNING.md` (6, 7, 8, 9, 18, 25, 26, 27, 28, 36), `doc/fiscalization-serbia/PURS-QUESTIONS.md` (15, 17, 19, 20, 21, 22, 27, 29, 30, 31) |
