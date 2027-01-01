---
name: competitor-docs
description: Use when an ECRS part is being designed, decided or built and it helps to know how competing Serbian POS systems (Teron, BokaPOS, Interpos, Galeb, ePOS, Tezga, Halkom) do it - a workflow, a screen, a setting, permissions, catalog, stock, reports, offline work, an API. Also for "how does Teron do this", "what do others have", "what are we missing". Pass the part and the question. Not for what the fiscal rules require - that is fiscal-docs.
context: fork
agent: competitor-docs
---

# How competitors do it

Part of ECRS and the question: $ARGUMENTS

The aim is to find missing requirements and edge cases for ECRS, not to copy a product. Our ADRs
and requirements are the truth; a competitor's practice is only an observation.

## 1. Earlier answers first

Answers live in `doc/competitors/answers/`, one file per topic, listed in its `README.md`. If one
covers the question and is newer than the `Fetched:` time in the `INDEX.md` of its systems, answer
from it. Otherwise search, then update that file or write a new one.

## 2. The search

Sources are downloaded to `doc/competitors/sources/<system>/` (not in git). `INDEX.md` in each
folder lists the files with their URL, size and date.

1. No folder, or `Fetched:` older than 30 days: run
   `uv run --script .claude/skills/competitor-docs/fetch_sources.py <system>` (no argument fetches
   all). Exit code 1 only means some pages failed; they are marked `FAILED` in `INDEX.md`.
2. Read what ECRS already decided on the topic: grep `doc/adr/`, `doc/PLANNING.md` and
   `doc/sekcije/`.
3. Grep the `.txt`, `.yaml` and `.json` files, never the PDFs. Search Serbian words in Latin with
   their stems (`refundacij`, `storn`, `komitent`, `artik`) and the other names of the same thing:
   a cashier is `prodavac`, `kasir`, `radnik` or `operater`. Read the whole section around a hit.
4. Weigh the sources in this order: user manual or API specification, FAQ or help page, product
   page. A product page shows that a function is offered, not how it works.
5. A picture matters (layout, order of steps): pages hold `[image: … URL]`; download it with `curl`
   to the scratch directory and Read it. PDF text marks pages with `=== PAGE N ===`.
   Pictures inside a PDF can be seen only if `pdftoppm` is installed (Read with `pages`);
   otherwise name the PDF and page for the user to open.
6. The web only for what the sources lack, and only the vendors' own public pages. Never log in,
   register, call their APIs or download their installers.

## 3. Judging what you found

- **Documented:** the source says it. Cite file:line, and the page for a PDF.
- **Inferred:** it follows from the source but isn't said. Mark it `(inferred)`.
- **Not documented:** say so. Silence doesn't mean the function is missing.
- Never state a competitor's database schema unless it is published. An API's fields are its API,
  not its tables.
- Two sources of one vendor disagree: report both with their dates.
- A system's kind limits what it can teach us: BokaPOS serves only remote trade over the V-PFR,
  Teron's `horeca` manual is for restaurants while we build for shops.
- A competitor's claim about the law is not a rule. Mark it "check with fiscal-docs".

Classify every suggestion for ECRS as one of: Regulatory requirement (only if an ADR or
`doc/fiscalization-serbia/` confirms it) · Essential functionality · Recommended improvement ·
Optional functionality · Future consideration · Requires clarification.

Where a competitor differs from our decision, keep our decision and report the difference.

## 4. The answer file

`doc/competitors/answers/<topic>.md` (short lower-case name with hyphens), compressed:

```
# <Topic>

- Questions: <one line each>
- Checked: <UTC time, from date -u>

## How they do it
### <System>
- <one fact per line> — <file:line, page, URL>

## Compared with ECRS
- <same | different | we lack it>: <what> — <our ADR or document>

## Edge cases worth handling
- <case> — <where it was seen>

## Suggestions
- [<class>] <suggestion>

## Not documented
- <system>: <what>
```

Put the URL next to the file, since the sources aren't in git. Quote at most a sentence; never copy
passages. Then add or update the topic's row in `answers/README.md` (topic, file, checked).

## 5. What you return

At most about 20 lines unless asked for more:

- **Answer:** how each relevant system does it, one or two lines each, with the source.
- **For us:** what we lack or do differently, each with its class and our ADR.
- **Edge cases:** only those our documents don't cover.
- **Not documented:** systems that say nothing about it.
- **File:** the answer file, and whether it was reused, updated or new.
