---
name: ecrs-messages
description: Use when designing, adding, changing or reviewing anything that passes between the ECRS UI and the ESIR core - a new command, query, event or error code in `esir-api`, the screen that sends it, the `channel`, `core` or `database` code that serves it - and when asked how data is read, saved or refreshed. Holds the one process every feature follows - read on open, change by command and store the object the core returns, the shape of every answer, how a failure travels from the database to the cashier's message. How each side's code is written is in `ecrs-ui-code` and `ecrs-rust`.
---

# ECRS message process

Every feature reads, changes and fails in the same way, whatever it is about. The UI and the
ESIR core share nothing but messages (ADR-0020); this skill is the order in which they pass.

## 1. The messages

| Message | Direction | Answer |
|---|---|---|
| **Query** (`cashier.list`) | UI → core | one, same `id`: the data, or an error code |
| **Command** (`cashier.update`) | UI → core | one, same `id`: the saved object, or an error code |
| **Event** (`cashier.changed`) | core → every UI | none |

- **The core never asks the UI.** What it needs from a person it announces with an event, and
  the UI sends a command.
- **One command, one permission.** Two actions with different rights, or a field that would
  have to mean "unchanged", are two commands.
- **A secret goes only to the core** (a PIN, a password): it is in no answer and no event,
  and in no log.

### The shape of an answer

Decided by the user, 2027-01-01. Every answer is one of these, so the UI handles each once:

| Message | `result` |
|---|---|
| Create, update, or any command that changes one object | `{ "item": { … } }`: the whole object as saved, in the same shape as in its list |
| A list | `{ "items": [ … ], "total": 57, "offset": 40, "count": 17 }` |
| An error | no `result`; `error.code` (section 4) |

- A list's query carries `offset` and `limit`. `total` is how many match the search, `count`
  how many came. **The end**: `offset + count >= total` → nothing more to ask for.
- A list that is always loaded whole (cashiers, units) has the same shape, with `offset` 0
  and `count` = `total`.

## 2. Read

1. A screen sends its query **each time it opens**, whatever it shows.
2. The core answers with what the logged-in user may see.
3. The UI shows what it already has at once, and replaces it when the answer comes.
4. While the screen is open, the area's event makes it send the query again. Nothing else
   does: no timer, no expiry.

- **The event of a list carries no data.** An event of live state (`cart.changed`) carries
  the whole new state and is used as it is.

## 3. Change

1. The UI sends the command and disables the button until the answer.
2. `channel` parses it and calls one function in `core`.
3. `core` checks the permission, then the data, then writes in one transaction.
4. `database` runs the statement.
5. After the commit, and only then, the core answers with the saved object and sends the event.
6. The UI puts the answer's object into the store (replaced by `id`, or added) and closes the
   form. It stores what the core returned, never what was typed.

A change that arrives by sync goes through step 5 too: the event, without an answer.

## 4. Fail

Each layer turns the failure into its own error, and adds nothing the next doesn't need:

| Layer | Turns | Into |
|---|---|---|
| `database` | a `rusqlite` error | its enum: a refused constraint by name, or a failure |
| `core` | the database's error, or a broken rule | the area's error enum (`CashierError::PinTaken`) |
| `channel` | the area's error | the answer: `"ok": false` and the code |
| UI | the code | the message from `i18next` |

- **Expected**: the cashier can correct it (a taken PIN, a name too long). → Its own code; the
  form stays open with everything typed.
- **Unexpected**: nothing the cashier can correct (the disk is full, the file is damaged).
  → One general code for all of them; the detail goes to the log, never to the UI.
- On any failure the transaction is rolled back and no event is sent.

## 5. Done when

For a new message, show:

1. its row: name, kind, who may send it, its error codes;
2. that every error code has a message for the cashier (ADR-0026);
3. for a command: the event it causes, and the query that event makes the UI send.
