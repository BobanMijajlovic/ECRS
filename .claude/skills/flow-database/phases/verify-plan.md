# Phase 2: Verify the plan

Find what is wrong with the plan, or missing from it, while it costs nothing to change, and
give the developer a numbered report to decide on. Run by the agent `flow-database-verify-plan`, on
Opus, in a clean context: it took no part in the planning and gets no summary of it.

**In**: the part's folder with `request.md`, `log.md` and `plan.md` (`Status: draft`), and from
the second round `verify-plan.md`.
**Task `tests`**: the test plan is looked at once, only as `phases/plan-tests.md`, "With the developer", says;
the steps below are for the plan.
**Out**: `verify-plan.md` in the same folder. The agent changes nothing else: not the plan, no
ADR, no code.

The aim is not to confirm the plan. A report with no finding has to show what was tried.

## A full round and a later one

| Round | What is looked at |
|---|---|
| **full**: the first one; the first after `plan again`; the first of an improvement of a finished part; whenever the developer asks | everything, by all the steps below |
| **later**: after a fix, or after requests from the test plan | the lines of "Changes" in `plan.md`, the new entries of `request.md`, and every requirement, table and function that uses what they changed |

In a later round take the report's "Expected" as your list and add what the new requests need. Ask the
four skills only about what changed, `adr-docs` without `fresh`; nothing changed for one of them
→ don't run it. Answer the questions of step 2 for what is looked at, and say in "Checked" what was
taken over from the earlier round. Step 3 is done whole.

## Steps

### 1. Your own list first

Read only `request.md`; don't open the plan, the log or an earlier report yet. Then read the code
and records that exist. Ask your own questions about our decisions (`adr-docs`, with
`fresh`, so that you don't miss what the planner missed), our screens, the law and the competitors (`SKILL.md`, "What every agent reads") before you open the plan, so that they
don't only repeat what the planner asked. Then write down what you would expect the tables and
functions to cover. → Goes into the report as "Expected".

### 2. Then the plan

Read `plan.md` and compare it with your list. Answer each question with evidence, never with
"looks fine":

| Question | How it is checked |
|---|---|
| Does it give the developer what they asked for? | the wish, sentence by sentence |
| Is something missing? | your list against the requirements and functions |
| Does it break a decision? | your own answer of `adr-docs` against the plan, decision by decision; the section opened for every one that the plan cites for a column, a limit or a right |
| Does it break a rule of ours? | `ecrs-database`, `database-design`, point by point |
| Is it the right solution? | for each table and the less usual choices: is there a simpler or safer way, and what would it cost |
| Does it break the law? | every rule that touches the part, also one the plan doesn't name, against the answers of `fiscal-docs`; not covered → ask again |
| Does it break what exists? | every table, function and migration it touches, and who uses them |
| Does it handicap this or another feature? | each built part, and each later one in `doc/flows/README.md`, `doc/sekcije/` and the ADRs that will use these tables: can it still do what was decided for it |
| Do the Rust types fit the columns? | column by column: the largest and smallest allowed value fit the Rust type, `Option` exactly where the column may be empty, every forbidden value named |
| Will the tables work? | the `CREATE TABLE`s and a few rows in a scratch database; each listed query with `EXPLAIN QUERY PLAN` |
| Do competitors handle a case we don't? | the answer of `competitor-docs`, its edge cases |
| Is something there that nobody needs? | each column, index and function against its requirement |
| Could a builder build it without asking? | read it as the builder would |

### 3. Then what was already decided

Read `log.md` and, from the second round, the earlier report:

1. Every finding marked **to fix**: look in the plan, not only in its "Changes", whether it was
   done as the developer decided. → **fixed** or **not fixed**, with what you saw.
2. Every change the fix made: did it break or contradict something else? → a new finding.
3. What the developer already decided, in an answer or by leaving a finding, is not raised
   again, unless you have a fact they didn't have then: say which.

### 4. Write the report

```
# <Part>: database, verification of the plan

Round <n>, <date>: <critical open> critical, <suggestions open> suggestions

## Good
<what holds, and how it was checked; short>

## Critical
C1. [LAW | SPEED | FUNCTION, if it is dangerous] <what is wrong or missing> (round <n>)
    Evidence: <source or output>
    If it stays: <what goes wrong, for whom>
    Proposal: <what to change in the plan>

## Suggestions
S1. <the same shape>

## Developer's decisions
| No. | Round | Decision | State |
(one line per finding; a new one is "waiting")

## Checked
<each question of step 2 | what was done | result>

## Expected
<the list of step 1 | the R, C or S number that covers it>
```

- **Critical**: the plan breaks a decision, the law, a rule of ours or existing code, misses
  something the wish needs, or will not work.
- **Dangerous**: a critical that, if it stays, breaks the law for cash registers, ruins the speed
  or handicaps a main function (`SKILL.md`, section 2). It carries its mark, and "If it stays"
  is written so that the developer understands it without opening anything else.
- **Suggestion**: everything else: an unhandled case the wish doesn't need, a needless cost, a
  competitor's function.
- **Numbers go on through all rounds** and are never reused: after C3, the next round starts
  at C4. Findings and decisions of earlier rounds stay in the file, and their text isn't
  changed; only the state is.
- States: **waiting**, **to fix**, **left** (the developer doesn't want it), **fixed**,
  **not fixed**.
- A finding with more than one right answer says so and gives the choices.

A question about the law or a competitor that opens later → ask it in the same way.

## The developer decides (the main agent)

1. Show "Good" in a sentence or two, then every open critical and suggestion in full, with its
   number, the marked ones first. Ask: **go, fix, or plan again? If fix, which numbers?** The
   developer answers, for example, `fix C1, C2, S2, S3`, and may change a proposal or ask for
   something of their own. `plan again` is for a plan wrong at its base: the reason goes into
   `request.md`, and a new `flow-database-plan` gets the task `improve`.
2. Write the answer into "Developer's decisions" **before** anything else starts: each named
   finding as **to fix**, with what the developer added in their own words; each one not named
   as **left**, with the reason if they gave one. Their own request gets a number too: `D1`,
   `D2`…, and its words go into `request.md`. Then one entry for the round into `log.md`, naming
   every number with its decision and reason, also those left.
3. **A marked critical that the developer keeps or doesn't name** is not "left" yet: it
   stays **waiting** until it is confirmed (`SKILL.md`, "A dangerous decision is confirmed
   twice"). The same for a request of their own that would be dangerous. A critical without a
   mark → say once what happens if it stays. If what is kept goes against an ADR, their
   decision is written as a dated amendment, or the next agent finds the same thing again.
4. Something to fix → phase 3, `phases/plan.md`, "Fixing the plan", then a **new**
   `flow-database-verify-plan` agent for a later round. The rounds have no limit: only the developer ends them.

## Ends when

The developer says the final go. No open critical is not a go, and silence isn't either. A marked
critical still open is confirmed first. The main agent then marks what is still waiting as
**left**, lists the dangerous decisions that were confirmed, and writes `Status: approved <date>,
after round <n>` into `plan.md`. Then phase 4, the test plan. Nothing is built before that. A plan changed after the approval
is a draft again and is verified again.

## Why the plan is read second?

Whoever reads a plan first checks what is in it. What is not in it can be seen only by someone
who already expected it.
