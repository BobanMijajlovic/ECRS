# foundation: requests

## 1. First request, 2027-01-01

The main agent proposed `foundation` as the first part: what every other part's tables stand on,
that is the crate, `connection.rs`, `transaction.rs`, `error.rs`, `migrations.rs` and the
`outbox` table. To "Shall I start with `foundation`?" the developer answered:

> Yes

What the developer said earlier the same day, and that this part has to carry out:

> that is the general rule for database, that everything must be covered by the migrations. So
> every time migrations should be like that when we run, we can get the same database. Every new
> migration must be covered with a rollback so that we can roll back on the previous version.
