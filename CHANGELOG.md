# Changelog

Versions are dated (`YYYY.MM.DD`). Each entry says what was added and how it was checked. Claim ids refer to [`VERIFICATION.md`](VERIFICATION.md).

## 2026.12.17

### Added — notes
- DORA: [ICT third-party risk](regulations/eu/dora/dora-ict-third-party-risk.md) (Art. 28–44, RTS 2024/1773, RTS 2025/532, CTPP oversight); [ICT risk management framework](regulations/eu/dora/dora-ict-risk-management-framework-rts-2024-1774.md) (RTS 2024/1774); [resilience testing and information sharing](regulations/eu/dora/dora-resilience-testing-and-information-sharing.md) (Art. 24–27, 45).
- NIS2: [governance, measures, incident reporting and IR 2024/2690](regulations/eu/nis2/nis2-measures-and-incident-reporting.md).
- [Cyber Resilience Act overview](regulations/eu/cyber-resilience-act/cra-overview.md).
- [Cybersecurity Act, EUCC and the CSA2 proposal](regulations/eu/cybersecurity-act/cybersecurity-act-and-eucc.md).
- [Digital Omnibus](regulations/eu/digital-omnibus/digital-omnibus.md): AI part (Regulation 2026/1744) and the data/cyber proposal COM(2025) 837.
- Luxembourg: [outsourcing after DORA and professional secrecy](regulations/luxembourg/cssf/cssf-22-806-outsourcing-and-professional-secrecy.md) (22/806, 25/882, 25/883, Art. 41 LFS).
- Standards: [NIST CSF 2.0](standards/nist/nist-csf-2.md), [ISO/IEC 27005:2022](standards/iso-27005/iso-27005-overview.md), [ISO/IEC 27701:2025](standards/iso-27701/iso-27701-overview.md).
- [Glossary](GLOSSARY.md): official terms in English, French and German (DORA, NIS2, GDPR, AI Act).

### Changed
- The six notes marked `unverified` were re-checked against official sources and are now `partial`; correction logged for LU-25 (the CSSF user guide does not name LuxTrust).
- DORA-15 is now verified (RTS 2024/1774 Art. 24 and 26).

### Added — data and tools
- Claims DORA-46 … 65, NIS2-07 … 13, CRA-01 … 07, LU-28 … 35, AI-25 … 29, EU-14 … 20, STD-07 … 14; links L-010, L-011; catalogues `nis2-ir-2024-2690`, `lu-nis2-law`.
- [`TIMELINE.md`](TIMELINE.md) and [`data/dist/grc-calendar.ics`](data/dist/grc-calendar.ics), generated from [`data/calendar/deadlines.csv`](data/calendar/deadlines.csv); each date is backed by claims.
- `grc.py extract`: plain-text copy of every stored PDF, article index (`data/texts-index.json`) and SHA-256 fingerprints (`data/texts-manifest.csv`); `grc.py check` now fails if a stored text changes without being re-extracted.
- `grc.py article <catalogue> <n>`: print one article of a stored text.
- `grc.py watch` and a weekly GitHub Actions job: download each stored text again from its official source and report changes.
- `grc.py check`: references outside an imported library's scope are checked against the article headings of the official text (removes the three NIS2 Art. 23 warnings).
- GitHub Actions: tests and checks on every push; GitHub Pages site (`site/`) to browse claims, dates, links and open items.
- `CITATION.cff`, this changelog, and an issue form to report a wrong claim.

## Before 2026.12.17
Knowledge base started on 11 December 2026: DORA, NIS2, GDPR, AI Act, Data Act, eIDAS 2, PSD2/PSD3, EBA guidelines, ECB supervision, Luxembourg NIS2 law and AI bill, CSSF circulars, ISO 27001/22301/42001, NIST AI RMF, the claims register and `grc.py`.
