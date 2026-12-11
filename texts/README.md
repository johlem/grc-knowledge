# Texts

Full official texts that may legally be redistributed, kept next to the notes for offline reading and diffs.

## What goes here
| Source | Allowed? | Why |
|---|---|---|
| EU law from EUR-Lex (DORA, NIS2, GDPR, AI Act, CRA, RTS/ITS…) | **Yes** | Reuse authorised with acknowledgement of the source (Commission Decision 2011/833/EU) |
| US federal publications (e.g. NIST) | **Yes** | US government works are generally public domain; credit the source |
| Luxembourg laws (Legilux), CSSF circulars, ILR règlements, ENISA documents | **Check first** | Read each site's reuse terms before committing; otherwise keep only the link in `sources/` |
| ISO / IEC standards | **No** | Copyrighted and sold by ISO: notes in your own words only |

## How to add the EU texts
EUR-Lex can't be reached from Claude's workspace, so run this once on your machine, from the repo root:

```bash
./scripts/fetch-eu-texts.sh
git add texts/ && git commit -m "Add official EU texts from EUR-Lex" && git push
```

It downloads the PDF and HTML of each text into `texts/eu/<name>/`, with a `SOURCE.md` (CELEX number, link, download date, attribution).
To add a text, append a `name|CELEX` line to the list in the script.

## Rules
- Keep each text in its own folder with its `SOURCE.md`.
- When a consolidated version changes, add it as a new file and keep the date in the name.
- The Official Journal is the only authentic version; these copies are for reference.
