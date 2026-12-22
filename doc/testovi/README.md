# Testovi: test scenarios

Scenarios written before the code. Each one says what the cashier does, which receipts the ESIR
core sends to the PFR (kind, reference, items, payments), what is printed, and the state and
reports afterwards. When the code exists, every scenario becomes an automated test that runs
against `suf-sim` and our L-PFR, then the sandbox (ADR-0011, ADR-0017).

Conventions:

- PFR numbers are shortened to their counter: `…-20` means `Y9ANWU3Y-Y9ANWU3Y-20`.
- `ref` is `referentDocumentNumber` (with `referentDocumentDT`, the PFR time of that receipt).
- Tax labels: Ђ 20%, Е 10%, Г 0% exempt, А not in VAT. VAT in a gross amount: Ђ = gross / 6,
  Е = gross / 11.
- **Every document a scenario issues is checked against the rules:** rules A plus the rules
  of its kind ([propisi.md](propisi.md) "Every document kind and its rules"), at the steps of
  [stampa.md](stampa.md). A test that issues a document without this check is not complete.
- **Provisional** marks a value that waits for the sandbox or a PURS question; the scenario
  then checks that the value comes from the single place in the core that decides it.

| File | Area | ADR |
|---|---|---|
| [avansi.md](avansi.md) | Advances: АП, АР, final ПП, partial delivery, refunds | ADR-0029 |
| [avansi/slucaj-1/](avansi/slucaj-1/README.md) | Advances, case 1: exact PFR requests and responses (АП 300, АР, ПП 1.000 pays 700) | ADR-0029 |
| [avansi/slucaj-2/](avansi/slucaj-2/README.md) | Advances, case 2: АП 300 + АП 400, one АР 700, ПП 1.000 pays 300 | ADR-0029 |
| [avansi/slucaj-3/](avansi/slucaj-3/README.md) | Advances, case 3: АП 700 for Sto (Ђ) + Stolice (Е); chairs first (АР1 + ПП1), table later (АР2 + ПП2) | ADR-0029 |
| [avansi/slucaj-4/](avansi/slucaj-4/README.md) | Advances, case 4: АП 700, the table never arrives, АР povraćaj 700 + КР | ADR-0029, ADR-0025 |
| [avansi/slucaj-5/](avansi/slucaj-5/README.md) | Advances, case 5: АП 1.000 for 100 kg, 80 kg delivered: АР povraćaj 200 + КР, АР zatvaranje 800, ПП 800 | ADR-0029, ADR-0025 |
| [avansi/slucaj-6/](avansi/slucaj-6/README.md) | Advances, case 6: АП card 500 + АП cash 500, 60 kg delivered, 400 back (cash or card), closing АР by what is left per type | ADR-0029, ADR-0025 |
| [avansi/slucaj-7/](avansi/slucaj-7/README.md) | Advances, case 7: АП card 500 + АП cash 500, 400 delivered, 600 back: one type in full and the rest of the other | ADR-0029, ADR-0025 |
| [avansi/slucaj-8/](avansi/slucaj-8/README.md) | Advances, case 8: wire on 31.12., АП on 04.01. with ЕСИР време 31.12., АР, ПП; SUF and till checks | ADR-0029 |
| [avansi/slucaj-9/](avansi/slucaj-9/README.md) | Advances, case 9: one more payment with an article added (АП2 split by the new list), АР, ПП; UI warning for a payment over what is left | ADR-0029 |
| [avansi/slucaj-10/](avansi/slucaj-10/README.md) | Advances, case 10: one payment back (trash) from a chain of three, first, middle or last; the refund references its АП, the tail stays; buyer document prefilled and required | ADR-0029 |
| [klijenti/](klijenti/README.md) | Clients (UI), one file per test: the Klijenti list and search, the form by document type, formats and duplicates, what a saved client can change, a client with receipts, accounts, corporate cards and Izmena kartice, Aktivan, deleting a client, Traži klijenta and Novi klijent in Naplata | ADR-0021, ADR-0025 |
| [predracun.md](predracun.md) | Proforma: issuing through Naplata, payment details, → Račun, → Avans, Otkaži, the count on the Predračuni tab | ADR-0032 |
| [prodaja/](prodaja/README.md) | Sale and payment screen (UI), one file per test: payments, cash and change, PLU and quantity, line edit, Promet / Avans | ADR-0012, ADR-0021, ADR-0026, ADR-0027 |
| [racuni/](racuni/README.md) | Dokumenti (UI): KOPIJA asks first, the КП under the rules | ADR-0033 |
| [refundacija/](refundacija/README.md) | Refundacija računa on Prodaja (UI): Nađi račun, lines and partial quantities, the payout, the buyer's document, several refunds of one receipt | ADR-0025, ADR-0030, ADR-0036 |
| [refundacija/slucaj-2/](refundacija/slucaj-2/README.md) | Refund case 2: a ПП after an advance refunded whole; the advance's part in any type; the chain untouched | ADR-0025, ADR-0029 |
| [refundacija/slucaj-3/](refundacija/slucaj-3/README.md) | Refund case 3: partial delivery of an advance; a chair back while the advance waits for the table, then the table back | ADR-0025, ADR-0029 |
| [refundacija/slucaj-1/](refundacija/slucaj-1/README.md) | Refund case 1: ПП (6 chairs, table, 2,5 m fabric) refunded three times: ПР1 2 chairs cash + КР, ПР2 1 chair + 1 m card, ПР3 the rest cash + card + КР | ADR-0025 |
| [slanje.md](slanje.md) | Sending any document to the PFR: the request row before sending, a lost response, checks by `RequestId`, crashes, never signed twice | ADR-0011 |
| [stampa.md](stampa.md) | How a receipt is tested without seeing the paper: request, PFR journal, print model, printer bytes, QR | ADR-0008, ADR-0011 |
| [propisi.md](propisi.md) | Whether each receipt is correct under the rules (ПР: rules F), with the receipts of every case | ADR-0029, ADR-0025 |
