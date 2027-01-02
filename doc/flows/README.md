# Flows: the parts of the application and where each is

Each part goes through the database flow (`flow-database` skill). Its record is in
`<part>/database/`: all requests, the log of suggestions and decisions,
the plan, its verification with the developer's decisions, what was built, the review, the
tests and the final build. The flows for `core/` and for the UI come later and get their own folder beside
`database/`.

Phases: not started → plan → verify plan ⇄ fix plan → approved → plan tests (⇄ plan) →
build → test (⇄ repair) → review → final build → done.
While the plan is verified and fixed, the round is written too: `verify plan, round 2`.

| # | Part | Tables | Database |
|---|---|---|---|
| 0 | `foundation` | `outbox`, and no table of its own beside it: the crate, `connection.rs`, `transaction.rs`, `error.rs`, `migrations.rs` | plan, paused 2027-01-01 after round 1 of questions (`log.md`, L20) |
| 1 | `cashier` | `cashiers` | not started |
| 2 | `catalog` | `tax_labels`, `tax_label_rates`, `units`, `categories`, `items`, `item_categories` (`doc/schema/catalog.sql`) | not started |

The order of 0 to 2 is a proposal of 2027-01-01. The other parts are added as they are
agreed; the tables known so far are in the sync register of `doc/DATABASE.md`.

## Questions waiting for a plan

None. A question for a part that hasn't started is written here as a table: part, question,
proposal. When the part starts, it moves into its `log.md`.
