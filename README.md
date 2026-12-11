# grc-knowledge

Cybersecurity law & GRC knowledge base: regulations, standards and compliance notes (DORA, NIS2, GDPR, AI Act, ISO 27001…).

Companion repos: `blueteam-knowledge` · `redteam-knowledge`.

## Structure

| Folder | Content |
|---|---|
| [`regulations/eu/`](regulations/eu/) | EU regulations and directives: DORA, NIS2, GDPR, AI Act, Cyber Resilience Act, eIDAS 2, Data Act, PSD2/PSD3, EBA ICT guidelines, ECB Banking Supervision (SSM priorities, cloud guide) |
| [`regulations/luxembourg/`](regulations/luxembourg/) | Luxembourg: CSSF circulars and national laws |
| [`standards/`](standards/) | Standards and frameworks: ISO 27001/27002, ISO 22301, ISO 42001, NIST |
| [`mappings/`](mappings/) | Cross-references between texts (e.g. DORA ↔ ISO 27001 controls) |
| [`checklists/`](checklists/) | Audit and inspection checklists (evidence to show, questions asked) |
| [`templates/`](templates/) | Note template and reusable GRC templates (e.g. AI system classification worksheet) |
| [`tools/`](tools/) | Third-party GRC software (open-source and source-available) with licences and limits |
| [`sources/`](sources/) | Index of official sources and reference documents |
| [`texts/`](texts/) | Full official texts that may be redistributed (EU law from EUR-Lex, Luxembourg law from Legilux, ECB supervisory documents) |
| [`scripts/`](scripts/) | Helper scripts (e.g. download EU texts) |
| [`GLOSSARY.md`](GLOSSARY.md) | GRC and legal vocabulary |
| [`VERIFICATION.md`](VERIFICATION.md) | Claims register: what was checked against official texts, open items, corrections log |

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

Run `./scripts/verification-report.sh` for the status of every note and stale reviews (> 180 days).

## Disclaimer

Personal study notes. Not legal advice. Always check the official, current text.

## License

**Free to use, not for sale.** Own content (notes, data, tools, scripts) is licensed under [CC BY-NC 4.0](LICENSE), with an [extra permission](LICENSE-PERMISSIONS.md) that lets **any organisation use and modify it internally** for its own compliance, risk and security work. Credit the source; don't sell it or put it in a paid product or service.

| Content | License |
|---|---|
| Notes, mappings, checklists, templates, `data/` (except `data/imported/`), `tools/`, `scripts/` | [CC BY-NC 4.0](LICENSE) + [internal-use permission](LICENSE-PERMISSIONS.md) — credit: Johnny Lemarquis (JOHLEM) |
| [`texts/eu/`](texts/eu/) | © European Union, EUR-Lex reuse terms — see [`texts/eu/LICENSE.md`](texts/eu/LICENSE.md) |
| [`texts/lu/`](texts/lu/) | Official Luxembourg legislation (Legilux) — see [`texts/lu/LICENSE.md`](texts/lu/LICENSE.md) |
| [`texts/ecb/`](texts/ecb/) | © ECB — educational, non-commercial reproduction with source acknowledged — see [`texts/ecb/LICENSE.md`](texts/ecb/LICENSE.md) |
| [`data/imported/ciso-assistant/`](data/imported/ciso-assistant/) | AGPLv3 (packaged by intuitem, CISO Assistant community) |

Commits before 2026-12-11 were published under CC BY 4.0 (notes) and MIT (scripts); copies obtained then stay under those terms.

ISO/IEC standards are not included: they are copyrighted and must be bought from ISO.
