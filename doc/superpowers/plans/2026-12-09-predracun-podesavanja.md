# Predračun screens and Podešavanja (Mali 1024×768) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Draw the predračun flow and the Podešavanja screen as interactive boards in the Mali canvas.

**Architecture:** Same pattern as today: components (`Main`, `PC-*`) hold the screens and switch states by props and
click state; thin `S9-*` wrappers render them at `size="sm"`, 1024×768. One new component, `PC-Podesavanja`.

**Tech Stack:** Design canvas `.dc.html` (x-dc markup, `DCLogic` class), `project/canvas.json`; published with the
artifacts tools (read_file → edit locally → publish_files patch / edit_version).

**Spec:** `doc/superpowers/specs/2026-12-09-predracun-podesavanja-design.md` (and ADR-0032 for the rules).

## Global Constraints

- Canvas slug `4555761e-02eb-4d0e-b043-858bb7683028`; never touch the old canvas `f2db5f66-…`.
- Work copy: `/private/tmp/claude-501/s/059482659485/scratchpad/mali-canvas/project/`; always read the live file
  before editing it (the user may edit by hand).
- Predračun colour Račun blue `#075985`; Avans stays green `#0F766E`; app green `#0F766E` for confirm buttons.
- Copy in Serbian Latin; printed lines in Cyrillic, as ADR-0032 writes them.
- Mock data: predračun `K1-20` (PFR `…-20`), Sto 1.000,00 Ђ, buyer `Gradnja Plus d.o.o.` PIB `108765434`, account
  `160-0000000012345-67`, poziv na broj `97 0001`, važi do `08.01.2027`.
- No new screen sizes; wrappers 1024×768 only.

## Review Focus

1. A `{{hole}}` with no key in `renderVals()` shows as text: every task runs the hole check below.
2. A new prop not passed through a wrapper (`kind="predracun"` as a bare string vs `{{ true }}` booleans): wrappers
   use `{{ true }}` for booleans and plain strings only for enum props.
3. The side menu differs between components after the edit: Task 5 greps every component for the two new items.
4. Existing boards break when Main gains props: defaults keep today's look (`kind ?? 'racun'`), checked by diffing
   the rendered branch for `S9-Prodaja` props (no new prop → no new branch).
5. Board frames overlapping on a page: Task 6 checks rectangles per page.

**Hole check** (run after each task, on each changed file):
`python3 scratchpad/check_dc.py project/<file>` — lists every `{{ name… }}` whose first segment is not a key in the
object returned by `renderVals()` and not an `<sc-for as=…>` name or `$index`; expected output `OK`.

---

### Task 1: Predračun mode in `Main`

**Files:** Modify `project/Main.dc.html`

**Interfaces:** Produces props `kind: 'racun'|'avans'|'predracun'` (default from state), `form: 'podaci'|'uplata'|null`,
`noAccount: boolean`, `fromProforma: boolean`, `warnEdit: boolean`.

- [ ] Read the live file; locate the Račun/Avans switch, the Avans card on Naplata and the Podaci avansa form.
- [ ] Switch gets a third part `Predračun` (blue when active); header shows `PREDRAČUN`.
- [ ] Naplata with `kind=predracun`: no payment column; cards PREDRAČUN (`VAŽI DO`, `KUPAC`, `NAPOMENA`, `IZMENI ▸`)
  and UPLATA (`TEKUĆI RAČUN`, `POZIV NA BROJ`); button `ŠTAMPAJ PREDRAČUN`; with `noAccount` the UPLATA card says
  `Unesite tekući račun` and the button is off with `Unesite tekući račun firme (Podešavanja → Firma ili ovde).`
- [ ] Form `Podaci predračuna` (copy of Podaci avansa): `Važi` [dana | do datuma] toggle, 30 / 08.01.2027, document,
  note; form `Podaci za uplatu`: account (check message `Tekući račun nije ispravan.`), poziv na broj, payment note.
- [ ] `fromProforma`: header `RAČUN · po predračunu 20`; `warnEdit` (and in Play, the first line change) shows the
  dialog `Izmena prekida vezu sa predračunom 20. Nastaviti?` [Odustani] [Nastavi bez veze].
- [ ] Side menu: Podešavanja `href="PC-Podesavanja.dc.html"`; item `Predračuni (2)` last, `href="PC-Racuni.dc.html"`.
- [ ] Hole check `OK`; publish.

### Task 2: Predračuni in `PC-Racuni`

**Files:** Modify `project/PC-Racuni.dc.html`

**Interfaces:** Produces props `filter: 'predracun'|null`, `open: 'predracun'|'predracun-vezan'|null`.

- [ ] Filter chip `Predračuni` with status chips Otvoreni / Istekli / U avansu / Realizovani / Otkazani; 5 mock rows,
  one per status.
- [ ] Detail: items, buyer, važi do, payment details, chain (РП → ПП or АП…), actions `→ Račun`
  (`href="S9-Predracun-PoPredracunu.dc.html"`), `→ Avans`, `Štampaj ponovo`, `Otkaži` (confirm dialog). Vezan:
  Otkaži off with `Predračun je vezan za АП …-34 i ne može da se otkaže.`
- [ ] Side menu same two items as Task 1. Hole check `OK`; publish.

### Task 3: Keep-or-cancel question in `PC-Avans`

**Files:** Modify `project/PC-Avans.dc.html`

- [ ] Prop `askProforma: boolean`: after Otkaži ceo avans, dialog `Predračun 20: otkazati ga ili ostaviti otvoren?`
  [Ostavi otvoren] [Otkaži predračun]; the chain header shows `po predračunu 20`.
- [ ] Side menu items. Hole check `OK`; publish.

### Task 4: New component `PC-Podesavanja`

**Files:** Create `project/PC-Podesavanja.dc.html` (1366×768, `size` prop like the other PC components)

**Interfaces:** Produces prop `tab: 'firma'|'licenca'|'pfr'|'uredjaji'|'azuriranja'|'o-programu'` (default `firma`).

- [ ] Same shell as `PC-Kasiri` (side menu, header); left list of the six submenus, the right pane per tab.
- [ ] Firma: from the PFR (read only) naziv, PIB, adresa, mesto; Plaćanje: tekući račun (checked), poziv na broj;
  Predračun: `Važi podrazumevano` 30 dana, `Tekst na dnu predračuna` (2 lines); Sačuvaj.
- [ ] Licenca, PFR veza, Uređaji, Ažuriranja, O programu: the fields ADR-0018, ADR-0011, ADR-0008/0020, ADR-0020 list.
- [ ] Hole check `OK`; publish.

### Task 5: Side menu in the other components

**Files:** Modify the remaining `project/PC-*.dc.html` (Artikal, Artikli, BrziIzbor, IzvArtikli, IzvFinansije,
Izvestaj, Kartica, Kasir, Kasiri, Klijenti, Povracaj, Zakljucak)

- [ ] Podešavanja link and `Predračuni (2)` item, same markup as Task 1 in each.
- [ ] `grep -c 'PC-Podesavanja.dc.html' project/*.dc.html` ≥1 in every component with a side menu; publish.

### Task 6: Wrappers and canvas index

**Files:** Create the 17 `project/S9-Predracun-*`, `S9-Racuni-Predracuni`, `S9-Avans-OtkaziPredracun`,
`S9-Podesavanja-*` wrappers; modify `project/canvas.json`

- [ ] Each wrapper = `S9-Naplata.dc.html` with its title and the props from the spec table.
- [ ] canvas.json: pages `predracun` "Predračun" and `podesavanja` "Podešavanja"; boards in rows (80 px gaps, 120
  between rows), title notes per row; `PC-Podesavanja` on `komponente`. Check: no two frames on one page intersect.
- [ ] Publish; list_files shows all new files.

### Task 7: Docs

- [ ] ADR-0032: a `Design:` line naming the boards; PLANNING 5 (Računi screen) note that Predračuni filter is drawn.
