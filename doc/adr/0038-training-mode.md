# ADR-0038: Training mode (Obuka): the first days of a till, once per firm

- Status: Accepted 2026-12-17
- Date: 2026-12-17
- Builds on: ADR-0011 (L-PFR and V-PFR, first setup), ADR-0018 (licence, activation by PIB),
  ADR-0020 (receipt types), ADR-0031 (rule 17: violet only for Obuka), ADR-0033 (Računi, tab
  Obuka)
- Closes: audit G-04 (2026-12-10) and N-01 (2026-12-15)
- Sources: [training-obuka.md](../fiscalization-serbia/answers/training-obuka.md)

## Context

- **A training receipt is a fiscal document, signed by the PFR.** It is sent as `invoiceType`
  3, gets a PFR number, goes to PURS in the audit packages and is not turnover (Pravilnik
  31/21 čl. 2 st. 4, 6).
- **Only two kinds exist:** training sale (ОП) and training refund (ОР). There is no
  training advance, proforma or copy.
- **It is a mandatory function** of the ESIR classes Osnovni and Napredni (samples П7, П8,
  П14).
- **The rules say nothing** on how long training lasts, who turns it on, a mark on the
  screen, or a ban after the first real receipt. All of that below is our own design.
- **A real sale issued as training is turnover not recorded** (zakon čl. 15), so training
  must not stay within reach of a working shop.

## Decision

User's decisions, 2026-12-17.

### What training is

- **Training is a mode of the whole till, not a kind of receipt picked on Prodaja.** While
  it is on, every receipt is a training receipt; while it is off, none can be.
- **It goes through the PFR.** There is no local demo without a PFR: the PFR is set up first
  (ADR-0011, the first start), then training begins. The cashier practises the real flow:
  card, PIN, signing, printing.
- **It is for the first days of a firm only, once.**

### When it starts and ends

- **It starts by itself** when the first PFR is turned on at the first setup of a firm that
  has never left training.
- **It lasts 3 days** from that moment. The number is set on our server, not on the till.
- **It ends, for good, with whichever comes first:**
  1. the days run out;
  2. a manager ends it: `ZAVRŠI OBUKU`, with a confirmation dialog.
- **There is no way back,** not within the days left, not on a new device, not for a new
  employee later (that is not the till's concern).
- **At the end** the till says so once, in a dialog with `U REDU`: `Obuka je završena. Od
  sada kasa izdaje fiskalne račune.` If the days run out during a receipt, that receipt is
  finished as training first. Receipts on hold made in training are thrown away.

### Where the state is kept

- **On the till,** in `esir.db`: when training began, when it ended and how (days, manager).
- **On our server, per PIB:** the till sends both moments, and the first document that is
  not ОП or ОР.
- **A new or reinstalled till asks the server at activation** (ADR-0018). Training begins
  only if the server has, for that PIB, no ended training and no document other than ОП or
  ОР. Otherwise the till starts in normal work, with no word about training.

### What works in training

| On the till | In training |
|---|---|
| Račun | issued as ОП, with or without the buyer's ID |
| Povraćaj | issued as ОР, only for an ОП |
| Predračun | works as always: a real РП (it is not turnover, and says so itself) |
| Avans | off: `Nije dostupno u obuci.` An advance left open would stay in the real books |
| Kopija | off: `Nije dostupno u obuci.` |
| Articles, clients, cashiers, settings | work, and everything entered stays after training |
| Reports, stock, advances | training receipts are in none of them |

- Training receipts stay in Računi, tab Obuka. During training an ОП has `POVRAĆAJ`; after
  training it has no actions.
- **A refund in training is only an ОР for an ОП.** The rules have the training refund as
  its own kind (ОР, sample П8), and a refund must name the receipt it refunds, here a
  training receipt. After training no ОР can be issued, and a real refund (ПР) never names
  a training receipt: an ОП was no turnover, so there is nothing to give back.
- A predračun made in training stays a valid predračun afterwards.

### How the till shows it

- **Prodaja has a big violet chip in its header** (`#6D28D9`, ADR-0031 rule 17), between the
  title on the left and the two buttons on the right: `OBUKA`, and under it in small type
  `računi nisu fiskalni · još 2 dana` (`još danas` on the last day). It is a label, not a
  button. That is where receipts are issued, so it must be seen at a glance.
- **No band across the top** (user's decision, 2026-12-17; drawn for a few hours that day):
  it took 32 px from every screen.
- **The other screens have a small violet chip `OBUKA` above their title, on the left**
  (user's decision, 2026-12-17): only the word, in smaller type, taking no height of its own.
- **Podešavanja has a tab `Obuka` while training lasts:** when it began, until when, how
  many days are left, and `ZAVRŠI OBUKU` (only Menadžer).
  - The dialog: `Završiti obuku? Kasa će od sada izdavati fiskalne račune. Obuka ne može
    ponovo da se uključi.` `ODUSTANI` / `ZAVRŠI OBUKU`.
  - After training the tab is gone, and `O programu` keeps one line: `Obuka: 17.12.2026 –
    19.12.2026`.
- **The receipt** carries `ОБУКА` and `ОВО НИЈЕ ФИСКАЛНИ РАЧУН`, in type at least twice the
  size of the rest (Pravilnik čl. 2 st. 7–9).

## Open

- Whether training receipts add to the card limit, and whether a QR is printed on them:
  SANDBOX-TESTS S15.
- The samples П7, П8 and П14 for the approval come from a till still in training.

## Consequences

- Our server needs the training state per PIB and has to answer it at activation.
- After the first days nobody can practise on that firm's till.

## Alternatives considered

- **A local demo with no PFR:** rejected. The rules don't know it, and it would not be the
  real flow.
- **Training as a fourth choice next to Račun | Avans | Predračun:** rejected. A cashier could
  issue a real sale as training.
- **A switch a manager can turn on at any time** (audits G-04, N-01): rejected by the user,
  training is only for the first days.

## Amendment 2026-12-27: training starts after the licence

- On Prvi start, training starts right after the licence is activated, not when the first PFR
  is switched on (user, 2026-12-27; ADR-0039). Why: whether the firm already had its training
  is known only to our server, and the till asks it at activation.

