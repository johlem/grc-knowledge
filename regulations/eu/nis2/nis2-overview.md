---
title: NIS2 — overview, and what it means for a Luxembourg bank
domain: regulation
jurisdiction: EU (with Luxembourg transposition)
source: Directive (EU) 2022/2555, OJ L 333, 27.12.2022, pp. 80–152 — https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng ; Implementing Regulation (EU) 2024/2690
version: OJ text of 27 December 2022; Art. 4, 21(2), 23(4), 41 checked word-for-word 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [nis2, cybersecurity, incident-reporting, essential-entity, important-entity, lex-specialis]
---

# NIS2 — Network and Information Security Directive

## In one sentence
EU directive requiring essential and important entities in critical sectors to take cybersecurity risk-management measures and report significant incidents; it applies through national law (Luxembourg: Law of 5 May 2026).

## Who it applies to
- Public or private entities of a type listed in **Annex I** (sectors of high criticality) or **Annex II** (other critical sectors), that are **medium-sized or larger** under Recommendation 2003/361/EC, and that provide services or carry out activities in the Union (Art. 2). Under the Recommendation (Annex Art. 2): **medium-sized** = fewer than **250** staff **and** turnover ≤ **€50m** and/or balance sheet ≤ **€43m**; small = < 50 staff, ≤ €10m; micro = < 10 staff, ≤ €2m. Anything at or above the medium-sized ceilings is "large". (Partner/linked-enterprise rules in the Recommendation also apply.)
- **Size does not matter** for some entities: qualified trust service providers, TLD name registries, DNS service providers, providers of public electronic communications networks or services, among others.
- Entities are **essential** or **important** (Art. 3).
- EU transposition deadline: **17 October 2024**. Member States had to draw up entity lists and notify the Commission by 17 April 2025, then every two years.
- **Luxembourg:** Law of 5 May 2026, in force **10 May 2026** (see `regulations/luxembourg/national-law/nis2-law-5-may-2026.md`): Art. 12 = NIS2 Art. 21, Art. 14 = NIS2 Art. 23, Art. 1(8) = NIS2 Art. 4; fines up to €10m / 2 % (essential) and €7m / 1.4 % (important).

## Key requirements
- **Art. 20 — governance:** management bodies approve the measures, oversee their implementation and undergo training.
- **Art. 21(2) — minimum measures (all-hazards approach):**
  - (a) risk-analysis and information-system security policies
  - (b) incident handling
  - (c) business continuity (backup management, disaster recovery) and crisis management
  - (d) supply-chain security, including relationships with direct suppliers and service providers
  - (e) security in acquisition, development and maintenance, including vulnerability handling and disclosure
  - (f) policies and procedures to assess the effectiveness of measures
  - (g) basic cyber hygiene and cybersecurity training
  - (h) cryptography and, where appropriate, encryption
  - (i) human-resources security, access control and asset management
  - (j) MFA or continuous authentication, secured voice/video/text and emergency communications, where appropriate
- **Art. 21(3)–(4):** consider supplier-specific vulnerabilities; take corrective measures when gaps are found.
- **Art. 23 — significant incidents:** **early warning within 24 h** of awareness, **incident notification within 72 h**, an intermediate report on request, and a **final report not later than one month after the incident notification** (Art. 23(4)(d)); if the incident is still ongoing then, a progress report and a final report within one month of handling it (Art. 23(4)(e)). Reports go to the CSIRT or competent authority.
- **Art. 27 — registration** of specified digital entity types (due 17 January 2025), forwarded to ENISA.
- **Implementing Regulation (EU) 2024/2690** (17 October 2024): technical and methodological requirements for DNS, TLD, cloud, data-centre, CDN, managed service and managed security service providers, online marketplaces, search engines, social networks and trust services. **ENISA Technical Implementation Guidance** (June 2025, v1.0) supports it but is not binding.
- **Art. 4 — sector-specific Union acts:** where such an act imposes at least equivalent obligations, the matching NIS2 provisions (including Chapter VII supervision and enforcement) do not apply.

## What an auditor / regulator expects
- Risk-analysis and information-system security policies; a current risk assessment.
- Measures mapped to Art. 21(2)(a)–(j), proportionate to exposure, size and incident severity.
- Management-body minutes showing approval, oversight and training.
- An incident procedure that can actually produce a 24 h early warning and a 72 h notification, with cross-border impact and indicators of compromise.
- Supplier security assessments (Art. 21(3)) and corrective actions (Art. 21(4)).
- Registration data where applicable.

## Practice (Luxembourg bank)
- **Do not build a second regime.** Under Art. 4, DORA governs a bank's ICT risk and major-incident reporting.
- The bank's NIS2 competent authority is the **CSSF**, not the ILR (Art. 3 of the Law of 5 May 2026).
- A major ICT payment outage is a **DORA Art. 19 report to the CSSF**, not an ILR notification.
- Implementing Regulation 2024/2690 does not apply to a bank as such, only to the listed digital entity types.

## Pitfalls
- NIS2 does not apply directly — the national law does. The Luxembourg in-force date (10 May 2026) is what matters, not the EU deadline (17 October 2024).
- "Finance is in Annex I" does not mean a bank runs two full incident regimes.
- The size cap has carve-outs.
- Art. 21 covers all network and information systems used for operations or service provision, not only "essential services".
- ILR guidance does not automatically transfer to a CSSF-supervised bank.

## Open points

## Vocabulary
- **Essential / important entity**: the two NIS2 categories; essential entities face stricter, proactive supervision.
- **Significant incident**: an incident causing or able to cause severe operational disruption, financial loss, or considerable damage to others.
- **Early warning**: the first 24 h alert to the CSIRT/authority.
- **CSIRT**: Computer Security Incident Response Team (national).
- **Single point of contact**: national liaison for cross-border cooperation.
- **All-hazards approach**: measures cover all threats, not only cyber attacks (e.g. fire, power loss).
- **Size cap**: the medium-sized threshold that brings an entity into scope.
- **Supply-chain security**: security of relationships with suppliers and service providers.
- **Lex specialis (Art. 4)**: a sector-specific Union act that displaces NIS2 where equivalent.
- **ENISA**: EU Agency for Cybersecurity.
