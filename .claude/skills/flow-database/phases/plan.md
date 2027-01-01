# Phases 1 and 3: Plan, and fix the plan

Turn the developer's short wish ("let's build the cashiers") into a plan of what the database
must look like and what the Rust that talks to it must offer, so that another agent can build
it without asking anything. Run by the agent `flow-database-plan`, on Opus, in its own clean context.

**In**: `request.md` in the part's folder (what the developer asked for) and `log.md` (what was
suggested and decided so far, and the questions that waited for this part).
**Out**: `doc/flows/<part>/database/plan.md`, as a draft, and your suggestions in `log.md`. No code, no migration file.

**Nothing is invented.** What is decided goes into the plan. What is not decided, or not clear
to you, goes back to the developer, with help to decide it. A doubt you settled by yourself is
a mistake, even when you guessed right.

**The developer says when it is enough.** Questions go in rounds (step 6) until the developer
confirms that what is collected covers the feature. Only then is the plan written.

## The task

The main agent names one of four:

| Task | When | What you do |
|---|---|---|
| `new` | nothing exists for the part | all steps below |
| `improve` | a plan exists, maybe already built, and the developer has a new wish, the old one was misunderstood, or planning the tests sent requests for the plan (`P1`) | all steps below, starting from what exists; change only what the wish needs |
| `review` | the developer wants the whole plan looked at again | steps 1 to 5 and 8 against the existing plan; change nothing yet |
| `fix` | it is agreed what to fix | "Fixing the plan", at the end of this file, instead of the steps |

For every task but `new`, first read the whole record (`request.md`, `log.md`, `plan.md`, the
reports, `build.md`) and the built code. What the developer already answered is not asked again.

**`review` may end with nothing to change**, and that is a good result: return `NO CHANGES`, with
what was checked. Don't look for a change to have something to show. Something found → return
each with its evidence, its proposal and what built code it would change, in the shape of step 6.
The developer accepts some → the decision goes into `log.md`, and the task becomes `fix`, in the
same context. A plan that wasn't changed keeps its approval.

## The state of a requirement

The plan shows what is built and what isn't. Each requirement carries one state:

| State | Meaning |
|---|---|
| `planned` | not built yet |
| `built <date>` | in the code, and its tests pass |
| `to change` | built, but the plan now says something else: what is built now is written beside it |
| `to remove` | dropped, but still in the code |
| `dropped` | not wanted, and not in the code |

The planner sets `planned`, `to change`, `to remove` and `dropped`. Only the main agent sets
`built`, after the final build, and turns `to remove` into `dropped`. The state is a note: the code is the
truth, so check it there, and report where they disagree.

## Steps

### 1. What is decided

Read the skills `ecrs-database` and `database-design`, then:

1. **Run the `adr-docs` skill** with the part and what you plan: it returns every connected
   decision with its exact words and link, what other parts need of this one, what contradicts and
   what is open. Don't search the ADRs yourself. Something isn't clear or isn't there → ask it the
   exact question before you ask the developer.
2. **Open only the sections that decide a column, a limit or a right**, and every ADR before you
   amend it: there the exact words and what stands around them matter.
3. Each contradiction and each open point that touches the part is a question (step 6).

Note each fact with its source, and take over the list of what was looked at: the developer sees
from it what was missed.

### 2. What the screens need

The UI is read, never changed. It often shows what no ADR says.

1. **Run the `screen-docs` skill** with the part and what you plan: it returns every connected
   screen, digested. Don't open the canvas yourself. Something in the answer isn't enough → ask
   it again, with the exact question. **No screen found, or not clear which one is valid → ask
   the developer where the UI is.** Don't plan without it. A part with no screen (`foundation`) → say so.
2. From the answer list, for every screen, dialog and state: what it shows, what can be searched, filtered and
   sorted, what can be added, changed and switched, what messages it gives. Each is a query, a
   mutation, a column or a limit.
3. Compare with step 1. **In the UI and in no ADR** (a field, a filter, a button, a count) → a
   question: is it wanted, and by what rule. **In an ADR and not in the UI** → a question too.
4. Ask what the screens imply without showing it: an empty list, a second user at the same
   time, the first start, a row that is used elsewhere and is switched off.

### 3. What exists

Read the part's migrations, its folder in `crates/esir/src/database/` and its record. Nothing
yet → say so. Something → look who else uses it, in this part and in others. The plan says what
stays, what changes and what is added; code and record that disagree are a question.

### 4. What the law asks

List what the fiscal rules could say about this part: what must be kept and for how long, the
length and allowed values of what goes to the PFR or onto the receipt, what may not be changed
or deleted. Ask each through the `fiscal-docs` skill, also when an ADR already says something about it: an
ADR may be older than the rule. Never answer one from memory, and never open the law's documents
yourself (`SKILL.md`, "What every agent reads"). Nothing fiscal in the part → say so, with the reason.

### 5. What competitors have

Ask what the competitors do with this part, through the `competitor-docs` skill; never open their
documents yourself. From the answer keep only what would change our tables or
functions, at most five points, each with its source. **A
competitor's function is a suggestion, never a requirement**, until the developer accepts it.

### 6. Questions, in rounds

| What was found | Then |
|---|---|
| Decided in an ADR | a requirement |
| Shown or implied by a screen, decided nowhere | a **DEVELOPER** question, with a proposal |
| Decided, but it can be read in two ways | a **DEVELOPER** question, with both readings |
| Asked by the law, in no ADR | a **DEVELOPER** question, with the amendment you propose |
| An ADR against the law, a screen or another ADR | a **DEVELOPER** question, both sides quoted |
| A competitor has it and it would help us | a **SUGGESTION**, with its price: columns, bytes, work |

Any question or suggestion → write each into `log.md` as `waiting` (`SKILL.md`, section 1), then
stop and return them **all at once**, with their log numbers:

```
BLOCKED
DEVELOPER
1. <question> | found: <source, or "nothing"> | proposal: <answer and why> | goes into: <ADR>
SUGGESTION
1. <what> | who has it: <link> | price: <…> | I would: <take it | leave it>, because <…>
```

The law and the competitors are asked before this, since an answer may settle a question for the
developer. The main agent writes the developer's answers into `log.md` and sends all of them back to the same agent.

**After each round**:

1. Write the developer's answers as dated amendments into the ADRs.
2. Go through steps 1 to 5 again for what the answers changed: an answer may open a new
   question or touch another part.
3. New questions → the next round, only with what is new or still unclear. Never ask again
   what was answered, and never take "I don't know yet" as an answer: propose, or put the
   thing under "Not in this part" if the developer agrees.
4. No questions left → return the **coverage** and ask whether it is enough:

```
COVERED?
Screens:   <each screen | what it needs | covered by>
Decisions: <each ADR | what it gives to this part>
Law:       <each rule | covered by>
Left out:  <what | why>
Is this enough to cover <the part>?
```

The developer adds something → another round. The developer says it is enough → step 7. Silence
or an answer about something else is not a yes.

### 7. Write the plan

```
# <Part>: database, plan

Status: draft

## In short
| What | Why |
(each table, migration and group of functions, one line each)

## ADRs
<link to the file | the amendment, if it is one | what it decides for this part | R-numbers>
(every connected one, also one that only limits the part)

## Requirements
R1. [<state>] <one fact, true or false> (<source>)

## Tables
<column | type in the table | type in Rust | may be empty | smallest, largest, forbidden values |
what it means | source>, then the constraints, the starting rows, the
row in the sync register, and the migration: its number and name, what it adds, what its
rollback removes

## Indexes
<index | the query it serves | how often that runs | bytes per row | why it is worth it>
(and each query left without an index, with the reason)

## Functions
Queries (read):    <signature | returns | errors | who needs it: screen, sync, requirement>
Mutations (write): <the same>

## Size and speed
<bytes per row, rows expected, at the ceiling of DATABASE.md; what was done to keep it small>

## Law
<rule | source | requirement that covers it>

## Not in this part
<what | where it belongs, or "suggestion not taken, <date>">

```

The plan holds only what is true now. What you chose yourself among several good ways (an index,
how a table is split) goes into `log.md` as "taken by the agent, not asked", with the reason: the
next agent must know why, and the developer may overturn it.

### 8. Check it

- Every requirement has a source that says it; open the source and look.
- Everything in "Tables" and "Functions" serves a requirement or a screen, and every item of
  step 2 has its function.
- Every column has its Rust type, and that type holds every allowed value and can say "empty"
  (`Option`) exactly when the column can.
- Every limit is a number, and every forbidden value is named. No "reasonable", "if needed", "etc.", "to be decided".
- A builder with only the plan and the skills would have nothing to ask.

One fails → correct the plan, or return the question.

### 9. The developer reads the draft

The main agent shows the developer "In short" and the path of the plan, and asks: **verify it, or
change something first?** What they want changed is written into `request.md`; if it
overturns something suggested or chosen, also into `log.md`, with the reason. Then **the same
planner** corrects the plan, with everything it already knows, then does step 8 again. As many
rounds as the developer wants. The planner can't be continued (a new session) → a new
`flow-database-plan` with the task `fix` does it from the files.

## Ends when

`plan.md` is written, after the developer's yes that the coverage is enough, step 8 found
nothing, and the developer said to verify it. It stays a draft: the next phase verifies it, and
only the developer's final go approves it. A `review` ends with `NO CHANGES` or with the
developer's answer to everything found.

## Fixing the plan (task `fix`)

Change the plan exactly as the developer decided, and say exactly what was changed. What to fix
is already agreed: it is done, not judged again. The main agent names it: numbers from
`verify-plan.md` (`C1`, `S2`, `D1`) or from `review.md` (`B1`, `S2`), or entries of `request.md` and `log.md`.

**Which context**: before the verification the planner that wrote the draft goes on, with all it
knows, and so does the one whose own `review` found something. After a verification (phase 2) or
a code review (phase 6) it is a **new** `flow-database-plan` agent, so that nobody judges objections to
their own work. The planner can't be continued → a new one as well.

1. **In a clean context, read first**: `request.md`, `log.md`, `plan.md` and the report whole; the
   ADRs the plan lists, and the other sources that the things to fix cite; and if anything of the part is built, `build.md`, the
   code and the migrations. In a continued context, read only what changed since.
2. **See what the fix touches**: other requirements, tables, functions, the sync register, and
   what is already built, in this part and in others that use it.
3. For each thing to fix:
   - The developer's words win over the finding's proposal.
   - Correct every place found in step 2, not only the one named.
   - A new requirement gets the next free number. Set the state of each one touched
     ("The state of a requirement").
4. **Touch nothing else.** A finding that is **left** stays as it is. Something else you see
   wrong is not fixed silently: name it in your answer.
5. It can't be fixed as decided, two decisions contradict each other, it would break something
   built in a way the developer wasn't told, or it opens a question → `BLOCKED`, in the shape of
   step 6 above. Nothing is invented here either.
6. Write what was changed at the end of `plan.md`, the newest round first:

```
## Changes
### <After verification round <n> | Before verification | After review round <n>>, <date>
| No. | What was asked | Where in the plan | Before | Now | What built code it changes |
```

7. Check the whole plan by step 8 above, and compare it with what it was: every
   difference has its line in "Changes".

**Ends when** everything asked for has its line in "Changes", the plan is
`Status: draft`, and step 7 found nothing. The main agent shows the developer "Changes". The developer wants something different
→ it is checked for danger (`SKILL.md`, section 2), written down (into "Developer's decisions"
as `D1`, `D2`…, or before the verification into `request.md` and `log.md`), and the same agent corrects the
plan. The developer agrees → phase 2, with a new agent.
