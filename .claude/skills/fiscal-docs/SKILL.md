---
name: fiscal-docs
description: Use when you need what Serbian e-fiscalization rules require (ESIR, L-PFR, PURS guide, fiscalization law), or how other systems solved it. Pass the question and the problem behind it.
context: fork
agent: fiscal-docs
---

# Fiscalization rules lookup

Question and the problem behind it: $ARGUMENTS

Answers come from documents, never from memory. Model knowledge of TaxCore/PURS is often outdated
or mixes in other countries' TaxCore rules.

## 1. The local answers first

Answers already found live in `doc/fiscalization-serbia/answers/`, one file per topic, listed in
its `README.md` with the time of the last check.

- Find the topic in the README (and grep the folder: the same question may be worded otherwise).
- Checked **less than 72 hours ago** (compare with `date -u +%Y-%m-%dT%H:%MZ`): answer from that
  file. Don't search again, don't go to the web.
- Older, a part of the question it doesn't cover, or the task says to check again (the user asked
  for it): do the search below, then update the file.
- Not there: do the search below, then write a new file.

## 2. The search

Local documents before the web; the web only for what they don't settle.

| Need | Where |
|------|-------|
| Overall ESIR ↔ PFR flow, Serbian scenarios, receipt layout, approval checklist | `doc/fiscalization-serbia/FLOW.md` |
| Our L-PFR design (install, offline, audit, commands, local data) | `LPFR.md` |
| Endpoint list; request/response JSON | `ENDPOINTS.md`; `fiscalization-api.openapi.yaml` |
| Known open questions for PURS | `PURS-QUESTIONS.md` |
| Approval rules, ESIR/L-PFR requirements (authoritative) | `sources/tehnicko-uputstvo-esir-lpfr-v1.17.txt` (v1.15 for diffs) |
| Legal obligations | `sources/zakon-o-fiskalizaciji-preciscen-*.txt`, `sources/pravilnik-vrste-fiskalnih-racuna-31-21.txt`, `sources/uredba-32-21-*.txt`, `sources/obaveze-obveznika-fiskalizacije-2025-01.txt` |
| TaxCore API/protocol detail (English) | `sources/taxcore-en/<Page-Name>.txt` |
| PURS field rules (Serbian, Cyrillic) | `sources/purs-help-sr/*.txt` |
| Official pages saved earlier from the web | `sources/web/*.txt` |

1. Read the relevant digest (the root `.md` files), then confirm in `sources/`. Grep the `.txt`
   files, never the PDFs. Serbian sources are Cyrillic: search Cyrillic terms (`аванс`,
   `рефундација`, `предрачун`, `ИД купца`). Guide extracts mark pages with `=== PAGE N ===`.
2. The guide v1.17 overrides v1.15; digests cite v1.15 in places. If a digest and a source
   disagree, the source wins: report the mismatch.
3. **Web, official:** purs.gov.rs (e.g. https://www.purs.gov.rs/eFiskalizacija/tehnicki-vodic.html,
   for new guide versions, news, FAQ) and the TaxCore help
   (https://tap.sandbox.suf.purs.gov.rs/Help/view). The help renders with JavaScript, so fetch its
   raw page: `curl "https://tap.sandbox.suf.purs.gov.rs/Help/Home/GetContent?hash=<folderId>&file=<Page-Name>"`
   (English: first `/Help/Home/ChangeLanguage?lang=en-US`). Save the text of every official page
   you used under `sources/web/<short-name>.txt`, first lines `URL:` and `Fetched:` (UTC time), so
   the next search finds it locally.
4. **Web, other systems:** how other ESIR/fiscal systems in Serbia solved it (their manuals, FAQs,
   forums, public code). This is practice, not a rule: use it only to show an approach or where
   the rules leave a gap. Don't save these pages, only their links in the answer file.
5. Not settled by the documents: say so, and check `PURS-QUESTIONS.md` for whether it is already
   an open question. Don't fill the gap with a guess.

## 3. The answer file

`doc/fiscalization-serbia/answers/<topic>.md` (short lower-case name with hyphens). Keep it
compressed: only what you found to be right, no search story.

```
# <Topic>

- Questions: <the question(s) it answers, one line each>
- Checked: <UTC time, from date -u>

## Rules
- <one rule per line> — <source: file:line, guide section/page, or URL>

## Practice of other systems (not a rule)
- <approach> — <link>

## Open
- <what the documents don't settle; PURS-QUESTIONS number if any>
```

When updating, keep what still holds, fix what changed, set `Checked`. Then add or update its row
in `answers/README.md` (topic, file, checked).

## 4. What you return

Compressed, so the caller's context stays small: at most about 15 lines unless asked for more.

- **Answer:** the rules for this question, short bullets, each with its exact source: the law,
  pravilnik or uredba by article, paragraph and point (član, stav, tačka); the PURS guide by
  section and page; other documents by file:line or URL. Quote only a decisive sentence, in the
  original language.
- **Practice:** one or two lines, only if it helps, marked as not a rule.
- **Version note:** only when v1.15 and v1.17 differ or a digest is stale.
- **Not in docs:** say so explicitly, with the PURS-QUESTIONS number if any.
- **File:** the answer file and whether it was reused (checked < 72 h), updated or new.
