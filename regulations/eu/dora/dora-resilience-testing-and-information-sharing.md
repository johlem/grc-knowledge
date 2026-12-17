---
title: DORA — digital operational resilience testing (Art. 24–25, 27) and cyber threat information sharing (Art. 45)
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2022/2554 Art. 24, 25, 27, 45 — texts/eu/dora/
version: OJ text of 27 December 2022; checked word for word 2026-12-17
last_reviewed: 2026-12-17
verification: verified   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, resilience-testing, testing-programme, penetration-testing, vulnerability-assessment, tlpt, testers, information-sharing, threat-intelligence]
---

# DORA — resilience testing and information sharing

## In one sentence
Every DORA entity except microenterprises runs a **risk-based testing programme** with independent testers and tests **all systems supporting critical or important functions at least yearly**; TLPT is the advanced layer for designated entities; threat intelligence may be **shared** in trusted communities, with notification to the authority.

## Who it applies to
- Testing programme (Art. 24): all financial entities **other than microenterprises**; microenterprises follow Art. 25(3).
- TLPT (Art. 26–27): only entities identified by the authority — detailed in `../../luxembourg/cssf/tlpt-tiber-lu.md`.
- Information sharing (Art. 45): voluntary, any financial entity.

## Key requirements

### Testing programme — Art. 24
- Sound and comprehensive **digital operational resilience testing programme**, part of the ICT risk framework (24(1)), with a range of assessments, tests, methodologies and tools (24(2)).
- **Risk-based approach**: evolving ICT risk, specific risks, criticality of assets and services (24(3)).
- Tests by **independent parties**, internal or external; internal testers need sufficient resources and no conflicts of interest during design and execution (24(4)).
- Procedures to **prioritise, classify and remedy** all issues found, and internal validation that weaknesses are fully addressed (24(5)).
- **At least yearly**, appropriate tests on **all ICT systems and applications supporting critical or important functions** (24(6)).

### Types of test — Art. 25
- Examples listed in 25(1): vulnerability assessments and scans, open-source analyses, network security assessments, gap analyses, physical security reviews, questionnaires and scanning software, **source code reviews where feasible**, scenario-based tests, compatibility, performance and end-to-end testing, **penetration testing**.
- CSDs and CCPs: vulnerability assessments **before any deployment or redeployment** of new or existing applications, infrastructure components and CIF services (25(2)).
- Microenterprises combine a risk-based approach with strategic planning of testing (25(3)).

### TLPT testers — Art. 27
- Testers must (27(1)): be of the highest suitability and reputability; have expertise in **threat intelligence, penetration testing and red teaming**; be **certified** by an accreditation body in a Member State **or** adhere to formal codes of conduct or ethical frameworks; provide independent assurance or an audit report on the sound management of TLPT risks; hold **professional indemnity insurance** including misconduct and negligence.
- **Internal testers** (27(2)): approved by the authority; the authority checks resources and conflicts of interest; the **threat intelligence provider is always external**.
- Contracts with external testers require sound management of TLPT results and data so they create no risk for the entity (27(3)).

### Information-sharing arrangements — Art. 45
- Entities **may** exchange cyber threat information and intelligence — **indicators of compromise, TTPs, alerts, configuration tools** — if the sharing (45(1)): aims to enhance resilience; takes place **within trusted communities** of financial entities; uses arrangements that protect sensitive information and follow rules of conduct respecting business confidentiality, **GDPR** and competition guidelines.
- Arrangements define conditions for participation and, where appropriate, the role of public authorities, ICT providers and platforms (45(2)).
- Entities **notify the competent authority** of their participation once membership is validated, and of its end (45(3)).

## What an auditor / regulator expects
- A written testing programme with scope, methods, frequency and independence rules.
- Evidence that **every system supporting a critical or important function** was tested in the last 12 months.
- A findings register with classification, remediation owner, deadline and **validation of closure**.
- For TLPT: tester due diligence against Art. 27(1)(a)–(e).
- For sharing: membership list (e.g. a sector ISAC), rules of the community, and the notification sent to the authority.

## Practice
Map the register of information and the asset inventory to a yearly test plan: each critical application gets at least one appropriate test (pentest for internet-facing apps, code review for in-house developments, failover test for infrastructure). Findings go into one tracker with severity and re-test. When the bank joins a threat-sharing community (for example through a MISP instance run by a trusted group), compliance sends the Art. 45(3) notification to the CSSF.

## Pitfalls
- Reading Art. 24(6) as "one pentest per year for the bank": it is **per system or application** supporting a critical or important function.
- Internal testers from the team that runs the system (conflict of interest, Art. 24(4)).
- Closing findings without internal validation (Art. 24(5)).
- Joining a sharing community without notifying the authority (Art. 45(3)), or sharing personal data without a GDPR basis.

## Related
- `../../luxembourg/cssf/tlpt-tiber-lu.md` · `dora-overview.md` · `dora-ict-risk-management-framework-rts-2024-1774.md`

## Vocabulary
- **Testing programme**: the planned set of resilience tests of DORA Art. 24.
- **TLPT (threat-led penetration testing)**: red-team test of live production systems based on threat intelligence (DORA Art. 3(17)).
- **IoC (indicator of compromise)**: technical trace of an attack (hash, IP, domain).
- **TTPs**: tactics, techniques and procedures of attackers.
- **ISAC**: information sharing and analysis centre, a trusted sector community.
- **MISP**: open-source platform for sharing threat intelligence.
