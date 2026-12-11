---
title: How DORA, NIS2, the AI Act, ISO 27001 and NIST AI RMF fit together for a Luxembourg bank
domain: mapping
jurisdiction: EU, Luxembourg, International, US
source: DORA (EU) 2022/2554; NIS2 (EU) 2022/2555; Luxembourg Law of 5 May 2026 (Mémorial A n° 225); AI Act (EU) 2024/1689 consolidated 02024R1689-20260727; ISO/IEC 27001:2022; NIST AI 100-1
version: Texts as read on 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, nis2, ai-act, iso-27001, nist-ai-rmf, luxembourg, cssf, ilr, lex-specialis]
---

# How the instruments fit together (Luxembourg bank)

## In one sentence
For a Luxembourg credit institution, DORA is the main cyber/ICT law, NIS2 is largely displaced by DORA, the AI Act applies on top according to the bank's role with AI systems, and ISO 27001 / NIST AI RMF are voluntary tools, not proof of compliance.

## The picture

| Instrument | Nature | Applies to a bank? | Supervisor (Luxembourg) |
|---|---|---|---|
| **DORA** — Regulation (EU) 2022/2554 | EU regulation, directly applicable, from 17 Jan 2025 | Yes — main regime for ICT risk, incidents, testing, third parties | CSSF |
| **NIS2** — Directive (EU) 2022/2555 | EU directive, applies through national law: Law of 5 May 2026, in force 10 May 2026 | Banking is in Annex I, but NIS2 Art. 4 disapplies the provisions DORA covers equivalently | CSSF for banking and FMIs (Art. 3 of the Law); ILR for other sectors |
| **AI Act** — Regulation (EU) 2024/1689, as amended by (EU) 2026/1744 | EU regulation, risk-based, phased dates | Yes, by role (provider / deployer) and use case, not because it is a bank | **CSSF** for AI used by supervised entities; CNPD by default — per **bill 8476**, not yet law |
| **ISO/IEC 27001:2022** | Voluntary management-system standard | Optional; can underpin DORA Art. 5–16 | None (certification bodies) |
| **NIST AI RMF 1.0** | Voluntary US framework | Optional method, e.g. to structure an AI Act Art. 9 risk process | None |

## Key interactions
- **DORA ↔ NIS2.** NIS2 Article 4 (lex specialis), transposed in Luxembourg by **Art. 1(8) of the Law of 5 May 2026**: where a sector-specific Union act imposes at least equivalent cybersecurity risk-management and incident-notification duties, including supervision and enforcement, the matching NIS2 provisions do not apply. DORA is that act for a bank. A major ICT incident is a **DORA Art. 19 report to the CSSF**, not an ILR notification. Do not build a second incident regime.
- **DORA ↔ AI Act.** They do not cancel each other: DORA governs the ICT platform a model runs on; the AI Act governs the model's risk, data, oversight and conformity.
- **DORA ↔ ISO 27001.** An ISMS can serve as the management system under DORA Art. 5–16, but the CSSF still expects DORA artefacts (register of information, major-incident reports, TLPT if designated, Delegated Regulation 2024/1774 elements). A certificate is not a register of information, and its scope is often narrower than the legal entity.
- **AI Act ↔ NIST AI RMF / ISO 42001.** Voluntary frameworks can organise the work but do not demonstrate AI Act conformity.

## Pitfalls
- "We are ISO 27001 certified" is not a DORA or NIS2 defence.
- "Finance is in NIS2 Annex I" does not mean a bank runs two full incident regimes.
- ILR guidance (registration portal, règlements) targets ILR-supervised entities; it does not automatically apply to a bank.
- AI Act high-risk dates were moved by the 2026 Digital Omnibus: don't use the 2024 OJ timetable.

## Open points
- Whether the CSSF has issued NIS2-law modalities for banks (registration, measures notification): not found.
- AI Act authorities are in **bill 8476** (deposited 23.12.2024), not yet adopted.

## Related
- `regulations/eu/dora/dora-overview.md`
- `regulations/eu/nis2/nis2-overview.md`
- `regulations/luxembourg/national-law/nis2-law-5-may-2026.md`
- `regulations/eu/ai-act/ai-act-overview.md`
- `standards/iso-27001/iso-27001-overview.md`

## Vocabulary
- **Lex specialis**: a specific rule that takes precedence over a general one on the same subject. Here, DORA over NIS2 (NIS2 Art. 4).
- **Directly applicable**: an EU regulation binds without national transposition.
- **Transposition**: turning an EU directive into national law.
- **Competent authority**: the national body that supervises and enforces a law.
- **CSSF**: Commission de Surveillance du Secteur Financier, the Luxembourg financial supervisor.
- **ILR**: Institut Luxembourgeois de Régulation, the NIS2 competent authority for non-financial sectors in Luxembourg.
- **ISMS**: Information Security Management System (ISO 27001).
