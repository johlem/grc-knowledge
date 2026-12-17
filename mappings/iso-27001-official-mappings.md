---
title: ISO/IEC 27001:2022 — what official mappings exist (NIS2, DORA, AI Act)
domain: mapping
jurisdiction: EU, International
source: ENISA NIS2 Technical Implementation Guidance, mapping table v1.2 (Sept 2025) — https://www.enisa.europa.eu/sites/default/files/2025-09/ENISA_Technical_Implementation_Guidance_Mapping_table_version_1.2.xlsx ; Implementing Regulation (EU) 2024/2690 — https://eur-lex.europa.eu/eli/reg_impl/2024/2690/oj/eng
version: ENISA mapping table v1.2 (file in the 2025-09 folder of the ENISA guidance page, guidance v1.0 of 26 June 2025); recital 3 of 2024/2690 checked against texts/ 2026-12-17; table rows not re-read (Excel not reachable from the workspace)
last_reviewed: 2026-12-17
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [iso-27001, mapping, nis2, dora, ai-act, enisa, implementing-regulation-2024-2690]
---

# ISO/IEC 27001 — official mappings

## In one sentence
The **only official** ISO/IEC 27001 mapping in this set is ENISA's advisory table for NIS2 Implementing Regulation (EU) 2024/2690. There is no official control-by-control mapping for DORA, the AI Act or a Luxembourg bank.

## Who it applies to
The ENISA table concerns the digital-entity types of **NIS2 Art. 21(5)**: DNS providers, TLD registries, cloud, data centres, CDNs, managed and managed-security service providers, online marketplaces, search engines, social networks, trust service providers. **Not a bank as such.**

## The ENISA table (v1.2, September 2025)
- Links each annex point of **Implementing Regulation (EU) 2024/2690** (17 October 2024) to ISO/IEC 27001:2022, NIST CSF 2.0, ETSI EN 319 401 and CEN/TS 18026:2024.
- The cover page says it is **not legally binding and advisory only**. A match is **not equivalence** and not proof that an ISO control fully covers the legal requirement.
- Maps to horizontal standards only; topic-specific standards appear in footnotes of the guidance.
- Recital 3 of the Implementing Regulation says its technical requirements are based on European and international standards "such as ISO/IEC 27001, ISO/IEC 27002 and ETSI EN 319401", and technical specifications "such as CEN/TS 18026:2024" (checked against `texts/eu/nis2-implementing-regulation-2024-2690/`).
- The table is an additional material of the **ENISA NIS2 Technical Implementation Guidance** (v1.0, published 26 June 2025), which offers practical advice, examples of evidence and mappings; the requirements themselves are set by the Implementing Regulation.

Two rows confirmed in v1.2:

| Implementing Regulation annex point | ISO/IEC 27001:2022 references (ENISA v1.2) |
|---|---|
| 1.1 Policy on the security of network and information systems | 5.2, A.5.1, A.5.36, A.5.4, 9.3 |
| 7.1 Policies and procedures to assess effectiveness | 6.2, 9.1, 9.3 |

**Pattern:** policy and governance → Clauses 5 and 9 and Annex A.5; operational security → Annex A.8; effectiveness → Clause 9 (performance evaluation).

An earlier ENISA consultation draft also pointed to clauses 5.2–5.3, 6.2, 7.3, 9.1, 9.3 and Annex A controls including A.5.1, A.5.31, A.5.36, A.6.3, A.7.7, A.8.7, A.8.9, A.8.13, A.8.16, A.8.20, A.8.24, A.8.25 and A.8.31. **Those draft rows are not the current table** — use the v1.2 Excel before citing a control in an audit file.

## What is not officially mapped

| Instrument | Official ISO 27001 mapping? |
|---|---|
| NIS2 Implementing Regulation (EU) 2024/2690 | **Yes** — ENISA table v1.2; advisory, not equivalence, digital entities only |
| NIS2 Art. 20–23 in general (incl. a bank) | No. Art. 21 only says measures should take account of European and international standards |
| DORA Art. 5–30 and the CSSF circulars | No official map from the ESAs, ENISA or the CSSF |
| AI Act Art. 9–15 | No official map from the Commission, ENISA or ISO |
| NIST AI RMF 1.0 | Separate voluntary framework, not an ISO 27001 mapping |

ISO itself publishes no mapping of 27001 to DORA, NIS2 or the AI Act. Private figures such as "ISO covers ~70% of NIS2" are not official and are not used here.

## What an auditor / regulator expects
- For a NIS2 digital entity: evidence against Implementing Regulation 2024/2690; the ENISA table can guide, but each legal requirement must be shown as met.
- For a bank: the DORA file itself. An ISMS can support DORA Art. 5–16, but the CSSF still expects the register of information, major-incident reports and TLPT if designated.

## Practice
When building your own DORA ↔ ISO 27001 mapping, label it clearly as **internal and non-official**, mark coverage as full / partial / none, and list the DORA items with **no ISO equivalent**: incident reporting clocks, the register of information, TLPT. Same for AI Act conformity assessment.

## Pitfalls
- Presenting a certificate as proof of NIS2 or DORA compliance.
- Citing ENISA draft rows instead of v1.2.
- Applying the 2024/2690 mapping to a bank.
- Quoting unofficial "% coverage" figures in an audit file.

## Vocabulary
- **Mapping table**: a cross-reference between requirements of different texts.
- **Horizontal standard**: a general standard applicable to any sector (e.g. ISO 27001), as opposed to a topic-specific one.
- **Annex A (ISO 27001)**: the reference list of information-security controls.
- **Clauses 4–10 (ISO 27001)**: the management-system requirements (context, leadership, planning, support, operation, performance evaluation, improvement).
- **NIST CSF 2.0**: NIST Cybersecurity Framework, version 2.0.
- **ETSI EN 319 401**: European standard on general policy requirements for trust service providers.
- **CEN/TS 18026:2024**: CEN technical specification referenced by ENISA.
- **Implementing Regulation**: Commission act setting uniform conditions to apply an EU law.
