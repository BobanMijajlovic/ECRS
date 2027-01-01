# Phase 6: Review the code

Find what is buggy, what isn't at a senior level, what isn't written our way and what isn't what
the developer asked for, and give the developer one report to decide on.

Three reviewers, all on Opus, each a new agent in a clean context, started by the main agent **in
parallel**, in one message:

| | Agent | Knows | Question | Runs `/code-review` |
|---|---|---|---|---|
| 1 | `flow-database-review-code` | **only the code** | Would a senior developer accept this code? | yes |
| 2 | `flow-database-review-plan` | the record, the ADRs and the code | Is it the functionality that was asked for, by the plan, and does it work? | no |
| 3 | `flow-database-review-style` | our skills and the code | Does it follow all our rules? | no |

Whoever reads the plan starts to believe its explanations and misses mistakes in the code. Whoever
reads only the code can't see that something is missing. So each looks for its own, and none
knows the others' findings.

**In**: the feature's branch, with the last build committed. Tests that aren't finished may be
uncommitted beside it.
**Out**: `review.md`, written by the main agent. **The preparing agent and the three reviewers only read the code and never
change it**, not even an obvious mistake: they report, the developer decides, and
`flow-database-build` fixes.

**The task of each** holds only the path of the package (section 1); for reviewer 2 also the
part's folder and the round. Reviewers 1 and 3 are told nothing of what the part is for, what was
planned or what was found earlier. The package says where to look; **each still reads the changed
code itself**.

**Each returns a digest**, the worst first, and nothing that was fine:

```
<must be fixed | suggested | nice to have> <what is wrong, in one sentence>
  Where: <file and line> | Evidence: <input and result, rule, or source; seen or supposed>
  If it stays: <what goes wrong> | Proposal: <what to change>
```

## 1. `flow-database-review-prepare`: one package for all three

Run first, by itself, on Sonnet. It finds once what each reviewer would otherwise search for, and
writes it to `<scratchpad>/<part>-review-<round>.md`. A map, never a summary: what it would retell
wrongly, all three would miss.

1. **Where it started**: `git merge-base origin/main HEAD`, the branch, and every commit since.
2. **The files** since that commit: new, changed, removed, with the number of lines. Those of
   `doc/` by name only.
3. **The changed code**, exact, as `git diff` shows it. For a changed function, type, table or
   column of old code: the whole of it before and after.
4. **Who uses it**: for each changed thing that existed before, every place that uses it directly,
   with file and line and the line itself. For each new one, who calls it already.
5. **Tests**: the existing tests that reach the changed code, and every existing test that was
   changed, removed or ignored since the start, before and after.
6. **From the second round, and for every repair after the tests or the final build**: only the
   commits since the last review (the task names the last reviewed commit), by points 2 to 5, with
   everyone who uses what they changed. List the code files they changed, with the changed lines. The whole part
   again only when the task says so, because the developer asked for it.
7. What couldn't be found, and why.

The main agent checks the list of files against `git diff --name-only`, then starts the three.

## 2. `flow-database-review-code`: the code, without the plan

1. Load only the general skills for the code (`rust`, `database-design`). Don't open `doc/flows/`.
2. Run `/code-review` with the Skill tool: `high --include-nits --include-pre-existing <folder>`, for the
   changed folders under `crates/`. Name the folder: without it the whole branch is reviewed, and
   that has the plan in it. **For a repair** the target is only
   the code files the package lists, and of the findings keep those about the changed lines or what uses them. It takes only the code, which is why only this reviewer runs it. Not available or failed → say so in the first
   line.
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

## 3. `flow-database-review-plan`: is it what was asked, and does it work

How the code is written isn't looked at, and no coding or review skill is loaded. Ugly code that
does what was asked has no finding here; beautiful code that doesn't, has.

1. Read `request.md`, `plan.md` and the ADRs it lists, `plan-tests.md`, then the code and the
   migrations. `log.md`, `build.md`, `build-log.md` and an earlier `review.md` come last: they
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
4. **Each planned test**: follow it through the code with its values. Would it pass? Would the
   functions even allow it to be written? Return the table: T-number, would pass or not, why.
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
10. Can `build.md` be trusted: its signatures, errors and lines against the code.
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

## 5. The main agent makes the report

1. **See that nobody changed anything**: compare with the snapshot taken before the review (`SKILL.md`, "The
   branch and the PR"). Only what the reading skills saved may be new. Anything else → tell the developer which file and what changed,
   before anything else, and don't commit it.
2. Put the three digests together. The same thing from several is one finding.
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
| `B1` **must be fixed** | a bug; the code doesn't do what the plan says; it breaks an ADR, the law, existing code, or a rule of ours that a skill states as a must; an old test was changed without the developer's confirmation | the developer, with the advice to fix it |
| `S1` **suggested** | it works, but a professional would do it otherwise, a later problem is likely, or it matches a concept of `coding-style` | the developer |
| `N1` **nice to have** | minor: better, but nothing is lost without it | the developer |

7. Write `review.md`:

```
# <Part>: database, review of the code
Round <n>, <date>, commit <hash>: <n> must be fixed, <n> suggested, <n> nice to have

## Good
<what holds, and how it was checked; short>

## Must be fixed
B1. [LAW | SPEED | FUNCTION, if it is dangerous] <what is wrong> (round <n>, found by <code | plan | style>)
    Where:        <file and line>
    Evidence:     <input and result, output, or source>
    If it stays:  <what goes wrong, for whom>
    Proposal:     <what to change> <"in the plan", if the plan is wrong>

## Suggested
S1. <the same shape>

## Nice to have
N1. <the same shape, shorter>

## Developer's decisions
| No. | Round | Decision | State |

## Requirements
<R-number | met, not met, can't tell | file and line>

## Our skills
<what a skill should say differently, or say at all | why>

## Types and limits
<column | plan | table and CHECK | Rust type | limits in the function | same or not>

## Tests
<T-number | would pass or not | why>

## Dropped
<finding | why>
```

Numbers and states are as in `phases/verify-plan.md` (step 4): numbers go on through all rounds,
and earlier findings and decisions stay.

## The rounds (the main agent)

1. **The developer checks the report before anything is fixed.** Show every `B`, `S` and `N` in
   full, in that order, and say of each `B` whether its fix would change the plan or go out of
   the scope. Ask: **go, or fix, and which numbers?** ("fix all B, S1, N2").
2. An `S` or `N` not named → **left**. A `B` not named is never left silently: ask about it by
   itself, with what happens if it stays. A marked one that they want to leave is confirmed
   twice (`SKILL.md`, section 2). Decisions go into `review.md` and, one entry per round, into
   `log.md`.
3. What they chose goes to one **new** `flow-database-build`, task `fix`, with the numbers.
4. The plan is wrong, and the developer wants it changed → back to the plan (phases 3 and 2, and
   the test plan follows), then Build.
5. After the fixes, and the commit of that build, prepare a new package with only the repair, and all three start again, as
   **new** agents. In `review.md` the lines of the tables they return replace the old ones, the others stay. The rounds have no limit:
   only the developer ends them.

## Ends when

Every requirement is met, no `B` is waiting for the developer or for its fix, all three reviewers have looked at the last version of
the code, and the developer said go. Then phase 7.
