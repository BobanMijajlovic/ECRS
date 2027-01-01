# Phase 8: Final build

Prove that exactly what the developer will merge builds and works in the version the shops get.
The code was compiled many times before this; but the tests were written, and the code perhaps
repaired, after the last full check.

Run by the **main agent** itself: it only runs commands and changes no code.

**In**: phase 7 is finished, everything is committed and `git status --short` is empty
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
  with an error, and in release silently becomes another number. So a test that passes in phase 7
  and fails here is a real mistake, never "only the build".
- A test that fails once and then passes is a finding too: it can't be trusted.
- This proves only the machine it runs on. Windows, Linux and Android are written under "Not
  proven", until the project can build for them.

## Something fails

Each failure gets a number, `E1`, `E2`…, with the exact message and the place. First decide what
has to change. For a failing test that isn't obvious: a new `flow-database-review-tests` answers
whether the test, the code or the description is wrong (`phases/test.md`, section 2).

| What must change | Then |
|---|---|
| **the code** | `flow-database-build`, task `fix`, with the numbers → phase 6, **only for the repair** → all tests → final build |
| **only a test** | `flow-database-test`, task `fix` → its reviewers (`phases/test.md`, sections 2 and 3) → all tests → final build |
| **only the format** | the main agent runs `cargo fmt --all`, the one change it makes itself → final build, whose step 3 runs all tests; no review. `cargo fmt --all --check` names a file of another part → ask the developer first |
| **the plan, the description of a test, or something out of the scope** (a new library, a file of another part) | stop and ask the developer |

- **Review only for the repair**: the package of `flow-database-review-prepare` holds the commits
  since the last review and every place that uses what they changed. The same three reviewers
  look at that, not at the whole part again. The developer sees the report before anything from
  it is fixed, as always.
- "All tests" after a repair is `cargo test --workspace`. It is quick, and finds most mistakes
  before the long release build.
- Existing tests are protected here too (`SKILL.md`, "Existing tests are not changed").
- **Commit** a repair when its build or its tests are finished, as always, and start the final build again **from step 1**: what passed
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
```

## Ends when

All three steps are clean on **one commit**, and that version of the code passed the review and
all tests; a commit with only the format corrected needs no new review. After it only the record in
`doc/flows/` may change, also `process-log.md`: `git diff --name-only <hash>` shows nothing else. Anything else changed →
the final build again.

Then the main agent marks the requirements as `built <date>`, sets the part to done in
`doc/flows/README.md`, commits and pushes, marks the PR as ready, and reports to the developer
(`SKILL.md`, section 2).
