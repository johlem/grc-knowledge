---
title: NIS2 — governance, risk-management measures (Art. 20–21), incident reporting (Art. 23) and Implementing Regulation (EU) 2024/2690
domain: regulation
jurisdiction: EU (Luxembourg: Law of 5 May 2026)
source: Directive (EU) 2022/2555 Art. 4, 20, 21, 23 — texts/eu/nis2/ ; Commission Implementing Regulation (EU) 2024/2690 of 17 October 2024 (OJ L, 18.10.2024) — texts/eu/nis2-implementing-regulation-2024-2690/
version: OJ texts; checked word for word 2026-12-17
last_reviewed: 2026-12-17
verification: verified   # verified | partial | unverified — see VERIFICATION.md
tags: [nis2, cybersecurity-measures, governance, incident-reporting, significant-incident, implementing-regulation-2024-2690, supply-chain, managed-service-providers, cloud]
---

# NIS2 — measures, reporting and Implementing Regulation 2024/2690

## In one sentence
NIS2 makes management bodies **approve and oversee** cybersecurity measures and be **trained** (Art. 20), lists ten minimum measures (Art. 21), sets a **24 h / 72 h / one month** reporting chain for significant incidents (Art. 23), and Implementing Regulation 2024/2690 turns both into detailed rules and **numeric thresholds** for digital-infrastructure and digital-service providers.

## Who it applies to
- Art. 20, 21, 23: essential and important entities, through national law (Luxembourg: Law of 5 May 2026, Art. 12 and 14 — see `../../luxembourg/national-law/nis2-law-5-may-2026.md`).
- **Implementing Regulation 2024/2690** applies only to the "relevant entities" it lists: **DNS service providers, TLD name registries, cloud computing service providers, data centre service providers, content delivery network providers, managed service providers (MSPs), managed security service providers (MSSPs), online marketplaces, online search engines, social networking platforms, and trust service providers** (title; NIS2 Art. 21(5) and 23(11)). It entered into force on the twentieth day after publication on 18.10.2024 (Art. 16), i.e. **7 November 2024**.
- **Banks:** where DORA applies, NIS2 Art. 21 and 23 are displaced (NIS2 Art. 4; Luxembourg law Art. 1(8)). The Implementing Regulation still matters to a bank **as a buyer**: its cloud, data-centre, MSP and MSSP suppliers are bound by it, which is useful evidence in DORA due diligence.

## Key requirements

### Governance — Art. 20
- Management bodies **approve** the Art. 21 measures, **oversee** their implementation and **can be held liable** for infringements (20(1)).
- Members of management bodies **must follow training**; entities are encouraged to train employees regularly (20(2)).

### Measures — Art. 21
- Appropriate and proportionate technical, operational and organisational measures, based on the state of the art, standards and cost, and proportionate to exposure, size, likelihood and severity of incidents (21(1)).
- **All-hazards approach**, ten minimum measures (21(2)(a)–(j)) — listed in `nis2-overview.md`.
- **Supply chain** (21(3)): consider each direct supplier's specific vulnerabilities, the overall quality of products and cybersecurity practices, including **secure development**, and the EU coordinated risk assessments of critical supply chains (Art. 22).
- **Corrective measures** without undue delay when an entity finds it does not comply (21(4)).

### Incident reporting — Art. 23
| Step | Deadline | Content | Article |
|---|---|---|---|
| Early warning | ≤ **24 h** from awareness | suspected unlawful or malicious cause; possible cross-border impact | 23(4)(a) |
| Incident notification | ≤ **72 h** from awareness (trust service providers: ≤ 24 h for incidents affecting trust services) | update; initial assessment, severity, impact; indicators of compromise where available | 23(4)(b) |
| Intermediate report | on request of the CSIRT or authority | status updates | 23(4)(c) |
| Final report | ≤ **one month** after the incident notification | detailed description, root cause or threat type, mitigation, cross-border impact | 23(4)(d) |
| Progress report | if still ongoing at the final-report date; then final report within one month of handling | — | 23(4)(e) |

- **Significant** = has caused or can cause **severe operational disruption or financial loss** for the entity, or **considerable material or non-material damage** to others (23(3)).
- Notify **recipients of services** of significant incidents likely to affect them, where appropriate (23(1)); tell recipients potentially affected by a **significant cyber threat** what measures they can take (23(2)).
- Notification "shall not subject the notifying entity to increased liability" (23(1)).
- The CSIRT or authority answers within **24 h** of the early warning where possible, with initial feedback and, on request, guidance; for suspected criminal incidents, guidance on reporting to law enforcement (23(5)).

### Implementing Regulation (EU) 2024/2690
- **Art. 2 and Annex** — technical and methodological requirements in **13 sections**, each tied to an Art. 21(2) point: 1 security policy · 2 risk management · 3 incident handling · 4 business continuity and crisis management · 5 supply chain · 6 acquisition, development and maintenance · 7 effectiveness assessment · 8 cyber hygiene and training · 9 cryptography · 10 HR security · 11 access control (incl. **11.7 multi-factor authentication**) · 12 asset management · 13 environmental and physical security.
- Examples of concrete rules: the network and information system security policy is reviewed by management bodies **at least annually** and after significant incidents or changes (Annex 1.1.2); risk assessment and treatment plan reviewed **at least annually** (2.1.4); backups stored **not in the same network** as the system, with regular **integrity checks** and **recovery testing** (4.2.1–4.2.6).
- **Art. 3 — significant incident** (any one criterion): direct financial loss **> €500 000 or 5 % of annual turnover, whichever is lower**; **exfiltration of trade secrets**; death of a person; considerable damage to a person's health; **successful, suspectedly malicious and unauthorised access** capable of causing severe operational disruption; the recurring-incident rule; or the entity-type thresholds of Art. 5–14. Scheduled maintenance is not a significant incident (3(2)).
- **Art. 4 — recurring incidents**: individually non-significant incidents count as **one** significant incident if they occurred **at least twice within 6 months**, have the **same apparent root cause**, and together meet the financial-loss criterion of Art. 3(1)(a).
- **Art. 5–14** — sector-specific thresholds per entity type (DNS, TLD, cloud, data centre, CDN, MSP/MSSP, marketplaces, search engines, social networks, trust services).

## What an auditor / regulator expects
- Management-body minutes approving the measures and **training records** for its members.
- A measures framework mapped to Art. 21(2)(a)–(j) (for relevant entities: to the 13 Annex sections).
- A significance test that applies Art. 23(3) and, for relevant entities, Art. 3–14 of 2024/2690, with the recurring-incident check.
- An incident runbook that meets 24 h / 72 h / one month, including the customer communication of Art. 23(1)–(2).
- Supplier assessments that cover secure development practices (Art. 21(3)).

## Practice
- **A managed security service provider** (MSSP) in Luxembourg: applies the 13-section Annex in full; a phishing compromise of an admin account (successful, suspectedly malicious access able to cause severe disruption) is significant under Art. 3(1)(e) → early warning within 24 h.
- **A bank** contracting that MSSP: DORA governs the bank, but its due diligence can ask the MSSP for evidence of compliance with 2024/2690 (e.g. MFA per section 11.7, backup testing per 4.2).

## Pitfalls
- Applying 2024/2690 to every NIS2 entity: it binds only the listed digital entity types (the Commission **may** adopt acts for others, Art. 21(5) second subparagraph).
- Starting the 72 h clock from the early warning: both deadlines run from **awareness** (23(4)(a)–(b)).
- Missing the recurring-incident aggregation (Art. 4 of 2024/2690).
- Forgetting customer communication duties (23(1)–(2)).

## Related
- `nis2-overview.md` · `../../luxembourg/national-law/nis2-law-5-may-2026.md` · `../../../mappings/incident-reporting-dora-nis2-gdpr-ai-act.md`

## Vocabulary
- **Management body**: the board or equivalent body that runs the entity.
- **Significant incident / significant cyber threat**: see Art. 23(3) and NIS2 Art. 6(11).
- **MSP**: entity that installs, manages, operates or maintains ICT products, networks, infrastructure or applications for customers, on site or remotely (NIS2 Art. 6(39)). **MSSP**: an MSP that carries out or assists with cybersecurity risk management activities (Art. 6(40)).
- **Trade secret**: information protected under Directive (EU) 2016/943 Art. 2(1).
- **Recurring incident**: several small incidents with the same root cause counted together.
- **CSIRT**: national computer security incident response team (Luxembourg: CIRCL, GOVCERT.LU).
