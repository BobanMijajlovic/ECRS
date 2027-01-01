# Issues

Issue texts approved by the user in chat (issue-first workflow), kept here until the project has a
GitHub repository; then each file becomes one issue (`gh issue create --title … --body-file …`)
and its status line gets the issue number.

## Artikli (approved 2026-12-12)

Core first, then the till screens (Tauri + React). Android comes later, in its own issues.
What the section contains, point by point: [sekcije/artikli.md](../sekcije/artikli.md).

| # | Issue | Depends on |
|---|---|---|
| 1 | [feat(items): article model and rules in the core](artikli/01-core-article-model.md) | — |
| 2 | [feat(scales): scale labels and weighed articles in the core](artikli/02-core-scales.md) | 1 |
| 3 | [feat(items): CSV import and export of the article list](artikli/03-core-import-export.md) | 1 |
| 4 | [feat(ui-artikli): article list](artikli/04-ui-article-list.md) | 1 |
| 5 | [feat(ui-artikli): article form (Novi artikal, Izmena artikla)](artikli/05-ui-article-form.md) | 1 |
| 6 | [feat(ui-artikli): Podešavanja artikala](artikli/06-ui-article-settings.md) | 1, 2, 3 |
| 7 | [feat(ui-artikli): import and export screens](artikli/07-ui-import-export.md) | 3, 6 |

## Klijenti (approved 2026-12-12)

Core first, then the till screens (Tauri + React). Android, the web and the import of clients come later.
What the section contains, point by point: [sekcije/klijenti.md](../sekcije/klijenti.md).

| # | Issue | Depends on |
|---|---|---|
| 1 | [feat(customers): client model and rules in the core](klijenti/01-core-client-model.md) | — |
| 2 | [feat(sync): client list sync, last write wins](klijenti/02-sync-clients.md) | 1 |
| 3 | [feat(receipts): buyer and corporate card on the receipt](klijenti/03-core-buyer-on-receipt.md) | 1 |
| 4 | [feat(ui-klijenti): client list](klijenti/04-ui-client-list.md) | 1 |
| 5 | [feat(ui-klijenti): client form (Novi klijent, Izmena klijenta)](klijenti/05-ui-client-form.md) | 1 |
| 6 | [feat(ui-naplata): Traži klijenta, Novi klijent and Vrsta dokumenta modals](klijenti/06-ui-client-modals.md) | 1 |

## Predračun (approved 2026-12-15)

Core first, then the till screens (Tauri + React). Rules: [ADR-0032](../adr/0032-proforma.md); scenarios:
[testovi/predracun.md](../testovi/predracun.md). Still without an issue, needed first: the PFR core (ADR-0011),
the advance chain core (ADR-0029, for issue 3) and the Računi screen (for issue 7).

| # | Issue | Depends on |
|---|---|---|
| 1 | [feat(settings): Podešavanja → Firma](predracun/01-settings-firma.md) | — |
| 2 | [feat(proforma): predračun record and rules in the core](predracun/02-core-proforma.md) | 1, PFR core, artikli 1, klijenti 3 |
| 3 | [feat(proforma): advance from a predračun](predracun/03-core-proforma-advance.md) | 2, advance chain core |
| 4 | [feat(proforma): printing the predračun and the РР](predracun/04-core-proforma-print.md) | 2 |
| 5 | [feat(ui-prodaja): Vrsta računa list with the predračun entries](predracun/05-ui-vrsta-racuna.md) | 2 (Avans entries: 3) |
| 6 | [feat(ui-naplata): Naplata of a predračun](predracun/06-ui-naplata-predracun.md) | 1, 2, 5, klijenti 6 |
| 7 | [feat(ui-racuni): Predračuni tab](predracun/07-ui-racuni-predracuni.md) | 2, 4, Računi screen |

## Temelj (approved 2026-12-29)

The first build: Android only, on the emulator, with a fake PFR; no printing and no external
devices. How it is tested: [ADR-0041](../adr/0041-testing-the-android-app.md). The Artikli, Klijenti
and Predračun issues above say "Tauri + React" for the screens; their Android screens come first.

| # | Issue | Depends on |
|---|---|---|
| 1 | [chore(workspace): Rust workspace and the Android shell](temelj/01-workspace-skeleton.md) | — |
| 2 | [feat(pfr-sim): a fake PFR for ESIR development](temelj/02-pfr-sim.md) | 1 |
| 3 | [feat(esir-api): the local channel and `session.snapshot` on Android](temelj/03-local-channel-snapshot.md) | 1, 2 |
| 4 | [feat(prodaja): the first slice, a cash sale from the screen to the stored receipt](temelj/04-first-cash-sale.md) | 3 |
