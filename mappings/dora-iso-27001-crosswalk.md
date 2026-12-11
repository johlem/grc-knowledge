---
title: DORA ↔ ISO/IEC 27001:2022 internal crosswalk (unofficial)
domain: mapping
jurisdiction: EU, International, Luxembourg
source: Regulation (EU) 2022/2554; Delegated Regulations (EU) 2024/1774, 2024/1772, 2025/301; Circulars CSSF 25/882, 25/892, 25/893; ISO/IEC 27001:2022 clause and Annex A identifiers only
version: Analysis as of 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, iso-27001, mapping, crosswalk, soa, gap-analysis]
---

# DORA ↔ ISO/IEC 27001:2022 — internal crosswalk

> **Unofficial.** Neither ISO, the ESAs, ENISA nor the CSSF publishes a DORA-to-ISO 27001 control map. Coverage is an analytical judgement. ISO identifiers point to the standard; the copyrighted text is not reproduced. A certificate does not close a "partial" or "none" row.

## In one sentence
ISO 27001 gives the management-system engine and most security control themes, but almost everything a supervisor asks for by name under DORA has no ISO equivalent.

## Coverage scale
- **Full** — an ISO-conformant ISMS, in scope for the same systems, evidences the legal duty without a DORA-specific artefact.
- **Partial** — the ISMS covers the theme, but not the legal content, clock, template or addressee.
- **None** — ISO 27001 has no equivalent duty.

## Crosswalk

| DORA | Duty | ISO/IEC 27001:2022 | Coverage | Gap |
|---|---|---|---|---|
| Art. 4 | Proportionality to size, risk, complexity | 4.1, 4.3, 6.1.1, 6.1.2 | Partial | No financial-entity proportionality test; no microenterprise / Art. 16 regime |
| Art. 5 | Management body owns the ICT risk framework, sets risk tolerance, approves, reviews, is trained | 5.1, 5.2, 5.3, 7.2, 9.3, A.5.1, A.5.2, A.5.4 | Partial | No duty for the management body itself to approve the ICT strategy, resilience strategy and ICT risk tolerance |
| Art. 6 | ICT risk framework, strategy, documented policies | 4.4, 5.2, 6.1, 6.2, 7.5, 8.1, A.5.1, A.5.2 | Partial | Must cover all ICT incl. outsourced and critical or important functions; ISO scope often excludes them |
| Art. 6(5), (8) | Independent control function; yearly internal audit of the framework (non-micro) | 9.2, 9.3, A.5.35, A.5.36 | Partial | No independence-from-ICT-operations rule, no yearly cycle |
| Art. 6(9)–(10) | Senior ICT risk officer; budget | 5.3, 7.1 | Partial | No named officer, no resilience-budget duty |
| Art. 7 | Identify ICT assets, dependencies, critical or important functions | 6.1.2, A.5.9, A.5.12 | Partial | No "critical or important function" category |
| Art. 8 | Protection and prevention: policies, access, network, change, patching, vulnerabilities | A.5.15–A.5.18, A.8.2–A.8.5, A.8.8, A.8.9, A.8.19, A.8.20–A.8.22, A.8.25, A.8.32 | Partial | 2024/1774 adds financial-sector methods the SoA does not |
| Art. 9 | Detection | A.8.15, A.8.16, A.5.25 | Partial | No detection against Art. 18 major-incident criteria |
| Art. 10 | Response and recovery plans, crisis communication | A.5.24–A.5.29 | Partial | Must cover critical or important functions and be tested under Art. 24–26 |
| Art. 11 | Backup, restoration, secondary processing | A.8.13, A.8.14 | Partial | No legal secondary-site or restoration objectives tied to critical functions |
| Art. 12 | Restoration and recovery objectives; record of events | A.5.29, A.5.30, A.8.13 | Partial | No link to the major-incident file |
| Art. 13 | Learning from incidents and tests | 10.1, 10.2, A.5.27 | Partial | Must feed the framework and the testing programme |
| Art. 14 | Communication internally and to clients/counterparts | 7.4, A.5.24 | Partial | No client financial-interest notice |
| Art. 15 / 2024/1774 | RTS on tools, methods, processes, policies | 8.1, Annex A | Partial | The RTS is a binding specification; Annex A is a menu |
| Art. 16 | Simplified framework | 4.3, 6.1 | **None** | No simplified legal regime |
| Art. 17 | Classify ICT incidents and cyber threats | A.5.24, A.5.25 | Partial | Criteria and thresholds are in 2024/1772 |
| Art. 18 | Major ICT-related incident | A.5.24 | **None** | "Major" is a legal class |
| Art. 19 + 2025/301 Art. 5 | Report to the CSSF: ≤ 4 h from classification and ≤ 24 h from awareness; intermediate ≤ 72 h after the initial notification; final one month after the intermediate | A.5.24, A.5.5 | **None** | No CSSF addressee, eDesk template or clocks. The weekend-to-noon rule (Art. 5(4)) does **not** apply to a bank's initial and intermediate reports (Art. 5(5)) |
| Art. 19(2) | Voluntary notification of significant cyber threats | A.5.7 | **None** | No regulatory notification duty |
| Art. 19 (clients) | Inform clients if their financial interests are affected | 7.4 | **None** | ISO communication is not that notice |
| Art. 23 | Payment-related incidents under the same reporting | A.5.24 | **None** | No payment incident class |
| Art. 24 | Resilience testing programme | 9.1, A.8.8, A.8.29 | Partial | No programme covering all ICT supporting critical functions |
| Art. 25 | Testing of tools, systems, processes | A.8.8, A.8.29, A.5.30 | Partial | No legal test set |
| Art. 26–27 | TLPT every 3 years if identified; scope validated; tester rules; significant banks external testers only | A.8.8 | **None** | No threat-led test, authority validation or 3-year cycle |
| Art. 28(1) | Entity remains fully responsible | A.5.19–A.5.22, 8.1 | Partial | Regulatory responsibility not preserved in DORA terms |
| Art. 28(2) | ICT third-party risk strategy, incl. concentration | A.5.19, A.5.21 | Partial | No concentration-risk strategy |
| Art. 28(3) | Register of information (entity + consolidated); yearly report | A.5.19, A.5.20 | **None** | Prescribed supervisory dataset (ITS 2024/2956), not a supplier list |
| Art. 28(4)–(8) | Pre-contract assessment, exit, audit and access rights | A.5.19–A.5.23, A.5.30 | Partial | DORA makes them contract conditions for critical functions |
| Art. 29 | Preliminary ICT concentration-risk assessment | A.5.21 | **None** | No group-level assessment |
| Art. 30 | Mandatory contract clauses | A.5.20 | Partial | A.5.20 does not require the Art. 30 list |
| Art. 31–44 | CTPP oversight | A.5.21, A.5.22 | **None** | Supervisory law |
| Art. 45 | Information-sharing arrangements | A.5.6, A.5.7 | **None** | No DORA-conditioned arrangement |
| CSSF 25/893 | How a Luxembourg bank files Art. 19 reports | A.5.5, A.5.24 | **None** | National channel, form, fallback mailbox |
| CSSF 25/882 | ICT third-party arrangements | A.5.19–A.5.22 | Partial | CSSF expectations on register and critical functions |
| CSSF 25/892 | Aggregated annual costs and losses of major incidents | 9.1 | **None** | No supervisory return |

## What ISO actually covers
- **Full**, but only as *methods*: documented information (7.5), competence (7.2), operational control (8.1), internal audit (9.2), management review (9.3), corrective action (10.2). They drop to partial once DORA says who approves, how often, or what the file contains.
- **Strong partial block**: DORA Art. 8–13 and 28 against A.5.15–A.5.30 and A.8.
- **None**: everything a supervisor asks for by name — major-incident classification, the 4 h / 24 h / 72 h / one-month cascade, the register of information, TLPT, client notices, CTPP oversight.

## Practice — DORA artefacts to keep alongside the SoA
- Management-body approval of the ICT risk framework and risk tolerance, with minutes.
- Asset and dependency map using "critical or important function".
- Major-incident procedure wired to 2024/1772, 2025/301 and CSSF eDesk — with **no** weekend relief for initial/intermediate reports.
- Client-communication trigger based on financial interests, separate from a GDPR Art. 34 notice.
- Testing programme; TLPT file only if the CSSF identifies the bank.
- Register of information for every ICT contract, plus the annual report.
- Art. 30 clauses, exit plans, subcontracting terms for critical functions.
- A statement in the SoA that **Annex A exclusions do not switch off DORA duties**.

## Pitfalls
- Presenting the certificate as DORA evidence.
- ISO scope narrower than the entity or the critical functions.
- Treating an Annex A exclusion as a DORA waiver.

## Vocabulary
- **Crosswalk**: a table matching requirements of two frameworks.
- **SoA**: Statement of Applicability (ISO 27001).
- **Critical or important function**: DORA Art. 3(22) — a function whose disruption would materially impair performance, soundness, continuity or compliance.
- **TLPT**: threat-led penetration testing.
- **CTPP**: critical ICT third-party provider.
- **ITS**: implementing technical standard.
