# K-07 Bank accounts

A. Klijenti page · [all client tests](README.md)

Any number of accounts for every type: 3-13-2 digits with the mod-97 control, the bank from the first 3 digits and optional, one account never on two clients, an inactive one included ([README](README.md) "Every unique number: three duplicate checks"), always removable ([ADR-0021](../../adr/0021-payment-screen.md) "Klijenti", "A client is deleted only if it was added on this till and no receipt carries it" (a bank account can always be removed); [section](../../sekcije/klijenti.md) point 5); board `PC-Klijenti`. The accounts in the Naplata modal: K-11.

| Step | Result |
|---|---|
| open `Gradnja Plus d.o.o.` | `Računi (1)`: `205-0000000045678-18`, under it `NLB Komercijalna banka`, **OBRIŠI** |
| **+ DODAJ RAČUN** | dialog `Novi račun`: `Broj računa *` (placeholder `npr. 160-0000000123456-54`), `Banka` (placeholder `popunjava se po prve 3 cifre`), under them `Banka se popuni sama po prve 3 cifre računa (spisak banaka NBS). Banku upiši sam samo ako šifra nije na spisku; nije obavezna. Kratki oblik (160-123456-54) se sam dopuni nulama.`; **NAZAD**, **POTVRDI** off |
| type `170-55A5777-16` | the field shows `170-555777-16` (only digits and `-`); `Banka` `UniCredit Bank`, filled and read-only; **POTVRDI** on |
| **POTVRDI** | the dialog closes; row `170-0000000555777-16` / `UniCredit Bank`; `Računi (2)`; **SAČUVAJ** on |
| **+ DODAJ RAČUN**, `170-0000000555777-17` | `Neispravan broj računa: proveri cifre, poslednje dve su kontrolni broj.`; **POTVRDI** off |
| `170-0000000555777-16` | `Isti račun je upisan dva puta.`; off |
| `160-123456-54` | `Račun 160-0000000123456-54 već postoji kod klijenta Prevoz Jović d.o.o. Isti račun ne može da bude kod dva klijenta.`; off |
| `999-0000000012345-73` (bank code not in the list) | `Banka` empty and open, placeholder `nije obavezno`; **POTVRDI** on |
| **POTVRDI** with no bank | row `999-0000000012345-73`, no bank under it |
| **OBRIŠI** on `205-0000000045678-18` | `Obrisati račun?`, `205-0000000045678-18`, `NLB Komercijalna banka`, `Račun se uklanja sa klijenta Gradnja Plus d.o.o. kad pritisneš SAČUVAJ.`; **NAZAD**, **DA, OBRIŠI** |
| **NAZAD** | nothing removed |
| **OBRIŠI**, **DA, OBRIŠI** | the row is gone from the form; `Računi (2)` |
| **SAČUVAJ** | `Sačuvano: Gradnja Plus d.o.o. · 1 kartica`; row `2 računa` |
| open `Gradnja Plus d.o.o.`, add `155-0000000004242-88`, **NAZAD** (the page) | nothing saved: still `2 računa` |
| open `Hans Müller` (type 30) | `Računi (0)` and **+ DODAJ RAČUN**: accounts for every type |
| add `155-0000000004242-88`, **SAČUVAJ** | bank `Halkbank`; row `1 račun` |
| open `Prevoz Jović d.o.o.` (has receipts), **OBRIŠI** on `265-1040310000123-77`, **DA, OBRIŠI**, **SAČUVAJ** | removed: an account can always be removed, also from a client with receipts and one used before, since no receipt carries it; row `1 račun` |
| open `Agro Bačka d.o.o.` (inactive), add `160-0000000777777-80`, **SAČUVAJ** | saved; still greyed, `neaktivan`: accounts stay editable on an inactive client |
| open `Taksi Beograd d.o.o.`, **+ DODAJ RAČUN**, `160-0000000777777-80` | `Račun 160-0000000777777-80 već postoji kod klijenta Agro Bačka d.o.o. Isti račun ne može da bude kod dva klijenta.`; **POTVRDI** off: an inactive client keeps its accounts |
| `265-1040310000123-77` (removed from Prevoz Jović above) | no message; `Raiffeisen banka`; **POTVRDI** on: a removed account is free again |
