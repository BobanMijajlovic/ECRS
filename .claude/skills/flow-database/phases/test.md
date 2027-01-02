# Phase 6: Test

Write the planned tests, run them on the code that was just built, and repair the code until they
pass, so that the reviewers of phase 7 look at code that works, and every requirement stays true
when someone changes the code later.

| Step | Agent | Model |
|---|---|---|
| 1. Write and run | `flow-database-test`, task `write` or `fix` | Opus |
| 2. The code is repaired, at most four rounds | `flow-database-build`, task `fix` | Opus, when stuck Fable |

The phase starts by itself after the build, and the developer is asked only where it says so. The
tests are reviewed in phase 7, together with the code.

**What is true, in this order**: 1. the description of the test in `plan-tests.md`, which the
developer approved; 2. the plan; 3. the code. The lower one is corrected by the higher one. The
description and the plan contradict each other → the developer decides, nobody else.

**In**: the part's folder, with `plan-tests.md` at `Status: approved`, and the last build committed:
so what changes now is only the tests.
**Out**: `<table>_tests.rs` in the table's folder (declared with `#[cfg(test)]` in the folder's
module file) and `tests.md`.

## 1. `flow-database-test`: write and run

It changes no other code, also when the code is clearly wrong.

1. **Read** `request.md`, `log.md`, `plan.md`, `plan-tests.md`, the ADRs the plan lists, "How to
   use it" in `build.md`, the code, the migrations and the existing tests, and the skills
   `ecrs-rust` and `rust`. The code is read to know what to call, how to prepare the data and
   where a test can reach, never to learn what the right result is: a test that expects what the
   code happens to do proves nothing.
2. **Write exactly the tests of `plan-tests.md`**, with the number in the name:
   `t12_taken_pin_is_refused_for_inactive_cashier`. The values and the expected result come from
   there, never from what the code returns. Variations of one thing may share a test when the
   failure still says which one failed.
3. **Test through the part's public Rust functions**, for writing and for reading back, as
   `phases/plan-tests.md` says. SQL of its own has a test only where its description says that it
   goes past the functions. The tests call the functions **as the plan names them**: one that is
   missing, or takes, returns or refuses something else → the code is wrong. Don't adapt the test
   to it; return it like a failed test.
4. A test you think is missing isn't added silently: it goes under "Seen" in `handover.md`. One that can't be
   written as planned → `BLOCKED`.
5. The tests run on the real migrations and a real file opened by `connection.rs`, a new file for
   each test. Nothing is mocked, and no test depends on another or on the order.
6. **Write all the tests first, then run them all at once**, not one by one: `cargo test
   --workspace`, with the tests of the other parts. Until then only check that they compile
   (`cargo test --workspace --no-run`). Then `scripts/check.sh`, until the tests have no finding in
   it: a simple error found here doesn't come back in phase 8.
7. The **slow** tests are marked `#[ignore = "slow"]` and run separately, in release mode, with
   `-- --ignored`: when the part is built, and whenever its tables or queries change. Not run →
   the part isn't done.
8. **A test fails** → compare it with its description. It doesn't match → correct the test. It
   matches → leave it failing, and write down what was expected, what the code did, and where.
9. A test is never weakened, skipped or removed to make the run pass. **Existing tests are not
   changed** (`rules.md`, section 5). Also when the plan changed a requirement (`to change`, `to
   remove`), its old test is changed only if `log.md` has the developer's confirmation for that
   test; not there → `BLOCKED`.
10. Write `tests.md` (below), without "Findings".

Task `fix`: only the tests named in the task are corrected, or you answer why you don't agree, with
the words of the description. Then `scripts/check.sh` and all tests run again.

## 2. The code is repaired, at most four rounds (the main agent)

A test that matches its description and fails says that the code is wrong. It goes to repair
without asking the developer: they approved what the test describes.

1. Compare with the snapshot (`SKILL.md`, "The branch and the PR"): the tester changed only the
   tests, their declarations and the record.
2. Write each failed test into "Findings" of `tests.md` as `F<n>`, and start a new
   `flow-database-build`, task `fix`, with **all** of them together. What it needs is in the file:
   the approved description word for word, what was expected, what came, and where.
3. It repairs the code and runs all tests. Look at what it changed (`phases/build.md`, "The main
   agent compares"), and that is one round. It isn't committed yet: the repairs go in one commit with
   the tests, when all pass. Still
   failing → the next round, a new agent, which sees in `build-log.md` what the earlier ones tried.
   The same test failed after two repairs → the next one on Fable (`SKILL.md`, "A stronger model when
   the builder is stuck").
4. **The builder says that the test is wrong** (`BLOCKED`) → it isn't argued between the two, and
   the code isn't bent to fit the test. A new `flow-database-review-tests`, only for that test,
   gives one answer with its evidence:

| Answer | Goes to |
|---|---|
| **test**: it doesn't do what its description says | `flow-database-test`, `fix` |
| **code**: the test is right, the code doesn't do it | `flow-database-build`, `fix` |
| **description**: unclear, or against the plan or the request | the developer |

5. **After the fourth round a test still fails → stop** and show the developer: what was approved,
   what the code does, what was tried in each round, and what you would do. The count starts from
   one only after their decision.

Straight to the developer, never repaired on the builder's own: the repair needs a change of the
plan, something out of the scope, or a change of an existing test; and every answer
**description**, which is changed as in `phases/plan-tests.md`, "With the developer".

A test the developer decides to leave failing stays open in `tests.md`, a marked one is confirmed
twice (`SKILL.md`, section 1), and the PR stays a draft.

## `tests.md`

```
# <Part>: database, tests
Result: <passed> of <all> passed, <date>, round <n>

## Tests
<T-number | what it proves | R-number | result>

## Measured
<the slow tests: rows, time of each query, bytes per row, size at the most rows | the plan's number>

## Findings
F1. [test | code | description] T<n>: <what fails> (round <n>)
    Approved: <the description, word for word> (<R-number>)
    Expected: <…>  Got: <…>
    Where:    <the test; the place in the code, if it is known>
    Repairs:  <round | model | what was tried | result>
    State:    <open | fixed in round <n> | with the developer>

## Developer's decisions
| No. | Round | Decision | State |

## Changed existing tests
<the test | why | the entry in log.md>

## Not tested
<what | why>

## Last run
<the command and its output>
```

Slower than planned, or more than 10 % larger than the plan → a finding with the measured numbers.

## Ends when

Every planned test is written and passes, the slow ones too, and every requirement (not the dropped
ones) has at least one; or the developer decided about what still fails. The main agent compares as
after a build: besides the new tests, their declarations and the record, only the confirmed tests may
be different. Then it commits the tests, the repaired code and the record, pushes, and goes on to phase 7
(`phases/review.md`).
