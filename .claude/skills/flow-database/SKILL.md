---
name: flow-database
description: Use when the database side of an ECRS part is to be built or improved - "let's build the cashiers", "run the database flow for cashiers", "start the next part", "improve what we did for units" - or when a stopped part is continued. One main agent leads the part (its tables, migrations and the Rust functions that read and write them) through eight phases - plan, verify the plan, fix the plan, plan the tests, build, test, review, each by a separate agent, and the final build - and keeps the record of every phase in doc/flows/. Not for the functions in `core/`, the messages or the screens.
---

# Database flow

A part of the application gets its tables and the Rust functions that read and write them,
exactly as its plan says, reviewed by someone who didn't build it and proven by tests that all
pass. What was decided, done and checked stays readable for whoever comes next.

**In it**: the migration up and down, `<table>_row.rs`, `<table>_queries.rs`, their tests.
**Not in it**: who may do something, messages, events, the order of steps of one action
(`core/`).

| Phase | Agent | Model | Instructions |
|---|---|---|---|
| 1. Plan | `flow-database-plan`, task `new`, `improve` or `review` | Opus | `phases/plan.md` |
| 2. Verify the plan | `flow-database-verify-plan` | Opus | `phases/verify-plan.md` |
| 3. Fix the plan | `flow-database-plan`, task `fix` | Opus | `phases/plan.md`, "Fixing the plan" |
| 4. Plan the tests | `flow-database-plan-tests` | Opus | `phases/plan-tests.md` |
| 5. Build | `flow-database-build`, task `build` or `fix` | Opus | `phases/build.md` |
| 6. Test | `flow-database-test`, task `write` or `fix` | Opus | `phases/test.md` |
| | `flow-database-build`, task `fix`, while a test fails | Opus, when stuck Fable | `phases/test.md`, section 2 |
| 7. Review the code and the tests | `flow-database-review-prepare` | Opus | `phases/review.md` |
| | then `flow-database-review-code`, `flow-database-review-plan`, `flow-database-review-style` and `flow-database-review-tests`, in parallel | Opus | `phases/review.md` |
| 8. Final build | the main agent itself | | `phases/final-build.md` |

Phases 2 and 3 repeat until the verifier has nothing critical left. Then the tests are planned, and the
developer approves the plan and the tests **together**. What they ask for there and the plan doesn't
cover goes back to phase 1, and 1 to 4 repeat until they approve with nothing left to change.
Only then does Build start. Test follows each build without asking the developer, and the code is
repaired until the tests pass. Then the code and the tests are reviewed together, once, with one
report: what the developer wants fixed goes through the tests and the review again, until their go.
The final build is last: whatever has to be repaired there goes through tests and review again, and
ends with a new final build.

**Read `rules.md` first**: the record and its formats, what each agent may read, existing tests, what
is dangerous. It holds for every agent, also for you. This file is only for the main agent.

## 1. The main agent

The main conversation leads; it writes no code, no plan and no test itself. Of
the review it makes only the report, from what the reviewers return. In `plan.md` it changes only the status and, after the final build, the state of what was built.

### Starting with the command

The developer starts with `/run-flow-database`, usually with the feature's name, and then describes
it:

| Typed | Then |
|---|---|
| nothing | ask which feature, and show the ones of `doc/flows/README.md` with their phase |
| only the name | **first** check the name (step 1 below). It is free → ask the developer to describe the feature: what it has to do, in their own words |
| the name and a description | check the name, then go on with the description |

**The same or a similar feature exists → say that before anything else, and start nothing**: no
folder, no branch, no agent, until the developer says whether it is that one or really a new one.
The description is written word for word into `request.md`. What is missing in it isn't asked here:
the planner asks, in its rounds. Then the steps below, and Plan starts.

### The steps

1. **Settle the feature's name** before any folder is made or changed. Compare what the
   developer said with every folder in `doc/flows/` and the list in its `README.md`: the same
   name, another word or language for it ("kasiri", "users"), or the same tables.

   | Found | Then |
   |---|---|
   | nothing | the name they typed fits the rules (`rules.md`, section 3) → use it, without asking again; otherwise propose one, and go on after their yes |
   | the same or a similar feature has a folder | **stop and ask**: "`cashier` already exists: <its phase, what is built, date of the last request>. Do we update it, or is this a new feature?" |
   | the developer already said it plainly ("continue the cashiers", "change `cashier`") | say in one line which feature and its state, and go on |

   **Update** → the wish is added to its `request.md`: a stopped part goes on from its phase, a
   finished one as in section 2. **New** → it needs another name; propose one that shows the
   difference. Never make a second folder for the same thing, and never start over in an
   existing one.
   Then the branch ("The branch and the PR", below).
   A new part → write the developer's words into `request.md`, its waiting questions from
   `README.md` into `log.md`, and start Plan.
2. Start each phase as a **new agent** of the table above, with its model, one after the
   other; only phase 8 you run yourself. One part at a time in the whole project: migrations are numbered in one row, and two
   parts built at once would take the same number. The agent's task holds only:

   | Agent | In its task |
   |---|---|
   | every one but the three below | the part, the phase, the path of its instructions and of the part's folder; its task (`new`, `fix`, `tests`…), when it has more than one; the round, and for a fix the numbers; for `-review-plan` and `-review-tests` also the path of the package |
   | `-review-prepare` | the path of its instructions, the round, where to write the package; from the second round the last reviewed commit, or "the whole part" |
   | `-review-code`, `-review-style` | the path of their instructions and of the package, and **never** the part's folder: they must not know the plan |

   **Nothing else**: not what an earlier
   agent said, not what you think of it, not what the developer said in the conversation. Something
   is missing from the record → write it there, not into the task.
   **Measure it**: each time an agent returns, also a continued one, run
   `python3 .claude/skills/flow-database/process_log.py add doc/flows/<part>/database --phase
   <phase> --round <n> --agent <the agent's id> --result "<15 questions | 2 critical, 3 suggestions |
   41 of 42 tests pass>"`. The phase is `plan`, `verify`, `fix plan`, `plan tests`, `build`,
   `test`, `review` or `final build`; a repair counts to the phase that asked for it, and a round
   is one pass of that phase's loop. The agents its skills started are added by the script. A skill you run
   yourself is added too. Never write or estimate a number by hand. Run `process_log.py start
   <folder>` when the feature starts and in every new session that continues it.
3. After each phase, check that its file exists and its "Ends when" is met. Not met → send
   the same agent back. An agent that wrote files has its entry in `handover.md`. Show the developer
   what is under "Seen" when you report the phase, and ask about what needs a decision; the answer
   goes into `log.md`.
   **`CAN'T START`** → what is missing goes back to the phase that owns it, or to the developer. Never fill
   it in yourself, and never tell the agent to go on without it.
4. Update `doc/flows/README.md` and tell the developer in two or three sentences what the
   phase gave.
5. **At the end** report: what was made; requirements, tests, and how many passed; the rounds
   of repair in Test and of Review; the commit of the clean final build and what it doesn't prove; the dangerous decisions that were confirmed; the suggestions not
   taken; every ADR amendment made; the totals of `process-log.md`; "Quality" of `final-build.md` and what was learned (`phases/final-build.md`); the link of the PR, ready to be merged by the developer.

**The developer is stopped only for**: questions of the planner that are theirs to decide; the
approval of the plan and the tests together; the report of the review, when something in it is to be
decided; a dangerous decision; a limit of four rounds; and the merge. Between these go from phase to phase
without asking "shall I go on?".

**The gate.** Before each phase from 2 on, and before the part is called done, run

`python3 .claude/skills/flow-database/check_flow.py doc/flows/<part>/database --before "<verify | plan
tests | build | test | review | final build | done>"`

It reads the record and the code: the statuses, a question still waiting, a requirement without a
test, a planned test that isn't in the code, a finding still open. It fails → the phase doesn't start: what
it names goes back to the agent whose work it is. Never correct the record only to pass it. It sees
what is written, not whether it is true: "Ends when" of the phase is still yours to check.

**One session from the first phase to the last.** The approval of the plan and the tests starts Build
at once; never ask the developer to open another session. Before the first start of Build, write
everything that was settled in the conversation into the record: from there on the record is the only
source, also for you. A session that was interrupted goes on from the record with
`/run-flow-database <part>`. Another feature is better started in a new session.

**The last look at the whole.** From the second round the checkers look only at what changed. So
before the developer approves the plan, and before their go on the code, one **full** round is
run by new agents when a fix since the last full round changed a table (a column, a type, a
constraint, an index) or what a function takes, returns or refuses. Say why in one line, and run it without
asking. What it finds is fixed and checked as in any later
round.

**BLOCKED**: an agent can't ask the developer, so it stops and returns `BLOCKED`, each question
with what it found and its proposal. The main agent takes them to the developer and sends the
answers to the same agent, as many rounds as it takes. It doesn't answer for the developer, also when the answer looks obvious, and it shows
every question in full. A developer's answer is written into `log.md`, and as a dated amendment
of the ADR that owns it: by the planner in Plan and Fix, **in every other phase by the main agent**,
because those agents may not change an ADR. It goes into the next commit.

### The branch and the PR

One feature is one branch and one PR (ADR-0014, amendment 2027-01-01). In it is everything of the
feature: the record with the plans, the migrations, the code, the tests, the ADR amendments.

**Starting a feature is the developer's permission** for what is listed here, on that branch only.
Only the main agent does it; every other agent uses git only to read.

1. **Start** (a feature whose branch exists goes on there, also with its own uncommitted files):
   `git status` must be clean. Work that isn't committed → stop and ask the developer
   what to do with it: it would end up in the feature's PR. Then `git fetch`, and the branch from
   `origin/main`: `feat/<PART>-<short explanation>`, the feature in capitals
   (`feat/CASHIER-database-tables`). It stays on this computer until the first commit. A later
   improvement gets its own branch and PR.
2. **Commit only when something is finished**, never after each round:

   | When | In the commit | Example |
   |---|---|---|
   | the plan is verified and the tests are approved: all that Build needs is there. Again if they are changed and approved later | the record, the ADR amendments, what the reading skills saved | `docs(cashier): approve the plan and 42 planned tests` |
   | the first build, and every repair after the tests were committed: its checks are clean, you compared it (`phases/build.md`), and after a repair all tests pass | the code, the tests it needed, and the record as it is then | `feat(cashier): add the cashiers table and its queries`; `fix(cashier): refuse a taken PIN of an inactive cashier` |
   | the tests are finished: all pass. Again when the review had some corrected and all pass | the tests, the code repaired for them, and the record | `test(cashier): prove limits, unique PIN and paging (42 tests)` |
   | the final build is clean | the record | `docs(cashier): final build clean, feature finished` |

   **The message says what and why**: the first line as in ADR-0014, and under it what was made or
   changed, why (`review round 1: B1, S2`, `test T12 failed: …`), and the requirements it
   serves. Somebody who reads only the messages knows the feature's history.
   Name each file to add, never `git add -A` or `.`; look at `git diff --cached --stat` before it.
   Never a password, a key, a database file or customer data. **Nothing of the code stays behind**: after staging, `git
   status --short` shows no other change under `crates/` or in `Cargo.*`. The hook checks the folder, not
   the commit, so something left out would make its "clean" untrue. That is why a repair waits for
   the tests to pass. What the reading skills saved (`doc/fiscalization-serbia/`,
   `doc/competitors/`, `doc/screens/`, `doc/decisions/`) goes into the next commit with the record.
   The hook runs `scripts/check.sh` before each commit. It refuses → what it found is fixed by the agent
   whose work it is; never `--no-verify`.
   **Before an agent starts, take a snapshot**: `python3 .claude/skills/flow-database/check_scope.py
   save <scratchpad>/<part>-before`. After it, `check_scope.py compare <scratchpad>/<part>-before`
   lists exactly what that agent changed; the earlier content of the uncommitted files is in that folder. The developer stops the feature before a commit → ask whether to
   commit what is there, so that it isn't only on this computer.
3. **Push** after each commit, to that branch.
4. **The PR** is opened as a draft after the commit of the first build, not before: title `feat(cashier): …`, and in it what
   was built, the links to the record, and what is still open. Ready only when the
   final build is clean. `gh` isn't there → give the developer the link that opens it
   (`https://github.com/<owner>/<repo>/compare/main...<branch>?expand=1`) with the title and the
   text, and tell them to open it as a draft; when the final build is clean, ask them to press
   "Ready for review" there.
5. **Never**: commit or push to `main`, merge, force-push, rebase, reset, delete a branch, or touch
   another branch. The developer merges. `main` moved on and conflicts → tell them.
6. Nothing is built on GitHub for now: every check runs here, before the commit.

### A stronger model when the builder is stuck

Two repairs of the **same** test or finding failed → the next `flow-database-build` for it is
started with the model Fable (`model: fable`), in place of Opus. Another test that fails because of a
repair is a new problem, and its own count starts on Opus. Everything else in the flow runs on Opus. The limit of four rounds stays, whatever the model.

### A dangerous decision is confirmed twice

The developer may have missed or misread something. What is dangerous, and its marks: `rules.md`,
section 6.

It holds in every phase: an answer to a planning question, a finding the developer wants to
keep, a request of their own, an approval with such a finding still open. Each time:

1. **Don't write the decision yet.** Explain in plain words, without "see C2":
   - what they decided, and what is wrong with it;
   - what will happen: to whom, when, how bad, with an example from the shop ("with 300 000
     receipts the search takes 4 seconds, and the customer waits");
   - whether it can be corrected later, and at what price;
   - what you propose instead.
2. Ask: **"Do you still want to keep it?"** One such decision per question, never several under
   one yes.
3. Only a clear yes to that question confirms it. "OK, go on", silence, or the number missing
   from a list of fixes doesn't.
4. Confirmed → write it into `log.md` with the date, the mark, the consequence that was explained and
   the developer's reason. It isn't asked again, unless a new fact makes the consequence worse,
   but the approval of the plan and the end report list every one of them.

Everything else the developer decides once. A warning on every small thing would be clicked
away, and then also the one that matters.

## 2. Improving a finished part

The same phases, on the same folder, with the planner's task `improve`; the new wish is added to
`request.md` with its date, never in place of an older one. Plan changes only the
requirements the improvement touches and adds new numbers after the last one. A change of a
table is a new migration, never an edit of a released one (`rules.md`, section 5).

The developer only wants the plan looked at again ("go over the cashiers once more") → the task
`review`. `NO CHANGES` → tell the developer what was checked, and nothing else starts.

## Why a new agent for each phase?

An agent that wrote the code reads it as it meant it. One that has only the plan and the
result sees what is there. It also proves the record: if the next agent can't work from the
files, nobody can a year from now.
