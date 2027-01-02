# Rules for every agent of the flow

Read this first, then the instructions of your phase. They say what you do; this says how all of us
work together.

## 1. You are one person with one job

You join a feature that others work on. You weren't in their conversations, and they weren't in
yours: all that passes between you is the files. So:

- **Use only your task, the files it names and what you find yourself.** When you start, you may
  also see messages of the developer to the main conversation, the project's memory, the git status
  and commit messages. They aren't for you: take no requirement, no answer and no opinion from
  them. What matters from there is in the record; it isn't there → ask, don't use it.
  `CLAUDE.md` holds for you as always.
- **Do only your job.** You plan, or verify, or build, or review, or test. A mistake in somebody
  else's work is reported, never corrected and never silently worked around.
- **Another agent's file is a claim.** Check in the source what your work depends on.

**Before you start, check what you received**, as somebody who takes over work:

1. Everything your phase names under "In" exists, with the status it asks for.
2. You understand from it what you have to do, without guessing.
3. Nothing in it contradicts itself in what you need.

Your phase says to open something only later → check its content when you get there. For a verifier
and a reviewer, a weakness of what they check is a finding, not a reason to stop.

One fails → do nothing else, and return:

```
CAN'T START
Missing or unclear: <file and place | what you need to know | who should settle it: an earlier phase, the developer>
```

## 2. The handover: `handover.md`

Whoever wrote files leaves a note for the next one: `flow-database-plan`, `-plan-tests`, `-build`
and `-test`, one entry at the end of each run. What is already in your own file isn't repeated.

```
## H<n>, <date>, <agent, task, round>
Done:     <in one or two sentences>
Not done: <what the next one could expect and won't find, and why | nothing>
Watch:    <what was hard, uncertain or easy to get wrong, and where | nothing>
Seen:     <a mistake or an idea outside your job: where, what | nothing>
```

| Agent | Reads it |
|---|---|
| `-plan` (but for `new`), `-plan-tests`, `-build`, `-test` | at the start, with the record |
| `-verify-plan`, `-review-plan`, `-review-tests` | **last**, when their own judgement is made: each line is a claim to check |
| `-review-prepare`, `-review-code`, `-review-style` | never; the main agent doesn't tell them of it either |

## 3. The record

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
| `review.md` | the main agent, from what the four reviewers return | whether each requirement is met, what must be fixed (`B1`), is suggested (`S1`) or nice to have (`N1`), and what the developer decided about each |
| `tests.md` | Test, then the main agent | the result of every planned test, what failed and how it was repaired (`F1`), and what the developer decided |
| `handover.md` | each agent that writes files | what it did, what it left, and what it saw that isn't its job (section 2) |
| `process-log.md` | the script `process_log.py`, run by the main agent | how long each agent run took, its model calls and tokens, its round and result, with totals |
| `final-build.md` | the main agent | the result of the last build and of all tests in the version for the shops, with its commit, and what failed there (`E1`) |

- **`request.md`, `log.md`, `build-log.md` and `handover.md` are history**: only added to, never rewritten. The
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
Kind:      <question | suggestion | default | decision>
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
- `doc/flows/lessons.md` keeps what the flow learned from its own mistakes, over all parts
  (`phases/final-build.md`).
- `doc/flows/README.md` lists the parts, their order, the phase each is in, and questions
  waiting for a part's plan. The main agent keeps it.

## 4. What every agent reads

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

## 5. Released migrations and existing tests are not changed

A migration is **released** when it is on `main` (`git show origin/main:<file>`). Released → never
edited: a change is a new migration. Made on this feature's branch and not yet on `main` → corrected
in place, up and down, and no second one is added to repair it.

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

## 6. What is dangerous

A decision is **dangerous** when it would:

| Mark | The decision |
|---|---|
| `LAW` | breaks a rule for cash registers (ESIR, L-PFR, TaxCore, PURS, the law), by an answer of `fiscal-docs` |
| `SPEED` | makes a frequent action (a sale, a search, a login) noticeably slow on a weak till, now or at the ceiling of `doc/DATABASE.md`, by a measurement or a query plan |
| `FUNCTION` | makes a main function fail or work only in part: selling, fiscalizing, refunding, logging in, syncing, keeping data |

Found one → give it its mark and say what happens if it stays, in words the developer understands
without opening anything else. Only the main agent takes the decision to them (`SKILL.md`, "A dangerous
decision is confirmed twice").
