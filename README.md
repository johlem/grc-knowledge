# grc-knowledge

Cybersecurity law & GRC knowledge base: regulations, standards and compliance notes (DORA, NIS2, GDPR, AI Act, ISO 27001…).

Companion repos: `blueteam-knowledge` · `redteam-knowledge`.

## Structure

| Folder | Content |
|---|---|
| [`regulations/eu/`](regulations/eu/) | EU regulations and directives: DORA, NIS2, GDPR, AI Act, Cyber Resilience Act, Cybersecurity Act (EUCC), Digital Omnibus, eIDAS 2, Data Act, PSD2/PSD3, EBA ICT guidelines, ECB Banking Supervision (SSM priorities, cloud guide) |
| [`regulations/luxembourg/`](regulations/luxembourg/) | Luxembourg: CSSF circulars and national laws |
| [`standards/`](standards/) | Standards and frameworks: ISO 27001/27002, ISO 27005, ISO 27701, ISO 22301, ISO 42001, NIST CSF 2.0 and AI RMF |
| [`mappings/`](mappings/) | Cross-references between texts (e.g. DORA ↔ ISO 27001 controls) |
| [`checklists/`](checklists/) | Audit and inspection checklists (evidence to show, questions asked) |
| [`templates/`](templates/) | Note template and reusable GRC templates (e.g. AI system classification worksheet) |
| [`tools/`](tools/) | Third-party GRC software (open-source and source-available) with licences and limits |
| [`sources/`](sources/) | Index of official sources and reference documents |
| [`texts/`](texts/) | Full official texts that may be redistributed (EU law from EUR-Lex, Luxembourg law from Legilux, ECB supervisory documents) |
| [`data/`](data/) | The data behind the notes, editable without any tool: claims register, corrections, cross-links, catalogues of official texts, checked framework libraries. Format: [`data/SCHEMA.md`](data/SCHEMA.md) |
| [`scripts/`](scripts/) | `grc.py` (build, check, report — no dependencies) and helper scripts (e.g. download EU texts) |
| [`GLOSSARY.md`](GLOSSARY.md) | GRC and legal vocabulary |
| [`VERIFICATION.md`](VERIFICATION.md) | Claims register: what was checked against official texts, open items, corrections log (generated from `data/`) |

**Start here:** [How the instruments fit together for a Luxembourg bank](mappings/luxembourg-bank-regulatory-landscape.md) · [Incident reporting cheat sheet](mappings/incident-reporting-dora-nis2-gdpr-ai-act.md) · [Audit checklists](checklists/audit-checklists-luxembourg-bank.md)

## Conventions

- Language: English.
- One note per topic, self-contained: every term is explained on the spot or in the glossary. Links to other notes are welcome but never required.
- Every note starts with the metadata block from [`templates/note-template.md`](templates/note-template.md).
- File names: lowercase, hyphens, no numbering (e.g. `dora-ict-incident-reporting.md`).
- Always cite the official source (article, paragraph, version/date). Laws change: record the date of the version you used.
- Add every claim someone would act on (deadline, date, threshold, authority) to [`VERIFICATION.md`](VERIFICATION.md) with its status.

## Verification

Every note has a `verification:` field (`verified`, `partial`, `unverified`). Key claims — deadlines, dates, thresholds, article numbers, authorities — are tracked one by one in [`VERIFICATION.md`](VERIFICATION.md):

| | |
|---|---|
| ✅ | Checked word-for-word against the official text in [`texts/`](texts/) |
| 🟡 | From an official source not stored in the repo |
| 🟠 | Secondary source or not yet checked |
| ❌ | Found wrong in the research and corrected (see the corrections log) |

The register is stored as data in [`data/claims/`](data/claims/) and `VERIFICATION.md` is generated from it. One tool, no dependencies (Python 3 standard library):

```
python3 scripts/grc.py build                # regenerate VERIFICATION.md and data/dist/grc-knowledge.json
python3 scripts/grc.py check                # validate the data: ids, statuses, dates, evidence paths, cross-links
python3 scripts/grc.py check --libraries    # also compare each imported framework library word for word with the official text
python3 scripts/grc.py report               # status of every note and of the claims register, stale reviews
python3 -m unittest discover -s scripts/tests   # tests of the tool
```

`data/dist/grc-knowledge.json` bundles the claims, corrections, cross-links, catalogues and library checks in one file for other tools, such as the CyberRamen GRC hub.

## Disclaimer

Personal study notes. Not legal advice. Always check the official, current text.

## License

**Open source, free to use, including commercially.** Code (program files) is under the [Apache License 2.0](LICENSE); notes and data are under [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0). Keep the [NOTICE](NOTICE) credit, mark your changes, and use your own name for derived products ([TRADEMARKS.md](TRADEMARKS.md)).

| Content | License |
|---|---|
| Code: program files (`*.py`, `*.sh`, `*.html`, `*.js`, `*.css`), mainly in `scripts/` and `tools/` | [Apache 2.0](LICENSE) |
| Notes and data: Markdown, CSV, JSON (notes, mappings, checklists, templates, `data/` except `data/imported/`) | [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0) |
| [`texts/eu/`](texts/eu/) | © European Union, EUR-Lex reuse terms — see [`texts/eu/LICENSE.md`](texts/eu/LICENSE.md) |
| [`texts/lu/`](texts/lu/) | Official Luxembourg legislation (Legilux) — see [`texts/lu/LICENSE.md`](texts/lu/LICENSE.md) |
| [`texts/ecb/`](texts/ecb/) | © ECB — educational, non-commercial reproduction with source acknowledged — see [`texts/ecb/LICENSE.md`](texts/ecb/LICENSE.md) |
| [`data/imported/ciso-assistant/`](data/imported/ciso-assistant/) | AGPLv3 (packaged by intuitem, CISO Assistant community) |

Credit: *grc-knowledge by Johnny Lemarquis (JOHLEM) — https://github.com/johlem/grc-knowledge*. Full details, credit line for modified versions and licence history: [LICENSES.md](LICENSES.md). Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).

ISO/IEC standards are not included: they are copyrighted and must be bought from ISO.
