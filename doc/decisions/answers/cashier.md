# cashier: what is decided
Made: 2027-01-01 | Names searched: kasir, kasiri, prodavac, Menadžer, cashier, manager, users, user_id, role, permission, PIN, login, logged, prijava, odjava, nalog, first user, `cashier.*`, `users.*`, cashier_sessions, audit log, hash, name_key, ADR-0023
Files:
- doc/adr/0002-shared-rust-core.md, bacf1334
- doc/adr/0005-local-first-sqlite.md, 316f3653
- doc/adr/0006-sync-outbox-and-delta-pull.md, 28254173
- doc/adr/0007-online-only-features-via-api.md, 8be9384d
- doc/adr/0011-pfr-integration.md, 31431bba
- doc/adr/0014-monorepo-and-workflow.md, 0ae32980
- doc/adr/0015-esir-and-lpfr-as-separate-products.md, 9484c645
- doc/adr/0018-licenses-and-payments.md, edbbafba
- doc/adr/0020-five-parts.md, a8585d71
- doc/adr/0021-payment-screen.md, a97aacf6
- doc/adr/0023-cashier-pin-login.md, 678d9e55
- doc/adr/0024-sales-reports-and-day-closing.md, a50e55fe
- doc/adr/0025-refunds-returns-and-exchanges.md, 5dd4df46
- doc/adr/0026-guarded-input-and-plain-messages.md, d787023d
- doc/adr/0028-changing-the-card.md, a2d25654
- doc/adr/0030-money-goes-back-the-way-it-came.md, 42660226
- doc/adr/0033-racuni-finding-a-receipt.md, 4ba87e70
- doc/adr/0034-articles-screen.md, 9c5af59c
- doc/adr/0035-article-import-export.md, 588c5628
- doc/adr/0038-training-mode.md, 9a04c182
- doc/adr/0039-racun-settings-and-first-start.md, 294c14d5
- doc/adr/0040-libraries-and-tools.md, fdec968b
- doc/DATABASE.md, 000a5fab
- doc/PLANNING.md, 0df4339d
- doc/schema/catalog.sql, c5f7dda6
- doc/flows/foundation/database/log.md, 1bc2b84b
- doc/flows/README.md, 7cd5ce9c
- doc/sekcije/kasiri.md, 41832d14
- doc/adr/central-adr.md, 9eb8510f
- .claude/skills/ecrs-database/SKILL.md, 04fe70ed
- .claude/skills/ecrs-messages/SKILL.md, d3e1228a

## Decisions

"Amendment" = a dated amendment; the rest of ADR-0023 is the accepted body (2026-12-10 / 2026-12-12).

### Data and limits
1. Full name: one field, at most 36 characters. "A cashier's full name has at most 36 characters" — [ADR-0023, "the full name is at most 36 characters"](../../adr/0023-cashier-pin-login.md), amendment 2027-01-01
2. Name on the receipt: "required, at most 16 characters", printed as `Касир` — ADR-0023, "A Menadžer defines cashiers", 2026-12-12; kept by the amendment 2027-01-01. The PFR's field allows 50 ([ADR-0011](../../adr/0011-pfr-integration.md)).
3. PIN: "exactly 4 digits, unique in the shop" — ADR-0023, same section
4. The PIN is stored "as typed, not as a hash"; "The table itself refuses a taken PIN, with a unique constraint on the PIN" — ADR-0023, "the PIN is stored as it is", amendment 2027-01-01
5. "An inactive cashier's PIN stays taken" (so the unique rule covers inactive rows too) — ADR-0023, 2026-12-12
6. Active / inactive: "Cashiers are deactivated, never deleted, so their receipts and work log stay" — ADR-0023
7. Level: "Menadžer or Kasir"; "Two for now, more can be added later"; "Support is not a cashier level" — ADR-0023, "Cashier levels", 2026-12-10
8. "when the cashier was last changed (time only). There is no history of changes for now" — ADR-0023
9. "no cashier ID on the till": keyed internally, "no screen shows a number" — ADR-0023, 2026-12-12
10. The id: `id = origin × 2^32 + running number at that origin`, cashiers named; "never shown, never printed" — [ADR-0006, "ids are numbers"](../../adr/0006-sync-outbox-and-delta-pull.md), amendment 2026-12-29
11. The first cashier: "the name `Menadžer` (also on the receipt), the level Menadžer and the default PIN `1111`"; "The Menadžer can change the default name and PIN at any time" — ADR-0023, "One cashier always exists", 2026-12-10. "Starting rows are in a migration too (the cashier "Menadžer" of ADR-0023)" — `ecrs-database` skill, section 10 (a skill, not an ADR).
12. Types and table rules (times in Unix seconds, yes/no and choices as numbers with a named `CHECK`, no `DEFAULT`, `STRICT` as in catalog.sql) — `ecrs-database` skill, sections 4 and 5

### Who may do what
13. Menadžer "sees and changes all cashiers" and "can give the Menadžer level to another cashier" — ADR-0023, "Cashier levels"
14. "A Menadžer cannot change their own level or status" — ADR-0023
15. "Kasir sees only themselves … everything read only except their own PIN" — ADR-0023
16. Login on: "the last active Menadžer cannot be deactivated" — ADR-0023, "Cashier login is a shop setting"
17. Login off: "the till works as if cashiers did not exist"; "Whoever uses the till can open every screen"; Kasiri "opens the list straight away" — ADR-0023
18. "The ESIR core checks the role on every command" — [ADR-0020, "By role"](../../adr/0020-five-parts.md). `database` "knows no command and no user" — [ADR-0002](../../adr/0002-shared-rust-core.md), amendment 2027-01-01. So roles and the own-level rule belong in `core` (supposed).

### Behaviour
19. List: full name, name on the receipt, level, last login, status; "A cashier who never logged in shows `—`"; search; status filter "Svi, Aktivni, Neaktivni" — ADR-0023, "Kasiri page". Loaded whole ("cashiers, units"), `offset` 0 and `count` = `total` — `ecrs-messages` skill, section 1
20. PIN check: "on every save … checked against all other cashiers, and a taken PIN is refused (`Ovaj PIN je zauzet`, without saying whose it is)" — ADR-0023
21. The manager can "take a generated free one" (`Novi slobodan PIN`) — ADR-0023
22. While the PIN is still `1111`, "the Kasiri list shows a warning to change it" — ADR-0023
23. Login: "The PIN alone says who logs in"; "The fourth digit logs in"; wrong PIN: `Pogrešan PIN`; "an inactive cashier cannot log in"; "The ESIR core checks the PIN (`auth.login`) and keeps the session" — ADR-0023
24. Another PIN: "the current cashier is logged out and the new one logged in, in one step. The same PIN again just continues" — ADR-0023
25. Turning login on "needs at least one active cashier with level Menadžer"; off by default — ADR-0023
26. Deactivated while logged in: "No automatic logout"; works until logout or takeover; "After that their PIN no longer logs in" — ADR-0023, amendment 2027-01-01
27. Logout "is always allowed", also with an open receipt, which becomes a held receipt — ADR-0023, amendment 2027-01-01
28. Forgotten PIN: reset on the web and synced, or "another Menadžer can change it in Kasiri" — ADR-0023, 2026-12-10
29. The PIN "is in no answer and no event to the UI, and in no log" — ADR-0023, amendment 2027-01-01
30. Names on the wire: `cashier.*`; "`auth.login` stays" — ADR-0020, amendment 2027-01-01. Create and update answer with the whole saved object — `ecrs-messages`, section 1

### Storing, sync and deleting
31. Encrypted `esir.db`; only the core opens it — [ADR-0005](../../adr/0005-local-first-sqlite.md), ADR-0020
32. Shared, server-owned, changed on the till too, "synced both ways"; has `synced_at` — ADR-0023; ADR-0006, amendment 2026-12-04; [DATABASE.md, section 6](../../DATABASE.md) (kind "Server's", "to be confirmed one by one")
33. One transaction: the row, `synced_at = NULL`, the `outbox` row — ADR-0006; `ecrs-database`, section 8
34. Pull first, then push; "A row from the server always overwrites the till's row"; an unsent change is dropped; only `updated_at` and `synced_at` — ADR-0006, amendment 2026-12-30 (cashiers named)
35. A pulled row that breaks "every unique rule, every `CHECK` and every trigger" is "refused, not stored" and reported on the web; it "does not stop the rest of the pull" — ADR-0006, amendment 2026-12-30
36. Index on unsynced rows only for a table that "can hold more than 1000 rows"; a small one is read whole — ADR-0006, amendment 2026-12-30 (cashiers not named; small: supposed)
37. Code: `crates/esir/src/database/cashiers/` with `cashiers.rs`, `cashiers_row.rs`, `cashiers_queries.rs`; function in `core/cashier/`; no `mod.rs` — ADR-0002, amendments 2026-12-31 and 2027-01-01
38. Migrations as an `.up.sql` and `.down.sql` pair — `ecrs-database`, section 10; the down file never runs on a till — [foundation log L3](../../flows/foundation/database/log.md), 2027-01-01, not in an ADR yet
39. Also accepted for `foundation`, not in an ADR yet: one table gives the next id (L12); a confirmed `outbox` row is deleted (L9); `outbox` columns (L10); a refused write goes to the log "never the row's content" (L14)
40. Every login and logout stored "with the time, the till and how it ended", only while login is on; `cashier_sessions`, till's own, pushed — ADR-0023, "What is stored"; ADR-0006; DATABASE.md, section 6. Another table than `cashiers`.

### Reports and printing
41. Every receipt stores "the internal key, and the name printed as `Касир`" — ADR-0023. A later rename doesn't change old receipts (supposed).
42. "The till has no reports by cashier"; `Rad kasira` is only on the web — ADR-0023, [ADR-0024](../../adr/0024-sales-reports-and-day-closing.md)

## What others need of it
- Receipts: the cashier's id and name on the receipt; empty when login is off | ADR-0023
- Dokumenti: the cashier on a row's second line | ADR-0033
- `cashier_sessions`: points to the cashier; gives "last login" | ADR-0023, ADR-0006
- `pfr_events`: "the logged-in cashier if any" | ADR-0011, amendment 2026-12-17
- Login setting: every change "with the time and the user who made it" | ADR-0023
- Refund exception: a separate 6-digit PIN "of each manager", "never the 4-digit login PIN"; the audit log keeps the cashier and the manager | ADR-0030
- Refunds and price change: every cashier, no permission; no per-cashier permission column | ADR-0020, ADR-0025, ADR-0012
- Replacement till: cashiers are in the first full pull, and the server sends the last id at this origin | ADR-0006, amendment 2026-12-29
- No licence: "cashiers and PINs" can still be set up | ADR-0018
- Training: cashiers "work, and everything entered stays after training" | ADR-0038
- First start: "No step for a PIN" | ADR-0039
- General data access: cashier is a writable entity (`data.upsert`) | ADR-0020

## Replaced
- PIN hashed → stored as typed | ADR-0023, amendment 2027-01-01
- `users.*` → `cashier.*` | ADR-0020, amendment 2027-01-01
- UUIDv7 ids → numbers | ADR-0006, amendment 2026-12-29
- Shared rows by the later `updated_at` → pull first, the server's row wins | ADR-0006, amendment 2026-12-30
- Cashier ID on the till; the Kasir page's last 10 logins; the toggle in Podešavanja → dropped | ADR-0023, 2026-12-12
- Price change and refunds as per-cashier permissions → every cashier | ADR-0020, 2026-12-14 and 2026-12-22
- `row.rs` / `queries.rs`, `pos-store` → `cashiers_row.rs` / `cashiers_queries.rs`, crate `esir` | ADR-0002

## Contradictions
1. **PIN clash between tills.** ADR-0023 (2026-12-12): "the change that reaches the backend first wins. The other cashier keeps their old PIN, and their till shows a warning to choose a new one." ADR-0006 (2026-12-30, newer): the till refuses the colliding pulled row, its own "stays as it is", and the refusal is reported "on the web". ADR-0006 leaves open "what the server does with the till's own colliding article when it is pushed". A new cashier has no old PIN to keep.
2. **Showing the PIN.** ADR-0023 body: the form has "PIN (Prikaži/Sakrij, Novi slobodan PIN)". Amendment 2027-01-01 (newer): the PIN "is in no answer and no event to the UI". So an existing PIN can't be shown, and a free PIN generated by the core couldn't be returned. The 1111 warning needs a flag instead of the PIN (supposed).
3. **When the first Menadžer is made.** ADR-0020: "created on First start right after activation". ADR-0023: "created with the shop". `ecrs-database`, section 10: a starting row in a migration, which runs before activation. ADR-0023 is the newer ADR text (2026-12-10).
4. **History of changes.** ADR-0023: "There is no history of changes for now". ADR-0020, `data.upsert`: every write goes with "the audit log (who, when, from what to what)", and cashier is writable there. For a PIN, "from what to what" would also break "in no log". ADR-0023 is newer and specific.
5. **Secrets in general data access.** ADR-0020: every entity "with all its fields"; "Never returned" lists the certificate, PAC, keys, license data and tokens, not the cashier's PIN. ADR-0023 (2027-01-01, newer): in no answer.
6. **Never without a manager.** ADR-0020: "There is never an ESIR without a manager". ADR-0023 protects the last active Menadžer only "while it is on", and describes the toggle being refused when there is none, so with login off it can happen.
7. **What a Kasir may open.** ADR-0020's table: products, PFR, devices, updates only for a manager. ADR-0023: "A Kasir can open every other screen". Later ADRs (0011, 0038, 0039) make single things manager-only. Doesn't touch the table.
8. **Row version.** ADR-0020: `version`, `VERSION_CONFLICT`, records with a UUID. ADR-0006 (2026-12-29 and 2026-12-30, newer): number ids, "no version kept on the row".
9. **`deleted_at`.** ADR-0023: "deactivated, never deleted". `ecrs-database`, section 5: "Master data is never physically deleted: `deleted_at`"; ADR-0020 has `data.delete`. ADR-0023 decides for cashiers, so no delete.
10. **Helpers behind the ADRs.** `doc/sekcije/kasiri.md` (2026-12-12) still says `users.*` and has no 36-character limit. ADR-0020's screen table still says `users.*` (corrected by its amendment).

## Open
- Id of the built-in Menadžer, and how the same row on the till and the server stays one (units use fixed ids 1–4; nothing says so for cashiers) | nowhere
- Its `synced_at` at the start: sent, or known to the server | nowhere
- Is the full name required, and may two cashiers have the same full name or receipt name? Uniqueness is decided only for the PIN | nowhere (kasiri.md calls the full name "required"; the ADR only gives the limit)
- Spaces at the ends and invisible characters: the rule holds for "an article, a category and a unit", not for cashiers | ADR-0034, amendment 2026-12-30
- Order of the list, and a `name_key`: `ecrs-database`, section 5, orders names by it and asks for a decision per table | nowhere for cashiers
- How search matches (Č = C, any part of the name): decided for products only | ADR-0026, rule 6
- PIN as text or a number (a leading zero, `0000` allowed or not), and which PINs "Novi slobodan PIN" may give | nowhere
- Login off: who counts as "own" for "can't change their own level or status", and whether the last active Menadžer may be deactivated or made Kasir | ADR-0023 only for login on
- A pulled row that deactivates the last active Menadžer while login is on | nowhere
- "Last login": from `cashier_sessions` (not designed; the flow lists only `cashiers` for this part) or a column; whether a login in this part writes a session | nowhere; `doc/flows/README.md`
- Where the login on/off setting and its history are stored | ADR-0023 says stored, no table
- How long `cashier_sessions` stay on the till | nowhere
- What the cashier is told when an unsent change was dropped by the pull | ADR-0006, amendment 2026-12-30, "Not decided here"
- How a refused pulled row is remembered and asked for again | ADR-0006, "Still to settle"
- Where the manager's 6-digit exception PIN is stored, and whether hashed | ADR-0030 doesn't say
- Lockout after wrong PINs; automatic logout; shifts and cash-up; who may continue a held receipt (proposal: any cashier) | ADR-0023, Consequences and amendment 2027-01-01
- Other Menadžer-only functions; history of changes to cashiers | ADR-0023, Consequences, "Open, later"
- `outbox`, ids and connection come from `foundation`, paused; its answers aren't in ADRs yet | foundation log, L20

## Looked at, gives nothing
- ADR-0037: the card's PIN, not the cashier's
- ADR-0015: the L-PFR card's PIN and the manager's acceptance; only "migrations only add fields" holds here
- ADR-0021, 0029, 0032, 0036: the cashier only as the person at the till
- ADR-0028: cashier sessions aren't tied to the card; nothing changes
- ADR-0040: no library for hashing, and none needed since the amendment of 2027-01-01
- PLANNING.md: no open item about cashiers of its own; item 9 (the 31-table schema) is a proposal
- doc/issues: no issue for cashiers
