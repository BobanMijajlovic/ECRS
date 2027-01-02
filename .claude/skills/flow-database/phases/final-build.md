# Phase 8: Final build

Prove that exactly what the developer will merge builds and works in the version the shops get.
The code was compiled many times before this; but the tests were written, and the code perhaps
repaired, after the last full check.

Run by the **main agent** itself: it only runs commands and changes no code.

**In**: phases 6 and 7 are finished, everything is committed and `git status --short` is empty
(what the reading skills saved is committed too).
**Out**: `final-build.md`, and a part that is done.

## Steps

Write down the commit (`git rev-parse HEAD`), then run, in this order:

| | Command | Proves |
|---|---|---|
| 1 | `scripts/check.sh` | format, clippy, libraries, our Rust rules, migrations, build; now also for the tests |
| 2 | `cargo build --workspace --release` | the version for the shops builds |
| 3 | `cargo test --workspace --release -- --include-ignored` | every test, the slow ones too, passes in that version |

- **One fails → still run the others** when they can run, so that one round collects everything.
- **Read the output, not only the last line.** A step that was skipped ("not run", "not
  installed") didn't pass. A missing tool is not a finding: tell the developer what to install.
- **Release is not the same as debug**: by default a number that is too large stops a debug build
  with an error, and in release silently becomes another number. So a test that passes in phase 6
  and fails here is a real mistake, never "only the build".
- A test that fails once and then passes is a finding too: it can't be trusted.
- This proves only the machine it runs on. Windows, Linux and Android are written under "Not
  proven", until the project can build for them.

## Something fails

Each failure gets a number, `E1`, `E2`…, with the exact message and the place. First decide what
has to change. For a failing test that isn't obvious: a new `flow-database-review-tests` answers
whether the test, the code or the description is wrong (`phases/review.md`, section 5).

| What must change | Then |
|---|---|
| **the code** | `flow-database-build`, task `fix`, with the numbers → all tests → phase 7, **only for the repair** → final build |
| **only a test** | `flow-database-test`, task `fix` → all tests → phase 7, only for the repair → final build |
| **only the format** | the main agent runs `cargo fmt --all`, the one change it makes itself → final build, whose step 3 runs all tests; no review. `cargo fmt --all --check` names a file of another part → ask the developer first |
| **the plan, the description of a test, or something out of the scope** (a new library, a file of another part) | stop and ask the developer |

- **Review only for the repair**: the package of `flow-database-review-prepare` holds the commits
  since the last review and every place that uses what they changed. The same reviewers
  look at that, not at the whole part again. The developer sees the report before anything from
  it is fixed, as always.
- "All tests" after a repair is `cargo test --workspace`. It is quick, and finds most mistakes
  before the long release build.
- Existing tests are protected here too (`rules.md`, section 5).
- **Commit** a repair when all tests pass, as always, and start the final build again **from step 1**: what passed
  before the change proves nothing about what is there now.
- **At most four rounds.** The fourth still fails → stop and show the developer: what fails, what
  was tried in each round, and what you would do.

## `final-build.md`

```
# <Part>: database, final build
Result: <clean | fails>, <date>, round <n>, commit <hash>

## Steps
<command | result | time>

## Findings
E1. [test | code | format | plan] <what fails, where> (round <n>)
    Message: <exact>
    Cause:   <…>
    State:   <open | fixed in round <n> | with the developer>

## Not proven
<platform or case | why>

## Quality
| What | Number |
| tests that passed at the first run | <n of all> |
| repair rounds in Test, and on which model | <n> |
| must be fixed, suggested, nice to have, in the first review | <n, n, n> |
| rounds of Review | <n> |
| found only here | <n> |
| found later than it could have been | <numbers, and the phase that should have seen it> |
```

## What was learned

After the clean build, before the last commit, so that the next part doesn't repeat the mistakes of
this one:

1. Go through every `C`, `B`, `F` and `E`, and "Our skills" of `review.md`. Keep what came **twice**
   (here or in an earlier part, `doc/flows/lessons.md`), and what a **later phase found that an earlier
   one should have**.
2. For each propose one place that would stop it, the first that can: a check in `scripts/` or a lint in
   `lint/rust/`; a rule in a skill; a question in a phase of this flow. A mistake that came once and was
   caught in its own phase needs nothing: the flow worked.
3. Write them into `doc/flows/lessons.md`, and show them to the developer with the end report. What they
   accept is made by you, in a commit of its own (`chore(claude): …`) after the merge, never in the
   feature's PR. A new lint or check gets its sample in `lint/self-test/`.

```
| No. | Date, part | What went wrong | Found in | Could be found in | What would stop it | State |
```
States: **proposed**, **accepted**, **done**, **refused**.

## Ends when

All three steps are clean on **one commit**, and that version of the code passed the review and
all tests; a commit with only the format corrected needs no new review. After it only the record in
`doc/flows/` may change, also `process-log.md` and `lessons.md`: `git diff --name-only <hash>` shows nothing else. Anything else changed →
the final build again.

Then the main agent marks the requirements as `built <date>`, sets the part to done in
`doc/flows/README.md`, commits and pushes, marks the PR as ready, and reports to the developer
(`SKILL.md`, section 1).
