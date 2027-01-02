# Phase 7: Review the code and the tests

Find what is buggy, what isn't at a senior level, what isn't written our way and what isn't what
the developer asked for, in the code and in its tests, and give the developer one report to decide
on. It comes after the tests pass: nobody spends a review on code that doesn't work yet.

Four reviewers, all on Opus, each a new agent in a clean context, started by the main agent **in
parallel**, in one message:

| | Agent | Knows | Question | Runs `/code-review` |
|---|---|---|---|---|
| 1 | `flow-database-review-code` | **only the code** | Would a senior developer accept this code? | yes: the code, then the tests |
| 2 | `flow-database-review-plan` | the record, the ADRs and the code | Is it the functionality that was asked for, by the plan, and does it work? | no |
| 3 | `flow-database-review-style` | our skills and the code | Does it follow all our rules? | no |
| 4 | `flow-database-review-tests` | the record, the ADRs, the tests and the code | Are they the right tests, and could they fail at all? | no |

For 1 and 3, "the code" is also the tests: how a test is written is looked at there, and whether it
tests the right thing only by 4.

Whoever reads the plan starts to believe its explanations and misses mistakes in the code. Whoever
reads only the code can't see that something is missing. So each looks for its own, and none
knows the others' findings.

**In**: the feature's branch, with the last build and the finished tests committed, and all tests
passing, except one the developer decided to leave failing.
**Out**: `review.md`, written by the main agent. **The preparing agent and the four reviewers only read the code and never
change it**, not even an obvious mistake: they report, the developer decides,
`flow-database-build` fixes the code and `flow-database-test` the tests.

**The task of each** holds only the path of the package (section 1); for reviewers 2 and 4 also the
part's folder and the round. Reviewers 1 and 3 are told nothing of what the part is for, what was
planned or what was found earlier. The package says where to look; **each still reads the changed
code itself**.

**Each returns a digest**, the worst first, and nothing that was fine:

```
<must be fixed | suggested | nice to have> <what is wrong, in one sentence>
  Where: <file and line> | Evidence: <input and result, rule, or source; seen or supposed>
  If it stays: <what goes wrong> | Proposal: <what to change>
```

## 1. `flow-database-review-prepare`: one package for all four

Run first, by itself. It finds once what each reviewer would otherwise search for, and
writes it to `<scratchpad>/<part>-review-<round>.md`. A map, never a summary: what it would retell
wrongly, all four would miss.

1. **Where it started**: `git merge-base origin/main HEAD`, the branch, and every commit since.
2. **The files** since that commit: new, changed, removed, with the number of lines. Those of
   `doc/` by name only.
3. **The changed code**, exact, as `git diff` shows it. For a changed function, type, table or
   column of old code: the whole of it before and after.
4. **Who uses it**: for each changed thing that existed before, every place that uses it directly,
   with file and line and the line itself. For each new one, who calls it already.
5. **Tests**: the new test files; the existing tests that reach the changed code, and every existing test that was
   changed, removed or ignored since the start, before and after.
6. **From the second round, and for every repair after the final build**: only the
   commits since the last review (the task names the last reviewed commit), by points 2 to 5, with
   everyone who uses what they changed. List the code files they changed, with the changed lines. The whole part
   again only when the task says so: the last look at the whole (`SKILL.md`, section 1), or the developer
   asked for it.
7. What couldn't be found, and why.

The main agent checks the list of files against `git diff --name-only`, then starts the four.

## 2. `flow-database-review-code`: the code, without the plan

1. Load only the general skills for the code (`rust`, `database-design`). Don't open `doc/flows/`.
2. Run `/code-review` with the Skill tool **twice**, so that the tests get a look of their own:
   `high --include-nits --include-pre-existing <files>`, first with every changed file under
   `crates/` except the tests, the migrations too, then with only the changed test files (`*_tests.rs`, and those
   under a `tests/` folder).
   Name the files: without them the whole branch is reviewed, and that has the plan in it. None
   changed in one of the two → that run is left out. **For a repair**, of the findings keep those about
   the changed lines or what uses them. Only this reviewer runs it, because it takes only the code. One of them not available or
   failed → say which in the first line.
3. **Then read the code yourself**:
   - **Bugs**: wrong results, a panic, a lost error, a transaction left open or too short, a
     value cut (`as` to a smaller type) or overflowed, a Rust type that can't hold what the
     column allows, a wrong column or order.
   - **Senior level**: best practice of Rust and SQL, clear names, no repeated logic, no needless
     copy or abstraction, errors that say what happened, nothing half-done.
   - **Improvements**: simpler, faster or smaller, with what it would bring.
4. **What the changes may break.** For every function, type, table or column that existed before
   and was changed: take from the package what it was before and everyone who uses it
   directly (the first level), and ask for each whether it still gets what it expects. A changed result, error,
   order, limit or an empty value is a possible bug, also when it compiles.
5. Try what you suspect on a scratch database or a small program in the scratchpad.
6. **Then the tests**, as code: does each check something, or can it never fail; does it check the
   result and not only that there was no error; does it depend on another test, the order, the clock
   or left-over data; does its name say what it proves; is the same preparation copied from test to
   test; does it say clearly what went wrong when it fails.

## 3. `flow-database-review-plan`: is it what was asked, and does it work

How the code is written isn't looked at, and no coding or review skill is loaded. Ugly code that
does what was asked has no finding here; beautiful code that doesn't, has.

1. Read `request.md`, `plan.md` and the ADRs it lists, `plan-tests.md`, then the code and the
   migrations. `tests.md`, `log.md`, `build.md`, `build-log.md`, `handover.md` and an earlier `review.md` come last: they
   are claims, not evidence. An `.md` file never proves what the code does.
2. **The requests**: each thing the developer asked for, also the later changes → is it there, and
   does it do that.
3. **Each requirement**: **met**, **not met** or **can't tell**, with the file and line seen. With
   it, everything the plan lists: tables, columns, types, limits, indexes, functions with what
   they return and their errors, the migration and its rollback. Return the table.
   **Then column by column, the Rust function against the table**: the type in the plan, in the
   migration, in the row struct, and in every function that writes or reads it; the smallest,
   largest and forbidden values in the function and in the `CHECK`; `Option` exactly where the
   column may be empty; the order and names of the columns in each statement. Any two that differ
   → must be fixed. Return this table too:
   `column | plan | table and CHECK | Rust type | limits in the function | same or not`.
   **Then the secrets and what leaves the till**, for every column and every value a function takes, also
   one the plan forgot: is it kept where the decision says; is anything sent (`outbox`, a message
   type) that the plan doesn't send; can a secret reach a log or an error, also through
   `Debug`; is typed text ever put into the SQL instead of bound; is a row from the server refused
   when it breaks a limit. Judge by our decisions, not by general custom: a cashier's PIN is
   not a secret, it is stored as it is and synced, but it is in no log (ADR-0023). The card's PIN is a secret.
4. **The tests ran already**, and reviewer 4 looks at them. Passing tests don't prove a requirement
   met: look where they don't reach.
5. **Bugs in the behaviour**: go through the everyday uses of `plan-tests.md`, then a refused
   value, a missing row, a failure in the middle, the same action twice. Is the outcome the right
   one? Try it on a scratch database where you can.
6. **What isn't in the plan**: each table, column, index and function that no requirement needs;
   each changed file against the scope in `phases/build.md` and "Out of scope" in `build-log.md`.
7. **Old code that was changed**: compare before and after in the package. What did it do, what does it do now,
   and which existing functionality uses it? Check that against the plan, the tests and
   `build.md` of the part it belongs to: does that part still do what was promised there?
8. **Old tests**: any existing test changed, removed or ignored → must be fixed, unless `log.md`
   has the developer's confirmation for that test.
9. **Is the plan good**, now that the code shows it? Something missing, something that will not
   hold, something that handicaps a later part of `doc/flows/README.md` → a finding "in the plan".
10. Can `build.md` be trusted: its signatures, errors and places against the code.
11. **From the second round**: was each number to fix really fixed, in the code. Points 2 to 10
    only for what the repair touched; return only those lines of the tables.

## 4. `flow-database-review-style`: the code against our skills

Is it written the way we write code? It reads our rules and compares.

1. Find every skill of ours that says how such code is written, by the descriptions in
   `.claude/skills/`: today `coding-style`, `ecrs-rust` and `ecrs-database`, and whatever is added
   later. Read each one whole, with the files it points to. Don't open `doc/flows/`.
   For the tables, the queries, the size and the speed, follow the procedure of
   `.claude/skills/ecrs-database-review/SKILL.md` on the part's files.
2. Run `scripts/check.sh` first. What it reports is a finding as it stands, with its message;
   the rules it checks (ADR-0040, amendment 2027-01-01) are not checked again by reading.
   Then make the list of the other rules, go through every new and changed file and check each
   rule that applies. `coding-style` is followed as its "Detect" and "Decide" steps say, with its
   exceptions; nothing is fixed.
3. Look at the finished parts beside it: the same thing done in another way there (a name, an
   error, the order in a file) is a finding too, also when no rule speaks of it.
4. **Write only what isn't built that way**: the file and line, the rule with its skill and
   section (or the other place in the code), and how it should be. Nothing found → say so, with
   the skills that were read. No taste of your own: without a rule or a pattern it isn't a
   finding.
5. Two of our skills contradict each other, or a pattern repeats in the code and no skill has it →
   one line for the developer: the skill may need a change.

## 5. `flow-database-review-tests`: are they the right tests

What is true, in this order: the approved description of the test, the plan, the code. Read
`plan-tests.md` first, then `request.md`, `plan.md` with the ADRs it lists, then the tests, the code,
and `tests.md`, `log.md` and `handover.md` last.

1. **Every description has its test**, and every test its description.
2. **Each test does what its description says**: the same values, the same expected result,
   nothing left out, nothing made easier; and it goes through the function, not past it, unless
   the description says so.
3. **Each test that still fails**: compare the description, the plan, the test and the code, and
   answer **test**, **code** or **description** (`phases/test.md`, section 2), with the evidence.
   Started during phase 6 or 8 for named tests → do only this, for them.
4. **Each passing test: could it fail at all?** For the important rules (unique values, limits,
   nothing half-written, the sync mark, the order and the pages) take a copy of the project to the scratchpad,
   remove the rule there, and run the test. Still passes → it proves nothing, must be fixed.
5. **Every column and its limits**: in "Coverage" of `plan-tests.md` each has the smallest, the
   largest, one below, one above, the forbidden values, empty and reading back; look that the
   written tests really use those values, in every function that writes the column. One that is missing → must be fixed.
6. **Is the functionality covered?** Something the developer requested that could be broken
   without any test failing → a finding for the test plan.
7. **Was an existing test changed** without the developer's confirmation in `log.md` → must be
   fixed.
8. **After a repair in phase 6**: does the code only satisfy the test (a special case for its values,
   a caught error that nobody sees)? → must be fixed.
9. Return the table: T-number, does what its description says or not, seen to fail when its rule was
   removed or not tried, why. From the second round only for what changed, and the earlier findings
   last, so that you don't ask for the opposite of what was asked before.

## 6. The main agent makes the report

1. **See that nobody changed anything**: compare with the snapshot taken before the review (`SKILL.md`, "The
   branch and the PR"). Only what the reading skills saved may be new. Anything else → tell the developer which file and what changed,
   before anything else, and don't commit it.
2. Put the four digests together. The same thing from several is one finding.
3. **Check before you pass on**: open the place of every "must be fixed", and of whatever two
   reviewers see differently. Not real → "Dropped", with the reason. Can't be settled → show the
   developer both sides; don't choose for them.
4. A finding against something the developer decided (`log.md`, an ADR, a finding left earlier) is
   dropped with the number of that entry, unless it brings a fact they didn't have then.
5. A reviewer that didn't answer, or a skill that didn't run → say it at the top; never fill the
   gap silently.
6. Give each one group. The reviewer's word is a proposal; this table decides:

| Group | Is | Who decides |
|---|---|---|
| `B1` **must be fixed** | a bug; the code doesn't do what the plan says; it breaks an ADR, the law, existing code, or a rule of ours that a skill states as a must; an old test was changed without the developer's confirmation; a test doesn't do what its description says, or can't fail | the developer, with the advice to fix it |
| `S1` **suggested** | it works, but a professional would do it otherwise, a later problem is likely, or it matches a concept of `coding-style` | the developer |
| `N1` **nice to have** | minor: better, but nothing is lost without it | the developer |

7. Write `review.md`:

```
# <Part>: database, review of the code and the tests
Round <n>, <date>, commit <hash>: <n> must be fixed, <n> suggested, <n> nice to have

## Good
<what holds, and how it was checked; short>

## Must be fixed
B1. [LAW | SPEED | FUNCTION, if it is dangerous] <what is wrong> (round <n>, found by <code | plan | style | tests>)
    Where:        <file and line>
    Evidence:     <input and result, output, or source>
    If it stays:  <what goes wrong, for whom>
    Proposal:     <what to change> <in the code | in the test | in the description | in the plan>

## Suggested
S1. <the same shape>

## Nice to have
N1. <the same shape, shorter>

## Developer's decisions
| No. | Round | Decision | State |

## Requirements
<R-number | met, not met, can't tell | file and line>

## Our skills
<what a skill should say differently, or say at all | why> (decided in phase 8, "What was learned")

## Types and limits
<column | plan | table and CHECK | Rust type | limits in the function | same or not>

## Tests
<T-number | does what its description says or not | seen to fail: yes, not tried | why>

## Dropped
<finding | why>
```

Numbers and states are as in `phases/verify-plan.md` (step 4): numbers go on through all rounds,
and earlier findings and decisions stay.

## The rounds (the main agent)

1. **No `B`, no `S`, and nothing marked** → tell the developer in two sentences, with the `N`s in one
   line each, and go on to phase 8 without waiting.
   Otherwise **the developer checks the report before anything is fixed.** Show every `B`, `S` and `N` in
   full, in that order, and say of each `B` whether its fix would change the plan or go out of
   the scope. Then **every dropped finding in one line, with the reason**: the developer may take one
   back, and it gets its number. Ask: **go, or fix, and which numbers?** ("fix all B, S1, N2").
2. An `S` or `N` not named → **left**. A `B` not named is never left silently: ask about it by
   itself, with what happens if it stays. A marked one that they want to leave is confirmed
   twice (`SKILL.md`, section 1). Decisions go into `review.md` and, one entry per round, into
   `log.md`.
   A `B` **in a test** is shown, not asked: the approved description says what is right, so it is
   corrected with the rest. Changing a description, leaving out a planned test and changing an
   existing test are always the developer's.
3. What they chose goes first to one **new** `flow-database-build`, task `fix`, with the numbers in
   the code, and after it to one **new** `flow-database-test`, task `fix`, with the numbers in the
   tests. Nothing in one of them → it isn't started. Then all tests run again, the slow ones too when
   a table or a query changed; one fails → `phases/test.md`, section 2.
4. The plan is wrong, and the developer wants it changed → back to the plan (phases 3 and 2, and
   the test plan follows), then Build.
5. After the fixes, when all tests pass and it is committed, prepare a new package with only the repair, and all four start again, as
   **new** agents. Only tests changed → `flow-database-review-plan` isn't started. In `review.md` the lines of the tables they return replace the old ones, the others stay. The rounds have no limit:
   only the developer ends them.
6. **The tester doesn't agree** with a finding about a test → the next round's reviewers see its answer
   in `tests.md`. The same point still open after four rounds → stop, and show the developer the
   approved description, what each of them says, and what you would do.

## Ends when

Every requirement is met, no `B` is waiting for the developer or for its fix, all tests pass, the reviewers have looked at the last version of
the code and the tests, the last look at the whole is done when it is needed, and the developer said go, or nothing was there to decide. A test the developer
left failing stays open, and the PR a draft. Then phase 8.
