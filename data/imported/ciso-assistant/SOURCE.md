# Imported: CISO Assistant framework libraries (EU law only)

- **Origin:** https://github.com/intuitem/ciso-assistant-community, `backend/library/libraries/` (zip of `main`, provided 2026-12-11).
- **Packager:** intuitem. **Licence of these files:** AGPLv3 (see `LICENSE-AGPL.txt`). Not covered by this repository's Apache 2.0 or CC BY-SA 4.0 licences.
- **Content:** EU legal texts as structured requirements. The legal text itself is EU law (EUR-Lex reuse terms).
- `yaml/`: original files, unchanged. `json/`: English-only conversion (fields `urn`, `parent_urn`, `ref_id`, `name`, `description`, `assessable`, `depth`), made once so the tools need no YAML parser.

## Selection
Only libraries whose content is EU law were imported: DORA, four DORA RTS, NIS2 (Art. 21), GDPR, AI Act, CRA annexes.
Not imported: ISO libraries (ISO copyright), ENISA guidance (reuse terms not checked), TIBER-EU (ECB website terms), the GDPR.EU checklist (third-party terms).

## Reliability
Each library is checked word for word against the official text in `texts/eu/` with `python3 scripts/grc.py check --libraries`. Results: `data/checks/library-checks.csv`.
**Do not use the AI Act library as a reference:** it was built from a pre-OJ text (May 2024) and predates the consolidated text and the Digital Omnibus.
