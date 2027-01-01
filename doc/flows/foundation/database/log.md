# foundation: log

## L1, 2027-01-01, before the plan: an older program meets a newer database
Suggested: After a till goes back a version (ADR-0015), the older program meets a newer
           database, and `rusqlite_migration` refuses it (`DatabaseTooFarAhead`). Open it only
           when the newer version marked the database as readable by the older one. (main agent)
Decided:   answered with L2, 2027-01-01
Reason:    not given
Result:    replaced by L2

## L2, 2027-01-01, plan, round 1: how an older program knows it may open a newer database
Suggested: Answers L1. Migration 0001 makes a one-row table with the oldest schema version that
           may still work on this file (`readable_from`); every migration sets it. A program that
           meets a newer `user_version` opens the file, runs no migration and changes no version
           when its own version is at least `readable_from`; otherwise it refuses with its own
           error. Why: ADR-0020 says both "a part refuses to start on a database newer than it
           knows" and "a previous version after a rollback can still read the database". (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L3, 2027-01-01, plan, round 1: what the rollback files are for
Suggested: The `.down.sql` files run in development and tests only, never on a till. A till goes
           back by installing the previous program, which opens the newer database as it is (L2).
           Why: a down file drops what was written since the update. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L4, 2027-01-01, plan, round 1: SQLCipher needs a crypto library, ADR-0040 forbids OpenSSL
Suggested: `bundled-sqlcipher-vendored-openssl`: OpenSSL's crypto part is compiled into our
           program; TLS stays on `rustls`. Why: `build.rs` of `libsqlite3-sys` 0.37 links
           OpenSSL's `crypto` on Windows, Linux and Android; only Apple has its own. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L5, 2027-01-01, plan, round 1: the key of the database
Suggested: `foundation` receives the key as an argument: 32 random bytes, given to SQLCipher as a
           raw key. Making it and keeping it in the OS key store is a later part, with its library
           (none is in ADR-0040). Tests use a fixed known key, always encrypted. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L6, 2027-01-01, plan, round 1: the database is missing, damaged or the key is wrong
Suggested: Creating and opening are two functions. Opening never creates a file, never deletes or
           repairs one; it returns an error that tells missing from unreadable. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L7, 2027-01-01, plan, round 1: the copy before a migration
Suggested: One encrypted copy beside `esir.db`, made only when a migration is due; replaced by the
           next one and deleted at the first start 7 days after it was made. Never put back
           automatically. Not enough space: migrate without it and write that to the log.
           (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L8, 2027-01-01, plan, round 1: the full check after a migration, and the 5-minute limit
Suggested: Keep both checks inside the migration, before the commit, as `ecrs-database` section 9
           asks. The 5 minutes of ADR-0015 don't count while the program reports that it is
           preparing the database. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L9, 2027-01-01, plan, round 1: when a confirmed outbox row goes
Suggested: Delete it in the transaction that sets `synced_at`, so `outbox` holds only what is not
           sent, and `acked_at` is not needed. Changes ADR-0006, `doc/DATABASE.md` section 4 and
           `ecrs-database` section 8. Measured on a scratch database (unencrypted): a row with a
           1500-character message takes 2053 bytes, its index 15. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L10, 2027-01-01, plan, round 1: the columns of `outbox`
Suggested: `id` (running, never given twice: `AUTOINCREMENT`), `entity` (a number, 1 to 255),
           `record_id`, `payload` (the message as JSON, not empty, no upper limit), `created_at`.
           Without the `id` UUID and the `op` of the 2026-12-04 schema. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L11, 2027-01-01, plan, round 1: a message written by one version and sent by the next
Suggested: `sync-protocol` only grows, the rule `esir-api` has; no version column. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L12, 2027-01-01, plan, round 1: who gives the next id
Suggested: A table in `foundation` with the last id given, one row per table that has ids, and one
           function that gives the next. Activation sets its start values. Why: the largest id in
           a table is not enough after the yearly cleanup or on a replacement till. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L13, 2027-01-01, plan, round 1: the change log and the audit log
Suggested: Neither in `foundation`. The change log comes with ESIR Plus, its only reader; the
           audit log is its own part, before the first part that must write to it. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L14, 2027-01-01, plan, round 1: where a refused write is recorded
Suggested: In the program's log (`tracing`): the check's name, the table, the action, the program's
           version, never the row's content. No table. Sending it to our server comes with the sync
           part. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L15, 2027-01-01, plan, round 1: `auto_vacuum = INCREMENTAL`
Suggested: Confirm it: `ecrs-database` section 10 has it as decided, `doc/DATABASE.md` section 7 as
           "proposed, open". (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L16, 2027-01-01, plan, round 1: how much of the workspace this part makes
Suggested: The root `Cargo.toml` and the crate `esir` as a library, with only the libraries this
           part uses. The other crates and Android stay in `issues/temelj/01`. (flow-plan)
Decided:   "let's accept all of these proposals" (2027-01-01, all of L2 to L16 together)
Reason:    not given
Result:    to be written into the ADR by the planner when the part goes on

## L17, 2027-01-01, plan, round 1: LAW, how long the journal stays on the device
Suggested: Check again; `answers/esir-journal-retention.md` is of 2026-12-21, over 72 hours.
           (flow-plan)
Decided:   answered by `fiscal-docs`, 2027-01-01: the ESIR must list and search the receipts
           issued on the device for the last 30 days (guide v1.17, §7.4.2, П16). No longer
           period found. Older ones may be deleted as far as the fiscalization rules go. A copy
           on our server doesn't replace the 30 days on the device. Not checked: accounting and
           tax retention, personal data.
Reason:    -
Result:    `doc/fiscalization-serbia/answers/esir-journal-retention.md`

## L18, 2027-01-01, plan, round 1: LAW, protection of the ESIR's local data
Suggested: Ask whether a rule speaks of power loss, encryption, copies or loss of the ESIR's own
           database; the ADRs name such a rule only for the L-PFR. (flow-plan)
Decided:   answered by `fiscal-docs`, 2027-01-01: no rule found for the ESIR's own database on
           power loss, encryption, copies or loss; the known one (П15) is for the L-PFR only. So
           these are our own choices. Its reading, not a stated rule: a till that refuses a
           damaged file has no 30-day list (П16), so a way to recover it is needed.
Reason:    -
Result:    `doc/fiscalization-serbia/answers/esir-database-protection.md`

## L19, 2027-01-01, plan, round 1: COMPETITOR, local database, backup and unsent data
Suggested: Ask; `doc/competitors/answers/` has nothing on it. (flow-plan)
Decided:   answered by `competitor-docs`, 2027-01-01: Teron, Galeb and Halkom have a backup; Teron's
           restore deletes the current data. Teron shows how many records wait to be sent. None
           says what happens with a damaged database or an older program on a newer one. Edge
           case, inferred: restoring an old `esir.db` gives the same (till, number) again, and
           the server would silently drop the new receipts.
Reason:    -
Result:    `doc/competitors/answers/local-database-backup-restore.md`

## L20, 2027-01-01, plan, round 1: the part is paused
Suggested: -
Decided:   the developer postponed `foundation` until the phases of the flow are finished
Reason:    "This is something specific for the database."
Result:    Going on: a new `flow-plan`, task `new`, reads this log, writes the ADR amendments of L2
           to L16, goes through steps 1 to 5 for what they changed, and returns `COVERED?`. No
           ADR is amended and no plan is written yet.

## L21, 2027-01-01, the part is paused: the agents have new names
Suggested: -
Decided:   the developer: every agent of this flow starts with `flow-database-`
Reason:    Other flows will come, and these agents are only for the database and the code that
           talks to it.
Result:    `flow-plan` in the entries above is now `flow-database-plan`
