# Phase 5: Build

Turn the approved plan into the migration and the Rust that reads and writes its tables, exactly
as the plan says, and describe it so that nobody has to open the code to use it. Run by the
agent `flow-database-build`, on Opus, in a clean context; a repair that is stuck, on Fable (`SKILL.md`,
"A stronger model when the builder is stuck").

**In**: the part's folder, with `plan.md` and `plan-tests.md` at `Status: approved`. Not approved →
`BLOCKED`.
**Out**: the migration up and down, `<table>_row.rs`, `<table>_queries.rs`, the part's rows in the
sync register of `doc/DATABASE.md`, `build.md` (what exists now and how to use it) and
`build-log.md` (what was done, when and why). No tests: whoever builds doesn't also prove.

**The plan is not changed here.** It can't be built as written, leaves a real question open, or
contradicts an ADR or the code → `BLOCKED`, with what you found and a proposal. A silent
difference from the plan is a mistake, even when it is better.

## The scope

**In scope**: the files the plan names, and the small connections without which they don't work:
the module's declaration in its parent, a library the plan names in `Cargo.toml`, the sync
register, the files of the record. Nothing else in the application is changed, not even to tidy
it or to correct a mistake you see: write the mistake under "Seen" in
`handover.md`.

**Forced to change something else** → stop **before** changing it, and return `BLOCKED`: which
file, why the plan can't be built without it, what could break and who uses it, and whether there
is another way. The developer says yes → change only that, and write it into `build-log.md` under
"Out of scope", with their reason.

## The task

| Task | When | What to build |
|---|---|---|
| `build` | the plan was approved | every requirement that is `planned`, `to change` or `to remove` |
| `fix` | the review, the tests or the final build found something | only the numbers named in the task (`B1`, `S2`, `F1`, `E1`) |

**`fix` is a repair**: the same reading as for `build`, and in the task what doesn't work
correctly. For each number:

1. **Find the cause**, not only the place where it shows. See it fail first: run the test, or try
   the case.
2. **Repair the cause**, as the plan says it should work. Never write code that only makes the
   test pass (a special case for its values, a caught error that nobody sees), and never touch the
   test.
3. **Look for the same mistake** in the part's other functions, and repair it there too.
4. Run all tests (for an `E` number also the command that failed, with `--release` when it had it): the repaired one passes, and nothing that passed before fails.
5. You think the test or the finding is wrong → don't change the code to fit it: return
   `BLOCKED`, with the words of the plan or of the approved description. Another agent decides who
   is wrong (`phases/test.md`, section 2).
6. Write the cause and the repair into `build-log.md`, and correct `build.md` if something is
   used differently now.

## Steps

1. **Read** `request.md`, `log.md`, `plan.md`, `plan-tests.md` (what the code has to pass), the
   ADRs the plan lists, the code and migrations that exist, and `build.md` and `build-log.md` when
   they exist; for `fix` also the file with the numbers: `review.md`, `tests.md` or `final-build.md`.
   **Find the skills for what you will write**, by their descriptions and by `CLAUDE.md`, and load
   every one that fits before the first line of that kind of code: the tables, the Rust, and what
   is added later. The project's own skill wins over the general one. Review skills aren't run
   here: that is phase 7.
2. **Build the whole part in one go**: its tables share one migration and are of use only
   together. In this order: the migration up and down, the row, the queries, the module files,
   the sync register. A released migration is never edited: a change is a new one. One
   that isn't on `main` yet is corrected in place, and your scratch databases are made again
   (`rules.md`, section 5).
   **Every public function is exactly as the plan names it**: its name, what it takes, what it
   returns and its errors. The tests are written from the plan and call it so. It can't be so →
   `BLOCKED`.
   **Lengths and ranges are refused twice**: by the function, with its own error, and by the
   table's `CHECK`, with the same limit. **A unique value is refused only by the table**, and the
   function turns that into its own error.
   **Every column has the Rust type that the plan gives it**, for writing and for reading. A number
   is never turned into a smaller type with `as`, which cuts it silently: use `try_from`, and a
   value that doesn't fit is an error.
3. **Nothing beyond the plan** ("The scope"): no extra column, index, function or option "for
   later". Something that would be good to have → "Seen" in `handover.md`.
4. **Check**, and correct until all is clean:
   - `scripts/check.sh` (format, clippy, the libraries, our Rust rules, the migrations, then the build; ADR-0040,
     amendment 2027-01-01) and `cargo test --workspace` (the tests of earlier parts must still
     pass);
   - the migration forward, back and forward on a scratch database, then `PRAGMA
     integrity_check` and `PRAGMA foreign_key_check`;
   - each query of the plan with `EXPLAIN QUERY PLAN`: it uses the index the plan names;
   - "Done when" of `ecrs-database` (section 11) and of `ecrs-rust` (section 8).

   A test fails → find out why; never change it (`rules.md`, section 5).
   Only a test of **this part**, of a requirement that is `to change` or `to remove`, may fail
   here: name it in `build-log.md`. A test of another part that fails means the new code is wrong.
5. **Write `build.md`**:

```
# <Part>: database, what was built
Built: <date>, from the plan approved <date>

## What was made
<file | what it holds>

## Requirements
<R-number | file, and the function, column or constraint that meets it>
(no line numbers: the first repair makes them wrong)

## Types and limits
<column | type and CHECK in the table | Rust type | limits in the function | may be empty>

## How to use it
<each function: signature | what it does | returns | every error and when | an example call>
```

   and add one entry at the end of `build-log.md`, which is only added to, never rewritten:

```
## Build <n>, <date>, <from the plan approved <date> | after review round <n>: B1, S2 | after the tests: F1 | after the final build: E1>
(each file with its whole path from the root of the project: `check_scope.py` looks for it)
New:          <file, table or function | what it is | R-numbers>
Changed:      <file | before and now | why | R-number or the number it fixes>
Removed:      <what | why>
Out of scope: <nothing | file, what, why, the developer's reason>
Checks:       <command | result>
```

   "How to use it" is written for the agent that builds `core/` and has only this file. What the
   plan left open and you settled goes into `log.md` as "taken by the agent, not asked".

## Ends when

It compiles, every check is clean, every requirement has its place in `build.md`, and every
changed file is in `build-log.md`.

## The main agent compares

The agent's word isn't enough. Take the snapshot before each build or fix (`SKILL.md`, "The
branch and the PR"), and after it run

`python3 .claude/skills/flow-database/check_scope.py compare <scratchpad>/<part>-before --build-log
doc/flows/<part>/database/build-log.md`

It fails when a test file differs (the builder broke the rule about tests), or when a changed, new or
missing file isn't in the newest entry of `build-log.md`. The record's own files and what the reading
skills saved are let through. A file isn't in the log → ask the builder. It is in scope → it goes into the log. It is
out of scope → the developer decides whether it stays; if not, the same builder takes back only
its own change. The developer may have changed a file meanwhile: ask, don't undo.

The first build: commit with the reason, and push (`SKILL.md`, "The branch and the PR"); after the first build also the draft PR. Then phase 6, the
tests, with a new agent. A repair goes back to the phase that asked for it, and is committed there,
when all tests pass.
