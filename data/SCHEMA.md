# Data schema

The `data/` folder is the source of truth for verification status, cross-links and the catalogues of official texts. Everything here is plain CSV, JSON or Markdown: you can read and edit it with any editor, without the tools. The tools only read it and check it.

Edit the CSV files, then run `python3 scripts/grc.py build` to regenerate `VERIFICATION.md` and the export, and `python3 scripts/grc.py check` to validate. Never edit `VERIFICATION.md` by hand: it is generated.

Licence: CC BY-SA 4.0, except `data/imported/` (see its `SOURCE.md`).

## Identifiers

| Kind | Format | Example |
|---|---|---|
| Claim | `<PREFIX>-<NN>` with optional letter | `DORA-02`, `LU-01b` |
| Section | lowercase slug | `dora`, `luxembourg-cssf` |
| Catalogue | lowercase slug | `dora-rts-2025-301` |
| Requirement reference | `<catalogue>:<article>[.<paragraph>[.<point>]]` | `nis2:23.4.a`, `gdpr:33.1` |
| Link | `L-<NNN>` | `L-002` |

Requirement references use the article numbering of the official text. Points are lowercase letters, sub-points lowercase roman numerals (`5.1.h.i`).

## `claims/claims.csv`: the claims register

| Column | Required | Values |
|---|---|---|
| `id` | yes | unique claim id |
| `section_id` | yes | an id from `claims/sections.csv` |
| `claim` | yes | the claim, one line, Markdown allowed |
| `status` | yes | see the status table |
| `corrected` | yes | `yes` if the original research was wrong and the claim was corrected (also log it in `corrections.csv`), else `no` |
| `evidence` | yes | where it was checked: article and stored file (`texts/...`), or the official page |
| `checked` | when checked | ISO date `YYYY-MM-DD`; `—` if never checked |
| `by` | when checked | who checked |
| `used_in` | no | notes that rely on the claim (short names) |

### Status values

| Code | Shown as | Meaning |
|---|---|---|
| `verified` | ✅ | checked word for word against an official text stored in `texts/` |
| `verified-draft` | ✅ (draft) | checked against a stored draft (guidelines, not adopted) |
| `verified-bill` | ✅ (bill) | checked against a stored bill (not adopted law) |
| `verified-partly` | ✅ 🟡 | part checked against a stored text, part against an official source not stored |
| `official` | 🟡 | official source, not stored or not re-read |
| `secondary` | 🟠 | secondary source, or not yet checked |

`corrected = yes` adds ❌ to the displayed status.

## Other claim files
- `claims/sections.csv`: `section_id`, `title`, `order`.
- `claims/corrections.csv`: `date`, `claim_id`, `research_said`, `official_text_says`, `error_source`.
- `claims/open-items.csv`: `priority`, `action`, `unlocks` (claim ids or note names).
- `verification/intro.md`, `verification/recheck.md`: fixed text placed before and after the tables in `VERIFICATION.md`.

## `catalogues.csv`: official texts
| Column | Meaning |
|---|---|
| `id` | catalogue id, used in requirement references |
| `name` | human name |
| `official_text` | folder in `texts/` holding the official PDF |
| `imported_library` | optional structured library (JSON) for this text |
| `scope_note` | limits of the imported library |

## `links/links.csv`: cross-links
| Column | Meaning |
|---|---|
| `id` | link id |
| `from`, `to` | requirement references |
| `relation` | `implements` (level-2 text implements a level-1 article), `parallel` (same event, different regime or clock), `depends-on` (one provision relies on another), `limits` (an exception or restriction), `see-also` |
| `claims` | claim ids that support the link, separated by `;` (at least one) |
| `note` | one line, plain language |

When a catalogue has an imported library, each reference is looked up in it; a reference outside the library's scope is then checked against the article headings of the official text (`Article 23`), and `check` only warns if the article is missing there too or the text cannot be read.

A link is only as strong as its weakest claim: `check` warns when a link relies on a claim that is not verified.

## Generated files (don't edit)
- `VERIFICATION.md`
- `checks/library-checks.csv`: word-for-word check of each imported library against its official text
- `dist/grc-knowledge.json`: everything above in one file, for other tools (for example the CyberRamen GRC hub)
