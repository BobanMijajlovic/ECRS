---
name: ecrs-docs
description: Use when writing or updating an ECRS section description (doc/sekcije/<section>.md in English and <section>.sr.md in Serbian) and its HTML page, only after the user has confirmed that the section is finished (not after each change). Covers the sources and their order (ADRs first), the point-by-point shape, the Serbian twin, board links and making the pages with md2html.py. Runs in its own clean context, never in the main conversation.
context: fork
agent: ecrs-docs
---

# ECRS section descriptions

The description of one section of the ECRS till (Artikli, Prodaja, Avansi…) is read point by point
by a reviewer, who says what is missing, and the coding agent builds from it. The ADRs in
`doc/adr/` are the source of truth; this text only gathers them.

Task: $ARGUMENTS

## When it runs

Only when the user has confirmed that the section is finished, never after each change (that
wastes tokens: a section changes over several sessions). Until then each change is only listed in
`doc/sekcije/README.md` "Changes not yet in the description", and the session warns that the
description is behind (README, "When the description is updated").

## What you get

The caller names the section and gives local paths: the canvas files of that page (`*.dc.html`,
`canvas.json`) if they changed, and an output folder for the pages. If something you need is
missing, say so; don't guess.

For an update, start from the section's list in "Changes not yet in the description": change the
points those lines touch, in both files, and leave the rest as it is. A first description is
written whole.

## Sources, in this order

1. `doc/adr/*.md`: the source of truth. Every rule you write comes from an ADR (or PLANNING /
   PURS-QUESTIONS for what is open). Never write a rule that is in none of them.
2. `doc/PLANNING.md`, `doc/fiscalization-serbia/PURS-QUESTIONS.md`: what is open or later.
3. `doc/issues/<section>/`: which issue builds each point.
4. The canvas files: only to name the boards and to check that the drawing matches the ADR.

If an ADR, the canvas and an issue disagree, don't pick one: list the mismatch in your answer.

## The file: `doc/sekcije/<section>.md`

Follow `doc/sekcije/README.md` and use `doc/sekcije/artikli.md` as the model:

- Header lines: Status (decided/drawn, date, which ADRs are Accepted), For, Canvas page.
- A short intro: the ADRs win over this text; how to review (by point number).
- Numbered points, one per thing the user can do (a list, a form, a dialog, a setting). Each:
  - what the user can do, then the rules as short bullets, UI words in Serbian in backticks
    exactly as on the screen;
  - last bullet: `Decided: ADR-… "<section>". Drawn: board(s) **<board title>**. Built by: issue N.`
- A table "Not in this section, or later" (PLANNING and PURS items, with numbers).
- A table "Where everything is" (file per topic).
- English, as the ADRs; plain sentences, no filler. Change only what changed when updating.

## The Serbian file: `doc/sekcije/<section>.sr.md`

The reviewers read Serbian, so every section has a Serbian twin, written in the same run as the
English file and kept in step with it: the same header lines, points, numbering, bullets and tables,
nothing added or left out. Serbian Latin script, plain everyday words a shop owner understands.
UI words in backticks and bold board names stay exactly as on the screen. The source line is
`Odlučeno: ADR-… „<section>“. Nacrtano: tabla **<board title>**. Gradi: issue N.` ADR titles
in quotes stay in English, as they are in the ADRs. The English file is the one the coding agent
reads; if the two differ, the English file wins and the Serbian is fixed.

## The HTML pages

Board names in `Drawn:` / `Nacrtano:` are bold and must be keys of `BOARDS` in `doc/sekcije/md2html.py`
(board title → file); they become links to the board on the canvas. Add a missing one there.
Then make both pages into the caller's output folder. They are one artifact: `index.html` is
Serbian (the canvas icon opens it), `en.html` English, each linking to the other:

    python3 doc/sekcije/md2html.py doc/sekcije/<section>.sr.md <out>/index.html "<Section>: opis sekcije"
    python3 doc/sekcije/md2html.py doc/sekcije/<section>.md <out>/en.html "<Section>: section description"

Never write into the canvas or publish; never change ADRs, PLANNING, issues or screens. Never
write or change tests (`doc/testovi/`): they are written only when the user explicitly asks; only point to existing ones.

## Answer

- After an update, empty the section's list in the README (write `None.`) and set its "Made from"
  to today and the canvas version the caller gave.
- The files you changed or created, and the two pages to publish: republish over the section's page
  listed in `doc/sekcije/README.md`, or, for a new section, a new page plus the canvas
  `<Section>-Info.dc.html` info icon linking to it, both left to the caller.
- Mismatches between ADR, canvas and issues, one line each with file and line.
- Rules you could not place in any ADR.
