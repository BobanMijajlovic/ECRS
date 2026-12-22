# P-24 Račun po avansu: the advance's receipt, pay the rest

C. Receipt kind · [all sale tests](README.md)

**RAČUN** on an advance in Avansi, or `Vrsta računa` → **Račun po avansu** and the advance
picked in Prodaja, opens Prodaja with every article of the advance that is still waiting.
The cashier may delete a line or lower its quantity. The cashier may never raise a quantity,
change a price or add an article (ADR-0029 "Items of Račun po avansu are locked", 2026-12-15).
The advance covers at most the receipt, and the buyer pays only the rest. When the receipt is
smaller than the money on the advance, the cashier answers one question: keep the rest on the
advance, or give it back (ADR-0029 "Račun from the chain: the delivery screen").

- Fiscal detail: [avansi.md](../avansi.md) C-01, C-04 and E-05.
- Design: `S9-Prodaja-PoAvansu`, `S9-Prodaja-IzborAvansa`, `S9-Prodaja-IsporukaStavka`.

Advances of the canvas mock:
- `…-18388`, Jelena Simić: Sto 1 × 600 Ђ and Stolica 4 × 100 Е, paid 700 (cash), the last АП
  `…-18388`.
- `…-20`, Milan Petrović: Brašno T-500 200 kg × 10, paid 1.000.

## The receipt

| Step | Result |
|---|---|
| Avansi → `…-18388` → **RAČUN** | the Prodaja menu is highlighted; `Vrsta računa` = `Račun po avansu`, advance `…-18388 · Jelena Simić`; no NAZAD back to Avansi |
| the cart | `Sto 1 kom`, `Stolica 4 kom`, each tagged `iz avansa`, at the price stored on the advance |
| the box above | `Račun 1.000,00 · uplaćeno na avansu 700,00 · za doplatu 300,00`; `Ništa više ne čeka isporuku` |
| Brzi izbor, Traži | disabled: no article can be added |
| `2 × 1001` (Hleb beli, not on the advance) | refused: `Na računu po avansu su samo artikli iz avansa. Ostalo se prodaje posebnim računom.`; the cart does not change |
| tap `Stolica 4 kom` | dialog `Račun po avansu · stavka`: `Količina na računu` 4, `4 kom čeka u avansu`, `Najviše 4 kom`; price and discount shown, locked; **UKLONI STAVKU** |
| **−** twice, or type 2, **POTVRDI** | `Stolica 2 kom`; the totals follow; after the receipt the advance shows `Isporučeno: 2` and the other 2 still wait |
| **+** at 4, or type 5 | stops at 4: `Najviše 4 kom` |
| type 0 | `Količina mora biti veća od 0`; POTVRDI off |
| Sto deleted, tap `Stolica 4 kom` (the last line) | the same dialog, no **UKLONI STAVKU**: only the quantity goes down |
| the last line at 1 kom, tap it | `Poslednja stavka ne može da se ukloni` / `Račun po avansu mora da ima bar jednu stavku.`, `OK`; nothing changes |
| `…-20` | `Račun 2.000,00 · uplaćeno na avansu 1.000,00 · za doplatu 1.000,00` |

## Everything taken: pay the rest

| Step | Result |
|---|---|
| **Naplati** | Naplata, `Račun 1.000,00`; first row `Avans …-18388 700,00`, locked; `Preostalo 300,00` |
| the note | `Avans …-18388 se troši ceo (700,00) i zatvara se.` |
| Gotovina 500 | `Kusur 200,00` |
| **ŠTAMPAJ RAČUN** | `Račun izdat · avans …-18388 zatvoren · kusur 200,00 RSD`; Prodaja is an ordinary Račun again |

**What the ESIR core sends:**

- an АР for 700, referencing the last АП `…-18388` (Ђ 420 + Е 280, as the advance's available
  amounts);
- a ПП for Sto 600 Ђ + Stolica 400 Е, referencing the АР, with payment cash 300.

## Less than the advance: the question

| Step | Result |
|---|---|
| Stolica deleted (only Sto today) | `Račun 600,00 · uplaćeno na avansu 700,00 · na avansu ostaje 100,00`; `Čeka isporuku: Stolica 4 kom` |
| **Naplati** | dialog `Na avansu ostaje 100,00`, `Jelena Simić · Avans …-18388`; rows `Račun 600,00`, `Uplaćeno na avansu 700,00`, `Avans pokriva račun 600,00`, `Ostaje 100,00`; `Čeka isporuku: Stolica 4 kom` |
| the buttons | first and focused, green: `Ostavi 100,00 na avansu · avans ostaje otvoren`; then `Vrati 100,00 kupcu · avans se zatvara`; grey `Nazad na račun` |
| **Nazad na račun** | the dialog closes; still on the receipt |
| **Ostavi …** | Naplata with `Preostalo 0,00`, ready without another payment; `Na avansu …-18388 ostaje 100,00 i avans ostaje otvoren. Čeka isporuku: Stolica 4 kom.` |
| **ŠTAMPAJ RAČUN** | `Račun izdat · avans …-18388 ostaje otvoren, na avansu 100,00`. Later: Stolica 400, the advance covers 100, the buyer pays 300 |
| **Vrati …** instead | `Kupcu se vraća 100,00 (Gotovina, kako je uplaćeno) · ID kupca 20: 012345678 · za gotovinu КР sa potpisom kupca. Avans …-18388 se zatvara.`; then `Račun izdat · vraćeno kupcu 100,00, avans …-18388 zatvoren` |
| Stolica lowered to 1 (1 × 600 + 1 × 100 = 700) | no dialog: the receipt equals the money on the advance; `Avans …-18388 se troši ceo (700,00) i zatvara se. Ostatak (Stolica 3 kom) kasnije se prodaje običnim računom.` |

**What the ESIR core sends:**

- **Ostavi:** an АР for 600 and a ПП for Sto 600, payment 0. The advance keeps 100 and
  Stolica.
- **Vrati:** first an АР povraćaj for 100, cash, with the buyer ID and a КР (E-05). Then an АР
  for 600 and a ПП, payment 0. The advance is closed.

## Rules checked on every board

- The receipt can never become an advance: the sale screen has no Promet/Avans switch, so
  the advance's articles are never added to it twice.
- No button shows the codes АП, АР, ПП. Only the PFR number of the advance is shown, never a
  number of our own.
- The dialog opens only when the receipt is smaller than the money on the advance.
- The advance's own article list never changes. Only what waits for delivery goes down.
