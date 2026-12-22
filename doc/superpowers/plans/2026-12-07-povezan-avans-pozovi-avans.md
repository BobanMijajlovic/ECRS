# Povezan avans hides Pozovi avans: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Pozovi avans exists only while no advance is linked; the rule is written in ADR-0029, drawn on the canvas, and pinned by UI test P-25.

**Architecture:** The canvas components `Main` (16″, 11″, 9″) and `M-Prodaja` (phone) already compute `advHead.on` (an advance is linked, on Račun or on Avans) and `callAdv` (Pozovi avans shown). The change makes `callAdv` depend on `advHead.on` and makes the post-issue reset clear the link. The rule and its test scenarios live in Markdown next to the existing ones.

**Tech Stack:** Design canvas `.dc.html` files (artifact `f2db5f66-37f6-4ae2-b265-800f4777de49`, edited with `read_file` / `edit_version`); Markdown in `doc/`.

**Spec:** `doc/superpowers/specs/2026-12-07-povezan-avans-pozovi-avans-design.md` and
`doc/superpowers/specs/2026-12-07-reset-posle-izdavanja-design.md` (Tasks 5–6)

**Done on the canvas before this plan ran (2026-12-07):** Task 2 steps 1 and 3; the header
badge `AVANS · …` and `Nazad u Avanse` removed from `Main` and `M-Prodaja` (Rule 2).

## Global Constraints

- Pozovi avans shown ⇔ no linked advance **and** not Naplata.
- A linked advance hides it in both modes, Račun and Avans; switching modes keeps the link.
- It comes back only after **Ukloni sa računa** in the `Povezan avans` dialog, or after any receipt is issued ("po izvršenju bilo kog računa sve se resetuje i nema vezanog avansa", user, 2026-12-07).
- ✕ and **Vrati se na račun** in the dialog change nothing.
- UI strings exactly as on screen: `Pozovi avans`, `Povezan avans`, `Ukloni sa računa`, `Vrati se na račun`, `Otvori avans K1-15`, `Račun`, `Avans`.
- After any issued receipt (ŠTAMPAJ RAČUN or ŠTAMPAJ AVANS): items cleared, linked advance unlinked, switch on **Račun**; payments, buyer (KUPAC) and note cleared too. A failed issue clears nothing.
- The header holds only the title, the mode switch and actions; it never repeats state the content shows. Rule for every screen; existing non-Prodaja screens follow it when next changed.
- No git: the folder is not a repository; there are no commit steps.

## Review Focus

1. **Issue while linked, on a board whose wrapper passes `link`/`isporuka` as a prop** (e.g. `S11-Avans-Dodaj`): after ŠTAMPAJ the reset must set `link: ''` and `dlv: ''`, not `undefined`, or the prop links the advance again and the button stays hidden. Pinned in Task 2, step 3 and P-25 row "after ŠTAMPAJ".
2. **Unlink while on Avans** (link to an old advance): the button must come back exactly as after an unlink on Račun. Pinned in P-25.
3. **Naplata with no link:** the button stays hidden (Naplata rule), and coming back to Prodaja shows it again. Pinned in P-25.
4. **Phone:** the button sits in the strip under the header; with it hidden the strip must not leave an empty spacer. Pinned in Task 2, step 2 and P-25 "Rules checked on every board".
5. **Dialog dismissed** (✕, Vrati se na račun): the link stays; the button stays hidden. Pinned in P-25.

---

### Task 1: The rule in ADR-0029

**Files:**
- Modify: `doc/adr/0029-advances.md`, section `### Finding a chain (Pozovi avans)` (starts near line 303)

- [ ] **Step 1: Add a bullet at the top of the section**

Text (English, as the ADR):
`- **Pozovi avans only links** (user's decision, 2026-12-07). It is shown on Prodaja while no advance is linked, in both modes, Račun and Avans; never in Naplata. Once an advance is linked it shows as the "Povezan avans" row at the top of Stavke računa and the button is gone; switching Račun / Avans keeps the link. A tap on the row opens a dialog with the advance's details, **Otvori avans**, and **Ukloni sa računa**, which drops the link and brings the button back. Issuing any receipt resets the screen: the next receipt starts with no linked advance.`

- [ ] **Step 2: Check**

Run: `grep -n "Pozovi avans only links" doc/adr/0029-advances.md`
Expected: one line.

### Task 2: The canvas

**Files:**
- Modify (artifact): `project/Main.dc.html`, `project/M-Prodaja.dc.html`

**Interfaces:**
- Consumes: `advHead.on` from `advHeadVals(...)` (already in both files).
- Produces: `callAdv: boolean` = `!isPay && !advHead.on`.

- [x] **Step 1: `callAdv` in `renderVals()` of both files**

Replace `callAdv: !isPay && !dv.on` with a value computed from the same condition as `advHead.on` (`!isPay && !dv.on && !lk.on`), since `advHead` is built in the same object literal.

- [ ] **Step 2: Phone strip**

In `M-Prodaja`, the `<span style="flex-grow: 1"></span>` spacer and the `Pozovi avans` link are both under `callAdv`; confirm both hide together (no change expected).

- [x] **Step 3: Reset after issue**

In the post-issue reset (the `setState` that starts `mode: 'sale', cart: {}, …`) change `link: undefined` to `link: ''` and keep `dlv: ''`, in both files, and add `advInfo: false`.

- [ ] **Step 4: Check**

Run on the downloaded copies: `grep -c "callAdv: !isPay && !dv.on && !lk.on" Main.dc.html M-Prodaja.dc.html` → `1` each; `grep -c "link: undefined" …` → `0` each.

### Task 3: UI test P-25

**Files:**
- Create: `doc/testovi/prodaja/p-25-povezan-avans.md`
- Modify: `doc/testovi/prodaja/README.md` (index row under C, and "The canvas mock checks …" line)

- [ ] **Step 1: Write P-25** in the P-24 style (title, `C. Receipt kind · [all sale tests](README.md)`, a short intro, Design line, tables of Step | Result). Design: `S11-Prodaja-Avans` (Račun, K1-15), `S11-Avans-Dodaj` (Avans, K1-12), `Main`, `M-Avans-Isporuka`, `M-Avans-Dodaj`. Rows, each with the exact screen text:

| Step | Result |
|---|---|
| Prodaja, nothing linked | `Pozovi avans` in the header; no `Povezan avans` row |
| Račun, K1-15 linked | first row of Stavke računa `Povezan avans` · `Avans K1-15 · Jelena Simić` · `700,00`; no `Pozovi avans` |
| switch to `Avans` | the row stays; dialog info `Dodavanje na avans K1-15`; no `Pozovi avans` |
| switch back to `Račun` | the row stays; dialog info `Avans ide na ovaj račun`; no `Pozovi avans` |
| tap the row | dialog `Avans K1-15`, `Jelena Simić`; rows `Uplaćeno na avansu 700,00`, …; buttons `Otvori avans K1-15`, `Vrati se na račun`, `Ukloni sa računa` |
| ✕ / `Vrati se na račun` | dialog closes; the row stays; no `Pozovi avans` |
| `Otvori avans K1-15` | Avansi with K1-15 selected (`S11-Avans-Otvoren-K1-15`) |
| `Ukloni sa računa` | the row is gone; the articles stay; `Pozovi avans` is back |
| Avans, K1-12 linked → `Ukloni sa računa` | the same: the row is gone, `Pozovi avans` is back |
| **Naplati** with nothing linked | Naplata: no `Pozovi avans`; back to Prodaja: shown again |
| **Naplati** while linked | the row is shown and cannot be tapped; no `Pozovi avans` |
| after **ŠTAMPAJ RAČUN** / **ŠTAMPAJ AVANS** while linked | the screen is a new sale: no row, `Pozovi avans` shown |

Plus "Rules checked on every board": the button and the row are never both visible; phone strip has no empty gap when the button is hidden. "Not drawn": linking itself (Pozovi avans → pick → back) is two boards; the mock starts already linked.

- [ ] **Step 2: Index** — add `|  | [P-25](p-25-povezan-avans.md) | Povezan avans: Pozovi avans only while nothing is linked; Ukloni sa računa brings it back |` after P-24, and add P-25 to "The canvas mock checks …".

### Task 4: Bring P-20, P-22, P-24 in line with the screen

**Files:**
- Modify: `doc/testovi/prodaja/p-20-promet-avans.md`, `p-22-artikli-na-postojeci-avans.md`, `p-24-isporuka-robe.md`, `README.md` (P-22, P-24 descriptions)

Change only rows that describe UI that no longer exists; keep the fiscal parts ("What the ESIR core sends").

- [ ] **Step 1: P-20** — the sale screen now has the `Račun | Avans` switch in the header (locked in Naplata); replace the "no `Promet | Avans` switch" rule and the `Pozovi avans` visibility rule with a link to P-25.
- [ ] **Step 2: P-22** — no `Veži za` chips, no `Iznos avansa`, no chain list under the header, no ✕ on old articles on the sale screen: the old advance is linked with **Pozovi avans** and shown as the `Povezan avans` row; the payment is the cart total; removing an old article happens in Avansi (P-23). Drop the over-payment and `Unesi iznos uplate.` rows from this file and mark "amount different from the cart total: open question" (user not yet decided, see below).
- [ ] **Step 3: P-24 (and P-22 header rows)** — title stays `Prodaja` / `Naplata` (no `Isporuka robe`); no `ISPORUKA` / `AVANS · …` badge and no `Nazad u Avanse` in any mode; no box above the cart; the advance is the `Povezan avans` row; done message `Račun izdat · …`; replace "the sale screen has no Promet/Avans switch" with: the switch is shown and keeps the link (P-25).
- [ ] **Step 4: Check** — `grep -n "Veži za\|ISPORUKA\|Isporuka izdata\|no \`Promet" doc/testovi/prodaja/p-2*.md` → only lines that describe the Avansi menu remain.

### Task 5: Rules 1 and 2 in the ADRs

**Files:**
- Modify: `doc/adr/0026-guarded-input-and-plain-messages.md` (section `## Decision`, new numbered points after the last one; `## Consequences` one line each)
- Modify: `doc/adr/0029-advances.md` (the Pozovi avans bullet from Task 1)

- [ ] **Step 1: ADR-0026, point "Every issued receipt starts a new one"** (user's rule, 2026-12-07): after ŠTAMPAJ RAČUN or ŠTAMPAJ AVANS the sale screen is new: items cleared, a linked advance unlinked, the switch on **Račun** (also right after an advance), payments, buyer (KUPAC) and note cleared. A failed issue clears nothing; the cashier retries the same receipt (ADR-0011).
- [ ] **Step 2: ADR-0026, point "The header shows no state"** (user's rule, 2026-12-07): the header holds the title, the mode switch and actions only; state the content shows is never repeated there. Anything linked to the receipt is one row in the content; a tap opens a dialog with its details and actions (open, remove, back, ✕); the button that links it exists only while nothing is linked. Every screen from now on; other screens follow it when next changed.
- [ ] **Step 3: ADR-0029** — end the Task 1 bullet with `After an advance is issued the switch is back on Račun (ADR-0026).`
- [ ] **Step 4: Check** — `grep -n "Every issued receipt starts a new one\|The header shows no state" doc/adr/0026-guarded-input-and-plain-messages.md` → two lines; `grep -n "back on Račun (ADR-0026)" doc/adr/0029-advances.md` → one line.

### Task 6: UI test P-26 and the canvas check

**Files:**
- Create: `doc/testovi/prodaja/p-26-reset-posle-izdavanja.md`
- Modify: `doc/testovi/prodaja/README.md` (row after P-25; "The canvas mock checks …")
- Check (artifact): `project/Main.dc.html`, `project/M-Prodaja.dc.html`

- [ ] **Step 1: Canvas check** — in both files the post-issue `setState` contains `cart: {}`, `payments: []`, `buyer: ''`, `kind: 'promet'`, `note: ''`, `link: ''`, `dlv: ''`, `advInfo: false`. Fix only what is missing.
- [ ] **Step 2: Write P-26** in the P-24 style. Design: `Main`, `S11-Prodaja-Avans`, `S11-Avans-Prodaja`, `S11-Avans-Dodaj`, phone `M-Prodaja`. Rows:

| Step | Result |
|---|---|
| Račun, 3 articles, KUPAC `10: 123456789`, Gotovina → **ŠTAMPAJ RAČUN** | `Račun izdat`; Prodaja; Stavke empty; switch on `Račun`; no buyer; `Pozovi avans` shown |
| Račun, K1-15 linked (`Povezan avans` row), pay the rest → **ŠTAMPAJ RAČUN** | `Račun izdat · …`; Stavke empty; no `Povezan avans` row; switch `Račun`; `Pozovi avans` shown |
| `Avans`, new advance, articles, Gotovina → **ŠTAMPAJ AVANS** | `Avans izdat · …`; Stavke empty; switch back on `Račun`; title `Prodaja` |
| `Avans`, K1-12 linked, Gotovina → **ŠTAMPAJ AVANS** | `Avans izdat · uplata na K1-12`; Stavke empty; no row; switch `Račun`; `Pozovi avans` shown |
| `Avans` with a note (`Napomena na avansu`) → issued | the next receipt has no note |
| the next receipt, `1001` | one line `Hleb beli 500 g`; nothing from the previous receipt |

Plus "Not drawn": a failed issue (PFR error) — the mock has no failure on the sale screen; the rule (nothing cleared, retry) is ADR-0026 / ADR-0011 and is tested with `suf-sim` when the code exists.
- [ ] **Step 3: Index** — `|  | [P-26](p-26-reset-posle-izdavanja.md) | Every issued receipt resets the screen: empty, no linked advance, switch on Račun |`.

## Open question (not in this plan)

- An advance amount smaller than the cart total (a deposit): proposed to enter it in Naplata on the keypad; the user has not decided. P-22 marks it open.
