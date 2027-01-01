---
name: flow-database
description: Use when the database side of an ECRS part is to be built or improved - "let's build the cashiers", "run the database flow for cashiers", "start the next part", "improve what we did for units" - or when a stopped part is continued. One main agent leads the part (its tables, migrations and the Rust functions that read and write them) through eight phases - plan, verify the plan, fix the plan, plan the tests, build, review, test, each by a separate agent, and the final build - and keeps the record of every phase in doc/flows/. Not for the functions in `core/`, the messages or the screens.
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
| 5. Build | `flow-database-build`, task `build` or `fix` | Sonnet | `phases/build.md` |
| 6. Review the code | `flow-database-review-prepare` | Sonnet | `phases/review.md` |
| | then `flow-database-review-code`, `flow-database-review-plan` and `flow-database-review-style`, in parallel | Opus | `phases/review.md` |
| 7. Test | `flow-database-test`, task `write` or `fix` | Opus | `phases/test.md` |
| | then `flow-database-review-code`, task `tests`, and `flow-database-review-tests`, in parallel | Opus | `phases/test.md` |
| 8. Final build | the main agent itself | | `phases/final-build.md` |

Phases 2 and 3 repeat until the developer gives the final go on the plan. Then the tests are
planned. What the developer asks for there and the plan doesn't cover goes back to phase 1, and
1 to 4 repeat until the developer confirms the tests with nothing left to change in the plan.
Only then does Build start. Build and Review repeat in the same
way, and Test starts after the developer's go on the code. The final build is last: whatever has to
be repaired there goes through review and tests again, and ends with a new final build.

## 1. The record

`doc/flows/<part>/database/`. A **part** is one feature, and its name is the feature's name: one
or two English words, singular, as its prefix in `esir-api` (`cashier`). **A name is unique in
the whole project** and isn't changed or reused, because the folder is the feature's history.

| File | Written by | Holds |
|---|---|---|
| `request.md` | the main agent | everything the developer asked for, from the first wish on, in their words, with dates |
| `log.md` | each agent its suggestions, the main agent the decisions | what was suggested, what the developer decided, and why |
| `plan.md` | Plan, then Fix | what must be true, as numbered requirements, what will be built, and what each fix changed |
| `verify-plan.md` | Verify; the decisions by the main agent | what is good, critical (`C1`) and suggested (`S1`) in the plan, and what the developer decided about each |
| `plan-tests.md` | Plan the tests | every test in words (`T1`), before anything is built |
| `build.md` | Build | what exists now, and how to use it |
| `build-log.md` | Build | what each build and fix made and changed, and why |
| `review.md` | the main agent, from what the three reviewers return | whether each requirement is met, what must be fixed (`B1`), is suggested (`S1`) or nice to have (`N1`), and what the developer decided about each |
| `tests.md` | Test, then the main agent | the result of every planned test, what the review of the tests found (`F1`), and what the developer decided |
| `process-log.md` | the script `process_log.py`, run by the main agent | how long each agent run took, its model calls and tokens, its round and result, with totals |
| `final-build.md` | the main agent | the result of the last build and of all tests in the version for the shops, with its commit, and what failed there (`E1`) |

- **`request.md`, `log.md` and `build-log.md` are history**: only added to, never rewritten. The
  other files describe the present state. None is a transcript: they keep what came out of the
  conversation, not the conversation.
- **`request.md`**: the developer's words, one entry per request, the oldest first. A later
  request never replaces an earlier one; it says which it changes.

```
# <part>: requests
## 1. First request, <date>
<word for word>
## 2. <Change of 1 | Addition>, <date>, during <phase, round>
<word for word>
```

- **`log.md`**: one entry for every suggestion, question and choice that the developer could
  have decided otherwise. Findings of a verification or review keep their text in the report;
  the log has one entry per round with what was decided about them.

```
## L<n>, <date>, <phase, round>: <the subject in a few words>
Suggested: <exactly what, and why> (<which agent>)
Decided:   <waiting | the developer's words | taken by the agent, not asked: why>
Reason:    <why the developer decided so, or "not given">
Result:    <R-numbers, ADR> <replaces L<m>>
```

- **The agent writes its suggestion into the log before it returns it**, as `waiting`. The main
  agent writes the decision before it sends it on. So nothing is lost when a session ends.
- **A changed decision is a new entry** that says "replaces L4". In the old one only "replaced
  by L9" is added. The developer overturns something an agent suggested and doesn't say why →
  ask once for the reason; "not given" is an answer too.
- **Before suggesting or changing anything, an agent reads the log.** What was refused isn't
  suggested again, and what the developer decided isn't turned back, unless there is a fact the
  entry doesn't know: then it is a question that names the entry.
- **Requirement numbers** (`R1`, `R2`…) are never reused or renumbered. A dropped one stays,
  marked as dropped. Each carries its state, so that the plan shows what is built and what isn't
  (`phases/plan.md`, "The state of a requirement").
- `doc/flows/README.md` lists the parts, their order, the phase each is in, and questions
  waiting for a part's plan. The main agent keeps it.

## 2. The main agent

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
   | nothing | the name they typed fits the rules (section 1) → use it, without asking again; otherwise propose one, and go on after their yes |
   | the same or a similar feature has a folder | **stop and ask**: "`cashier` already exists: <its phase, what is built, date of the last request>. Do we update it, or is this a new feature?" |
   | the developer already said it plainly ("continue the cashiers", "change `cashier`") | say in one line which feature and its state, and go on |

   **Update** → the wish is added to its `request.md`: a stopped part goes on from its phase, a
   finished one as in section 3. **New** → it needs another name; propose one that shows the
   difference. Never make a second folder for the same thing, and never start over in an
   existing one.
   Then the branch ("The branch and the PR", below).
   A new part → write the developer's words into `request.md`, its waiting questions from
   `README.md` into `log.md`, and start Plan.
2. Start each phase as a **new agent** of the table above, with its model, one after the
   other; only phase 8 you run yourself. One part at a time in the whole project: migrations are numbered in one row, and two
   parts built at once would take the same number. The agent's task holds only: the part, the
   phase, for `flow-database-plan` and `flow-database-build` its task, the path of its instructions, the path of the part's folder,
   and for Verify, Review and a fix the round, with the numbers to fix. Don't retell what an earlier agent
   said: the record must be enough.
   **Measure it**: each time an agent returns, also a continued one, run
   `python3 .claude/skills/flow-database/process_log.py add doc/flows/<part>/database --phase
   <phase> --round <n> --agent <the agent's id> --result "<15 questions | 2 critical, 3 suggestions |
   41 of 42 tests pass>"`. The phase is `plan`, `verify`, `fix plan`, `plan tests`, `build`,
   `review`, `test` or `final build`; a repair counts to the phase that asked for it, and a round
   is one pass of that phase's loop. The agents its skills started are added by the script. A skill you run
   yourself is added too. Never write or estimate a number by hand. Run `process_log.py start
   <folder>` when the feature starts and in every new session that continues it.
3. After each phase, check that its file exists and its "Ends when" is met. Not met → send
   the same agent back.
4. Update `doc/flows/README.md` and tell the developer in two or three sentences what the
   phase gave.
5. **At the end** report: what was made; requirements, tests, and how many passed; the rounds
   between Build and Review; the commit of the clean final build and what it doesn't prove; the dangerous decisions that were confirmed; the suggestions not
   taken; every ADR amendment made; the totals of `process-log.md`; the link of the PR, ready to be merged by the developer.

**A new session for each feature**, and for nothing else: every step sends the whole conversation
again, and the record is enough to go on from. Long after a phase → propose to the developer to
continue in a new session.

**BLOCKED**: an agent can't ask the developer, so it stops and returns `BLOCKED`, each question
with what it found and its proposal. The main agent takes them to the developer and sends the
answers to the same agent, as many rounds as it takes. It doesn't answer for the developer, also when the answer looks obvious, and it shows
every question in full. A developer's answer is written into `log.md`, and as a dated amendment
of the ADR that owns it.

### The branch and the PR

One feature is one branch and one PR (ADR-0014, amendment 2027-01-01). In it is everything of the
feature: the record with the plans, the migrations, the code, the tests, the ADR amendments.

**Starting a feature is the developer's permission** for what is listed here, on that branch only.
Only the main agent does it; every other agent uses git only to read.

1. **Start**: `git status` must be clean. Work that isn't committed → stop and ask the developer
   what to do with it: it would end up in the feature's PR. Then `git fetch`, and the branch from
   `origin/main`: `feat/<PART>-<short explanation>`, the feature in capitals
   (`feat/CASHIER-database-tables`). It stays on this computer until the first commit. A later
   improvement gets its own branch and PR.
2. **Commit only when something is finished**, never after each round:

   | When | In the commit | Example |
   |---|---|---|
   | the plan is verified and the tests are approved: all that Build needs is there. Again if they are changed and approved later | the record, the ADR amendments, what the reading skills saved | `docs(cashier): approve the plan and 42 planned tests` |
   | **each** finished build, the first and every repair: its checks are clean and you compared it (`phases/build.md`) | the code, and the record as it is then | `feat(cashier): add the cashiers table and its queries`; `fix(cashier): refuse a taken PIN of an inactive cashier` |
   | the tests are finished: settled with the reviewers and all pass. Not after each of their rounds | the tests and the record | `test(cashier): prove limits, unique PIN and paging (42 tests)` |
   | the final build is clean | the record | `docs(cashier): final build clean, feature finished` |

   **The message says what and why**: the first line as in ADR-0014, and under it what was made or
   changed, why (`review round 1: B1, S2`, `test T12 failed: …`), and the requirements it
   serves. Somebody who reads only the messages knows the feature's history.
   Name each file to add, never `git add -A` or `.`; look at `git diff --cached --stat` before it.
   Never a password, a key, a database file or customer data. Tests that aren't finished stay out
   of a build's commit. What the reading skills saved (`doc/fiscalization-serbia/`,
   `doc/competitors/`, `doc/screens/`, `doc/decisions/`) goes into the next commit with the record.
   The hook runs `scripts/check.sh` before each commit. It refuses → what it found is fixed by the agent
   whose work it is; never `--no-verify`.
   **Between two commits, take a snapshot**: before an agent starts, save `git status --short` and a
   copy of every uncommitted file to `<scratchpad>/<part>-before/`, emptied first. Comparing with it shows exactly
   what that agent changed. The developer stops the feature before a commit → ask whether to
   commit what is there, so that it isn't only on this computer.
3. **Push** after each commit, to that branch.
4. **The PR** is opened as a draft after the commit of the first build, not before: title `feat(cashier): …`, and in it what
   was built, the links to the record, and what is still open. Ready only when the
   final build is clean. `gh` isn't there → give the developer the link that opens it
   (`https://github.com/<owner>/<repo>/compare/main...<branch>?expand=1`) with the title and the
   text.
5. **Never**: commit or push to `main`, merge, force-push, rebase, reset, delete a branch, or touch
   another branch. The developer merges. `main` moved on and conflicts → tell them.
6. Nothing is built on GitHub for now: every check runs here, before the commit.

### What every agent reads

Every agent of every phase knows the request, the log, the plan, the existing code, our
decisions, the screens, the law and the competitors. How it gets to each:

| Source | How |
|---|---|
| `request.md`, `log.md`, `plan.md`, the other files of the record | reads them itself, in the order its phase gives |
| the code and migrations, when they exist | reads them itself |
| our decisions | **found only by running the `adr-docs` skill**, with the part and what it works on (Verify in a full round with `fresh`). Then it opens the few sections that decide something for it; Build, Review and Test open those in the plan's "ADRs" |
| our screens | **only by running the `screen-docs` skill**, with the part and what it works on |
| the law and the PURS documents | **only by running the `fiscal-docs` skill**, with the question |
| competitors | **only by running the `competitor-docs` skill**, with the part and the question |

- **No agent of this flow, nor the main agent, opens the canvas, `doc/screens/`, `doc/decisions/`,
  `doc/fiscalization-serbia/` or `doc/competitors/`**, not even a saved answer. Those documents are long and would fill the
  context with what the part doesn't need; their agents read them and return only the answer,
  with its source. They also keep answers, so asking again costs little.
- **The agent runs the four skills itself**, with the Skill tool, as soon as it has the
  questions: one run about our decisions, one about the screens, one with all about the law, one with all about the
  competitors. Each runs in its own context
  and returns only the digested answer. Questions about the law and the
  competitors go into `log.md` with their answers and sources; of decisions and screens only
  what led to a question, since their answers are saved by themselves.
- The Skill tool is not available, or the run fails → return the questions as `BLOCKED`, under
  DECISIONS, SCREENS, LAW and COMPETITOR, and the main agent runs them. Never answer them yourself instead.
- A question says what the part does and why it matters, not only its name: "how long must
  receipts stay on the device; we plan to delete older ones yearly".
- Plan, and Verify in a full round, always ask all four, Plan the tests always about the screens. The others use the plan's "Law" section, and ask when
  something touches the law and the plan doesn't say it. `flow-database-review-code` and
  `flow-database-review-style` ask nothing: they look only at the code.

### Existing tests are not changed

A test that exists says what the application promised. **Existing** means that it is on `main`
(`git show origin/main:<file>`). A test written on this feature's branch isn't yet: it is corrected
freely, as long as it does what its approved description says. In every phase, for every agent:

| Test | Rule |
|---|---|
| new, for this part | may be added, as the approved `plan-tests.md` says |
| existing, of **another part** | **never changed**, removed or ignored in this flow |
| existing, of **this part** | changed or removed only when the developer confirmed **that test** |

- **A test of another part fails** → the new code broke something that worked: a finding, and the
  new code is corrected. The code can't be right without it → `BLOCKED`. If the developer wants
  the old behaviour changed, that is a request for the other part, in its own flow.
- **A test of this part has to change** → the agent returns: the test, what it checks now, what
  it would check, why, and what would no longer be protected. The main agent asks about each test
  by itself. The yes goes into `log.md` with the test's name.
- A general "go" or "fix it" is not a confirmation for a test.

### A dangerous decision is confirmed twice

The developer may have missed or misread something. A decision is **dangerous** when it would:

| Mark | The decision |
|---|---|
| `LAW` | breaks a rule for cash registers (ESIR, L-PFR, TaxCore, PURS, the law), by an answer of `fiscal-docs` |
| `SPEED` | makes a frequent action (a sale, a search, a login) noticeably slow on a weak till, now or at the ceiling of `doc/DATABASE.md`, by a measurement or a query plan |
| `FUNCTION` | makes a main function fail or work only in part: selling, fiscalizing, refunding, logging in, syncing, keeping data |

It holds in every phase: an answer to a planning question, a finding the developer wants to
keep, a request of their own, a final go with such a finding still open. Each time:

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
   but the final go and the end report list every one of them.

Everything else the developer decides once. A warning on every small thing would be clicked
away, and then also the one that matters.

## 3. Improving a finished part

The same phases, on the same folder, with the planner's task `improve`; the new wish is added to
`request.md` with its date, never in place of an older one. Plan changes only the
requirements the improvement touches and adds new numbers after the last one. A change of a
table is a new migration, never an edit of a released one.

The developer only wants the plan looked at again ("go over the cashiers once more") → the task
`review`. `NO CHANGES` → tell the developer what was checked, and nothing else starts.

## Why a new agent for each phase?

An agent that wrote the code reads it as it meant it. One that has only the plan and the
result sees what is there. It also proves the record: if the next agent can't work from the
files, nobody can a year from now.
