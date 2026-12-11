# Verification

How far each important claim in this repo can be trusted, how it was checked, and what was corrected.
This file replaces `OPEN-QUESTIONS.md`.

> Scope: claims someone would **act on** — deadlines, dates, thresholds, article numbers, competent authorities, scope rules. Not every sentence.

## Status scale

| Status | Meaning |
|---|---|
| ✅ Verified | Checked word-for-word against the official text stored in [`texts/`](texts/). "✅ (bill)" = checked against a bill, not adopted law; "✅ (draft)" = checked against a draft guidance text, not adopted |
| 🟡 Official, not stored | Taken from an official source (EUR-Lex page, CSSF, ILR, Legilux, ENISA, EBA, ISO, NIST) that is not stored in `texts/`, or not re-read word-for-word |
| 🟠 Secondary | Based on secondary sources (commentary, vendor guides) or not yet checked |
| ❌ Corrected | Was wrong in the source research; corrected in the notes — see [Corrections log](#corrections-log) |

**Note-level status** (the `verification:` field in each note's header):
- `verified` — all key claims ✅
- `partial` — key claims mix ✅ and 🟡/🟠
- `unverified` — key claims 🟡/🟠 only, or not yet checked

## How to verify a claim
1. Find the official text in `texts/` (or add it: see [`texts/README.md`](texts/README.md)).
2. Locate the exact article / paragraph and compare the wording.
3. Update the claim in [`data/claims/claims.csv`](data/claims/claims.csv): status, evidence (article + file), date, who checked. This file is generated from that CSV: don't edit it by hand. Format: [`data/SCHEMA.md`](data/SCHEMA.md).
4. If the note was wrong: fix it, set `corrected` to `yes`, add a row to [`data/claims/corrections.csv`](data/claims/corrections.csv), and update the note's `verification:` field and `last_reviewed:` date.
5. Run `python3 scripts/grc.py build` (regenerates this file), then `python3 scripts/grc.py check` (validates the data) and `python3 scripts/grc.py report` (overall state).

---
