# Phase 4: Plan the tests

Describe in words every test that proves the tables and their functions do what the plan says,
store exactly what was sent, refuse what must not be there, stay fast and take no more space
than they need. Run by the agent `flow-database-plan-tests`, on Opus, in a clean context.

**In**: the part's folder, with `plan.md` at `Status: verified`. Nothing is built yet.
**Out**: `plan-tests.md` in the same folder. No test code, no change of the plan.

It comes before Build on purpose: tests planned from the code prove only that the code does what
it does. Planned from the plan, they say what the code has to pass.

**We test our Rust functions, and the database through them.** A test calls the part's public
functions as `core/` will: it writes with one function, reads back with another, and looks at what
comes out, the value or the error. SQLite itself isn't tested: that it stores, sorts or keeps a
transaction is its makers' work; that **we** use it rightly is ours. Every test names the function
it goes through. A test goes past the functions only where a group below says so, because the
functions can't show it.

**You suggest as many tests as cover the part.** The groups below are where to look, not a list
to fill. Each test must be able to fail for a reason no other test covers; ten that prove the
same thing are one. What a group doesn't need for this part is said, with the reason.

## Steps

1. **Read** `request.md`, `log.md`, `plan.md`, the ADRs it lists, `verify-plan.md`, and the skills
   `ecrs-database` and `database-design`. For a part that exists, also its `plan-tests.md` and
   tests: only what the plan changed gets new tests. An old test that would have to change is
   returned as a question, each by itself (`rules.md`, section 5).
2. **Ask what the screens show**, with the `screen-docs` skill, the part, and that you plan its
   tests: they often show what no ADR explains. From each screen, dialog and message take what a person
   can type, choose, search, sort and switch, and in which order they do it. Each is an everyday
   use or a case to test. Something on a screen that the plan doesn't cover, or that says
   otherwise, isn't settled by a test: return it as a finding on the plan. A part with no screen
   → say so.
3. **Go through the groups**, for every table, every column and every function.

### Everyday use

What the shop does all day, in the order it happens, with realistic values. First write down the
most common uses of the part (from the screens, the requests and the ADRs), the most frequent
first. Then, for each, **as many variations as are needed to trust the function that writes**:

- only the required fields; all fields; each optional field present and missing;
- each value of a fixed list (Menadžer, Kasir; active, inactive);
- usual names and values: short and long, two words, with Č, Ć, Š, Ž, Đ, with spaces at the ends;
- several in a row, and the same action repeated;
- whole stories over several functions: add a cashier, change the name, change the PIN, switch
  off, switch on, and after each step read everything back.

### Write and read back

Every function that writes: what was sent is in the table, column by column, exactly. A change
changes only its row and its columns. A change of a row that doesn't exist is an error.
**A refused change leaves the row exactly as it was**: one good and one wrong value sent together
change neither.

### Limits of every column

The smallest and the largest allowed value pass; the first one beyond each is refused. Also
empty, missing, and the wrong kind (letters in a PIN). A letter with a mark counts as one.

**In every function that writes the column**, not only in the one that adds: a limit forgotten in
the change lets in what the add refuses.

**Together in one row**: every column at its largest, every column at its smallest, and every
optional one empty. Where the plan makes one column depend on another, each allowed and each forbidden pair.

**Unusual text**, for every column that a person types or an import fills: Cyrillic, an emoji, a new line
or a tab from a paste, an apostrophe, and `š` sent as one character and as two (`s` and its mark).
The plan doesn't say whether it is stored, changed or refused → a finding on the plan ("A test that
the plan doesn't cover", below), never a guess.

**Two levels**: each wrong value is tried through our function, and then written directly into
the table, past the function. Both must refuse it, and with the same limit.

**The Rust function against the table**: the function is the driver of the table, and the two are
written separately, so they can disagree without an error. For **every column**, in both
directions, writing and reading:

| Value | Must |
|---|---|
| the smallest and the largest allowed | be written and read back the same |
| one below and one above | be refused by both, with the function's own error |
| each forbidden value inside the limits (a PIN with a letter, a level that doesn't exist) | be refused by both |
| zero, negative, empty text, only spaces | be as the plan says for that column |
| missing (`None`) | be allowed exactly where the column may be empty |
| a value that the Rust type can't hold, written straight into the table | be refused by the table; a table that takes it is a finding, and reading it must give an error, never another number |

A value that the Rust type itself can't express (300 in a `u8`, a third level in an enum) can't be
sent through the function: then it is tried only on the table, and the description says so.

### Unique values and connections

A duplicate is refused, also against an inactive row. Only the table decides this, and the
function turns its refusal into its own error ("the PIN is taken"): a check before the write
would be one more query, and the table would still have to check. A missing parent row is refused.

### Reading

Nothing found, one, many. Every filter, alone and together; the order, also with equal values.
**Limit and offset**: the first, a middle, the last and an empty page; limit 0 and larger than
the table; all pages together give every row exactly once, and `total` is right.
**Search by text**: `%`, `_` and `'` are found as ordinary characters; small and capital letters,
also Č, Ć, Š, Ž, Đ, and a part of a word, as the plan says.

### The sync mark

For every table that has `synced_at` (`ecrs-database`, section 8): each function that adds or changes
a row on the till leaves `synced_at` empty, also when the row was already synced, and writes its `outbox` row in
the same transaction. A refused one changes neither. The server's confirmation of an older change
doesn't mark a row that was changed again meanwhile. A row that came from the server is stored with
`synced_at` set. A part of this that isn't the work of the part's own
functions → "Not tested", with who does it. A local-only table → say so.

### Secrets and what leaves the till

By the plan's section of the same name; nothing there → say so in one line.

- **A secret that isn't kept in the database**: after the function that receives it, its value is in
  no column of any table, and in no `outbox` row.
- **Whatever isn't sent** is not in the `outbox` row, with every optional field filled.
- **No secret, and no cashier's PIN (ADR-0023), is in an error's text**, nor in what `Debug` prints of the row: that is what reaches the log.

### Failure

A failure in the middle of a transaction leaves nothing written. The migration forward, back
and forward, on an empty database and on one with rows.

### Speed

Every select and every check uses the index the plan names (`EXPLAIN QUERY PLAN`). Then say for
each table whether it can grow large, with the number of rows from `doc/DATABASE.md`. It can →
a **slow** test fills it to that number and measures the frequent queries, the last page too.
It can't → say why not.

### Size and field types

Does the largest value fit, and do we use more space than needed? In SQLite a whole number takes
as many bytes as its value needs, so space is saved by what is stored.

1. The smallest and largest value of every column, written and read back the same: the Rust type
   is large enough.
2. `typeof()` of every column is what the plan says: a date and money are `integer`, never `text`
   or `real`.
3. A date is whole seconds: milliseconds are refused, a date after 2038 works.
4. A sum of many of the largest amounts doesn't overflow.
5. **Slow**: the bytes per row, with the usual values and with the largest, the indexes counted
   separately, and the size at the most rows expected. **More than 10 % above the plan fails.**

A type that is too small, or a column that could be stored smaller, is already visible now →
don't wait for the test: return it as a finding on the plan, with the bytes or MB it costs
("A test that the plan doesn't cover", below).

4. **Write `plan-tests.md`**:

```
# <Part>: database, test plan
Status: draft

## Everyday use
<the common uses, the most frequent first | how often | source>

## Tests
### <group>
T1. [fast | slow] <what is done, with the values> → <what must be true after it> (<R-number>, <table.column or function>)

## Coverage
<each requirement and function | its T-numbers>
<each column | smallest | largest | one below | one above | forbidden | empty | read back: its T-numbers>

## Not tested
<what | why>
```

   The values are written out ("16 characters: …", "PIN 0000"), not "a long name". T-numbers are
   never reused or renumbered; a dropped test stays, as `T5. [dropped] …`. Each test names all its
   R-numbers one by one, never `R1–R4`: `check_flow.py` reads them.
5. **Check**: nothing in "Coverage" is without a number, and another agent could write each test
   without asking what the right result is. The plan doesn't say the right result → `BLOCKED`.

## With the developer (the main agent)

1. **The verifier looks once** at each new version made after a plan round: a new
   `flow-database-verify-plan`, task `tests`. It looks only for a column, limit, function, requirement or
   common use without a test, and for a test that expects something the plan doesn't say. Its
   findings go into `verify-plan.md` under "## Test plan", numbered on.
   One right answer by the plan → the same agent corrects it, without asking.
2. **The plan and the tests are approved together, in one stop.** Show the developer, short, with the
   paths of both files:
   - the plan's "In short" and "Coverage": what will be built, and what was left out;
   - every **default** and every **suggestion** still waiting, each in one line with its number;
   - the dangerous decisions that were confirmed;
   - the number of tests in each group, the everyday uses, what isn't tested and the findings.

   Ask: **do you approve the plan and the tests, or what do we change?** A change of the plan, a
   refused default or a suggestion they take becomes a `P` (below). Not named → a default stays, a
   suggestion is **left**. The developer names a test by its number ("change T7") or describes a new one in their
   own words ("also try two cashiers with the same name"). The same agent writes it into the
   file, a new one with the next free number, and returns what changed; as many rounds as they
   want. The decisions go into `log.md`.

### A test that the plan doesn't cover

Before writing what the developer asked for, the agent compares it with the plan and the
requests. Not covered, or not aligned with them → it doesn't write the test yet, and returns:
what the developer asked, what the plan says now (the R-number, or "nothing"), and what would
change in the plan. The main agent asks: **"The plan doesn't cover this. Do you want the plan
changed?"**

| The developer | Then |
|---|---|
| confirms | it becomes a request for the plan, `P1`, `P2`…; its test is written and marked `waits for P1` |
| doesn't confirm | no request; the test is left out, or changed to what the plan says |

What the agent itself found wrong or missing in the plan (a screen, a type, a limit): one right answer
by a source → a `P` without asking, sent to the planner (task `fix`) before the developer is shown
anything; otherwise it is asked in the same way and becomes a `P` only when confirmed. A dangerous one is confirmed twice
(`SKILL.md`, section 1).

`P` requests are kept in `plan-tests.md`, so that none is lost when the session ends:

```
## Requests for the plan
P1. <the developer's words> (<date>)
    The plan now: <R-number and what it says, or "nothing">
    To change:    <what>
    Tests:        <T-numbers that wait for it>
    State:        <collected | sent, <date> | in the plan, <R-numbers>>
```

**They are collected, not sent one by one**: the plan goes back once, with all of them, when the
developer has said everything they want changed.

### The developer approves

| Requests for the plan | Then |
|---|---|
| none open | `plan.md` and `plan-tests.md` both get `Status: approved <date>` → Build, phase 5 |
| one or more | back to the plan, as below |

1. Write all of them into `request.md` as one new request, with their `P` numbers and the
   developer's words. `plan-tests.md` gets `Status: waiting for the plan`, `plan.md` becomes a
   draft, and the state of each `P` is **sent**.
2. Start a **new** `flow-database-plan`, task `improve`. The whole process runs again: its questions, the
   changed plan, and the verification with its fixes.
3. Start a **new** `flow-database-plan-tests`. It keeps the tests that the change didn't touch, corrects
   the descriptions of the others (a test already written needs the developer's confirmation), adds what the new plan needs, and checks each `P`: **in the plan**, or not, which
   is a finding.
4. Show the developer first what is new and changed, then ask again for the approval.
   New requests → round again.

The loop has no limit. It ends only when the developer approves both and no request for the
plan is open.

## Ends when

The developer approved the plan and the tests, no `P` is open, and no test waits for one: both files
have `Status: approved <date>`. Silence or an answer about something else isn't a yes. Then the main agent makes the first commit, with the plan, the tests and the rest of the record, and
pushes it (`SKILL.md`, "The branch and the PR"). Then Build, phase 5.
