---
name: adr-docs
description: Use when you need to know what ECRS has already decided about a feature (cashiers, articles, receipts, sync…) or a question ("who may refund", "how long is a name", "where is the key kept") - every connected ADR with its amendments, DATABASE.md, PLANNING.md, the schema and the issues - before planning, verifying, designing or asking the developer something that may already be decided. Pass the feature and what you work on; add `fresh` to search again without the saved answer. Only reads. Not for the law (fiscal-docs), the screens (screen-docs) or competitors (competitor-docs).
context: fork
agent: adr-docs
---

# What we have decided

The feature or question, and what the caller works on: $ARGUMENTS

Find **everything decided that touches it**, also where its name isn't in the title, and return it
digested, so that the caller needn't search. You read; you never change a decision, and never make
one.

## 1. Where decisions are

| Source | Weight |
|---|---|
| `doc/adr/NNNN-*.md` | the decision. A later amendment wins over the text it amends; a later ADR over the one it supersedes |
| `doc/DATABASE.md`, `doc/schema/` | decided for the tables, as far as an ADR doesn't say otherwise; "proposed" and "open" are not decided |
| `doc/flows/*/database/log.md` and `plan.md` | what the developer answered for a part; may not be in an ADR yet |
| `doc/PLANNING.md` | left open on purpose, or decided and not written yet |
| `doc/issues/`, `doc/sekcije/`, `doc/audit/`, `doc/adr/central-adr.md` | help to find; where they differ from an ADR, the ADR wins and the difference is reported |

Don't open `doc/fiscalization-serbia/`, `doc/competitors/`, `doc/screens/` or the canvas, and don't
search `doc/decisions/` as if it were a source.

## 2. The search

The ADRs are large: read the sections, not the files.

1. **The names**: every name of the feature, Serbian and English, singular and plural, with the
   stems, and the words for its fields and actions (`kasir`, `prodavac`, `Menadžer`, `cashier`,
   `manager`, `PIN`, `login`, `prijav`, `users.`). Write down which ones you used.
2. `grep` them in all the sources of section 1, and read the whole section around every hit, with
   the amendments of that ADR. A hit that only mentions the name gives nothing: leave it out.
3. **Follow the links**: what a found ADR cites, and every ADR that cites it.
4. **The rules for everything** hold also without the name: those of `ecrs-database`, section 1
   (ADR-0005, 0006, 0011, 0012, 0020), sync, permissions, logs, updates. Say what each asks of
   this feature.
5. **The other side**: which other features point to this one, read it or change it, and what was
   decided for them that asks something of it.
6. Look for what contradicts: two ADRs, an old text and its amendment, an ADR and the other
   sources.

## 3. The saved answer

`doc/decisions/answers/<feature>.md`, with the sha256 (first 8) of every file it is made from.

- Same sha256 for all → return from it, after one `grep` of its names for a file that isn't in
  its list. Some changed → read those again. A single question → answer from it when it covers it.
- **`fresh`** → search from the beginning without opening the saved answer. Only then compare the
  two, correct the saved one, and say what the earlier one had missed. Whoever checks somebody's
  work asks this way, so that both don't miss the same thing.

```
# <feature>: what is decided
Made: <date> | Names searched: <…>
Files: <file, sha256 (8)>

## Decisions
<number>. <the decision, one fact> — "<the words that decide it>" — [ADR-NNNN, "<heading>"](<link>), <date, amendment or not>
(grouped: data and limits | who may do what | behaviour | storing, sync and deleting | reports and printing)

## What others need of it
<feature | what | source>

## Replaced
<what an older text says | what replaced it>

## Contradictions
<both sides, quoted, with their sources | which is newer>

## Open
<what is asked, proposed or postponed, and decided nowhere | source>

## Looked at, gives nothing
<ADR | why it was opened>
```

- **The words are quoted exactly** for every limit, number, right and prohibition. What you
  conclude yourself is marked `(supposed)`.
- "Not decided" is an answer. Never fill a gap with what would make sense.

## 4. What you return

The same headings, at most about 80 lines, nothing about how you searched. First line: saved,
updated, new or fresh, and the number of decisions. "Contradictions" and "Open" always in full.
For a single question: the answer, the quote, the link, and whether anything contradicts it.
