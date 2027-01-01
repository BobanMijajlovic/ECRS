# Phase 7: Test

Write the planned tests, run them, and have them checked by someone who didn't write them, so that
every requirement of the plan is proven, and stays true when someone changes the code later.

| Step | Agent | Model |
|---|---|---|
| 1. Write and run | `flow-database-test`, task `write` or `fix` | Opus |
| 2. Review the tests, two in parallel | `flow-database-review-code`, task `tests`, and `flow-database-review-tests` | Opus |
| 3. Writer and reviewers settle the tests, at most four rounds | the main agent leads | |
| 4. The code is repaired, at most four rounds, then reviewed | `flow-database-build`, task `fix` | Sonnet |

**What is true, in this order**: 1. the description of the test in `plan-tests.md`, which the
developer approved; 2. the plan; 3. the code. The lower one is corrected by the higher one. The
description and the plan contradict each other → the developer decides, nobody else.

**In**: the part's folder, with `plan-tests.md` at `Status: approved`, after the developer's go on
the code, with the last build committed: so what changes now is only the tests.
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
   goes past the functions.
4. A test you think is missing isn't added silently: name it in your answer. One that can't be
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
   changed** (`SKILL.md`, section 2). Also when the plan changed a requirement (`to change`, `to
   remove`), its old test is changed only if `log.md` has the developer's confirmation for that
   test; not there → `BLOCKED`.
10. Write `tests.md` (below), without "Findings".

Task `fix`: only the tests named in the task are corrected, then `scripts/check.sh` and all tests run again.

## 2. The review of the tests

The tests aren't committed yet: that is done once, when they are finished. The main agent takes the
snapshot (`SKILL.md`, "The branch and the PR") and the list of the test files that are new or changed. Then it starts both, in one message, each
a new agent in a clean context. Both only read, and return a digest in the shape of
`phases/review.md`.

### `flow-database-review-code`, task `tests`: are they well written

It gets only the list of test files, and knows neither the plan nor the descriptions.

1. Run `/code-review` with the Skill tool: `high --include-nits --include-pre-existing
   <the test files>`. Not available or failed → say so in the first line.
2. Then read the tests yourself: does each check something, or can it never fail; does it check
   the result and not only that there was no error; does it depend on another test, the order,
   the clock or left-over data; does its name say what it proves; is the same preparation copied
   from test to test; does it say clearly what went wrong when it fails.

### `flow-database-review-tests`: are they the right tests

It gets the part's folder and the list of test files, and reads `plan-tests.md` first, then `request.md`,
`plan.md` with the ADRs it lists, then the tests, the code, and `tests.md` and `log.md` last.

1. **Every description has its test**, and every test its description.
2. **Each test does what its description says**: the same values, the same expected result,
   nothing left out, nothing made easier; and it goes through the function, not past it, unless
   the description says so.
3. **Each failed test**: compare the description, the plan, the test and the code, and give one
   answer with the evidence:

| Answer | Goes to |
|---|---|
| **test**: it doesn't do what its description says | `flow-database-test`, `fix` |
| **code**: the test is right, the code doesn't do it | `flow-database-build`, `fix` |
| **description**: unclear, or against the plan or the request | the developer |

4. **Each passing test: could it fail at all?** For the important rules (unique values, limits,
   nothing half-written, the order and the pages) take a copy of the project to the scratchpad,
   remove the rule there, and run the test. Still passes → it proves nothing, must be fixed.
5. **Every column and its limits**: in "Coverage" of `plan-tests.md` each has the smallest, the
   largest, one below, one above, the forbidden values, empty and reading back; look that the
   written tests really use those values. One that is missing → must be fixed.
6. **Is the functionality covered?** Something the developer requested that could be broken
   without any test failing → a finding for the test plan.
7. **Was an existing test changed** without the developer's confirmation in `log.md` → must be
   fixed.

## 3. Writer and reviewers, at most four rounds (the main agent)

What is wrong **in a test** is settled between the writer and the reviewers, without the
developer: the approved description says what is right.

1. Compare with the snapshot: the reviewers changed nothing, except for what the reading skills saved.
2. Put the two digests together, one finding for the same thing, and write them into `tests.md`.
3. Every finding with the answer **test**, and everything about how the tests are written, goes at
   once to a new `flow-database-test`, task `fix`, all together. It corrects each, or answers why
   it doesn't agree, with the words of the description. All tests run again.
4. Both reviewers look again, as new agents: at what changed since the last snapshot (the main agent gives
   the difference), at the writer's answers,
   and at what still fails. `flow-database-review-tests` reads the earlier findings last, so that
   it doesn't ask for the opposite of what was asked before.
5. That is one round. Nothing open about the tests → section 4. A **nice to have** alone doesn't
   start another round: it is listed.
6. **After the fourth round something is still open → stop.** The writer and the reviewers
   collide. Show the developer each open point: the approved description, what the writer says,
   what the reviewer says, what was tried in the four rounds, and what you would do. The developer
   decides, and that isn't argued again. The count starts from one only after their decision.

Never settled this way, always the developer's: a change of a description, a planned test left
out, and a change of an existing test (`SKILL.md`, section 2).

## 4. The code is repaired, at most four rounds (the main agent)

The tests are settled, so a test that still fails, with the answer **code**, says that the code is
wrong. It goes to repair without asking the developer: they approved what the test describes.

1. Start a new `flow-database-build`, task `fix`, with **all** failed tests together, each as:

```
F<n>, T<n>: this doesn't work correctly, repair it
  Approved: <the description, word for word> (<R-number>)
  Expected: <…>  Got: <…>
  Where:    <the test; the place in the code, if it is known>
```

2. It repairs the code and runs all tests. Look at what it changed (`phases/build.md`, "The main
   agent compares"), commit that build without the unfinished tests, and that is one round. Still failing → the next round, a new agent,
   with what the earlier one tried (`build-log.md`).
3. **After the fourth round a test still fails → stop** and show the developer: what was approved,
   what the code does, what was tried in each round, and what you would do.
4. **All pass → one review of everything that was repaired**: phase 6, only for the
   repairs and what uses them, with its report to the developer. What they have fixed there → all tests run again.

Straight to the developer, never repaired on the builder's own: the repair needs a change of the
plan, something out of the scope, or a change of an existing test; and every finding with the
answer **description**, which is changed as in `phases/plan-tests.md`, "With the developer".

A test the developer decides to leave failing stays open in `tests.md`, a marked one is confirmed
twice (`SKILL.md`, section 2), and the PR stays a draft.

## `tests.md`

```
# <Part>: database, tests
Result: <passed> of <all> passed, <date>, round <n>

## Tests
<T-number | what it proves | R-number | result | checked that it can fail: yes, no>

## Measured
<the slow tests: rows, time of each query, bytes per row, size at the most rows | the plan's number>

## Findings
F1. [must be fixed | suggested | nice to have] [test | code | description] <T-number, what is wrong> (round <n>)
    Approved: <what the description says>
    Test:     <what the test does>
    Code:     <what the code does, file and line>
    If it stays: <what goes wrong in the shop> | Proposal: <…>
    Writer:   <corrected | doesn't agree, because …>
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

Every planned test is written, was reviewed and passes, the slow ones too, and every requirement
(not the dropped ones) has at least one. The main agent looks at `git diff` as after a build
(`phases/build.md`): besides the new tests, their declarations and the record, only the confirmed
tests may be different. Then it commits the finished tests
with the record, pushes, and starts phase 8 (`phases/final-build.md`).
