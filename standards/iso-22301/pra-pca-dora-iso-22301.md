---
title: PRA/PCA (DR/BCP) — DORA Art. 11–12, Delegated Reg. 2024/1774 and ISO 22301
domain: mapping
jurisdiction: EU, International, Luxembourg
source: DORA Art. 3(22), 11, 12 (texts/eu/dora); Delegated Regulation (EU) 2024/1774 (texts/eu/dora-rts-ict-risk-2024-1774); ISO 22301:2019 — https://www.iso.org/standard/75106.html
version: DORA Art. 11–12 key points checked against the official text 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [pra, pca, bcp, drp, business-continuity, dora, iso-22301, rto, rpo, backup]
---

# PRA/PCA — DORA and ISO 22301

## In one sentence
The PRA/PCA is the bank's continuity file; **DORA Art. 11–12** and **Delegated Regulation 2024/1774** are the legal duties it must meet; **ISO 22301** can structure it but does not satisfy those articles.

## Who it applies to
DORA financial entities, for the ICT supporting **critical or important functions** (Art. 3(22)) — the same functions classified for the register of information.

## Three layers
- **PCA** (business continuity plan, BCP): which activities continue, at what level, who decides. DORA: *ICT business continuity policy and plans*.
- **PRA** (disaster recovery plan, DRP): how systems and data are restored. DORA: *ICT response and recovery plans* + Art. 12 backup and restoration.
- **ISO 22301:2019** — voluntary BCMS standard (*Security and resilience — Business continuity management systems — Requirements*). Copyrighted, not reproduced.

## Key requirements
**Art. 11** (checked):
- ICT business continuity policy and response and recovery plans that keep critical or important functions running, contain incidents without delay and resume activities.
- **Tested at least yearly**, and after any **substantive change** to ICT supporting critical or important functions.
- Non-microenterprises: testing plans include **cyber-attack scenarios** and **switchovers** between primary ICT infrastructure and redundant capacity, backups and redundant facilities.
- Reviewed using test results.

**Art. 12** (checked):
- Documented backup policies (scope of data, **minimum frequency based on criticality or confidentiality**) and restoration methods; backup systems that can be activated; periodic tests.
- Restore onto own systems uses ICT systems **physically and logically segregated** from the source.
- Recovery includes **multiple checks and reconciliations** to maintain data integrity.

**Delegated Reg. 2024/1774** (from research, verify): plan activation conditions; restoration measures for critical functions, processes, assets and dependencies; backup scope and frequency based on function criticality; plans written against the **BIA** with recovery levels and timeframes, internal and external dependencies (incl. ICT third parties), short/long-term options incl. partial restoration, definition of "recovered", and an **alternative** if the primary path won't work in time.

## What to put in the PRA/PCA

| Plan section | ISO 22301 theme | DORA hook | Evidence an inspector can open |
|---|---|---|---|
| Scope and functions | Activities in the BCMS | Art. 11; same list as RoI B_06.01 | Function list with Art. 3(22) reason, owner, supporting ICT |
| BIA | Prioritised activities, impacts | Input to recovery plans (RTS) | MTD, **RTO and RPO per function**, not one figure for the bank |
| Strategy | Continue, resume, recover | Art. 11 policy; Art. 12 activatable backups | Redundant site, segregated backup, third-party exit, stated alternative |
| PCA | Crisis governance, communications | Art. 11 activation; Art. 14 communication | Who declares, who talks to the CSSF, clients, the provider |
| PRA | ICT response and recovery | Art. 11 plans, Art. 12 procedures | Step order, dependencies, partial-restore path, success condition |
| Backup schedule | Protecting information | Art. 12 scope and frequency | System, data set, frequency, retention, location, function supported |
| Restore | Recovery of prioritised activities | Segregated restore; integrity checks | Last successful restore on a segregated system + reconciliation |
| Third parties | Supply-chain continuity | RTS dependencies; Art. 28–30 exit | Provider's recovery role and the bank's plan if the provider is the cause |
| Exercise | Exercising and testing | Art. 11 yearly + after substantive change; cyber-attack and switchover | Date, scenario, functions, result, plan change |
| Review | Evaluation and improvement | Art. 11 review; Art. 13 learning | Minutes showing the plan changed |

## Practice (Luxembourg bank)
- **The register asks for them**: ITS 2024/2956 template B_06.01 requires the **RTO and RPO of each function in hours** (`0` = not defined). Use the same figures as the BIA — the CSSF can compare.
- **RTO/RPO are yours to justify**: DORA requires objectives and timeframes but gives no universal figure. The value is where disruption would materially impair performance, soundness, continuity or authorisation. A 4 h RTO copied from another bank is not an analysis.
- **PCA and PRA point at each other**: each critical function has one row in both. Online banking critical with its ledger at a cloud provider → the PRA states backup frequency for that ledger, where the copy sits, how restore is proved on a non-source system, and what happens if the provider can't meet the RTO (the RTS "alternative").
- **One exercise, filed twice**: ISO exercise record and Art. 11 test record. Never two conflicting RTOs.

## What the plan does not cover
- Art. 11–12 don't start the reporting clocks (DORA Art. 19 + 2025/301). The PCA contains the **trigger** to open the incident file; it isn't the file.
- A yearly continuity test is **not TLPT**, and TLPT doesn't replace the switchover test.

## Pitfalls
- An ISO 22301 certificate excluding the outsourced core.
- Recovering "the data centre" or "priority activities" without the Art. 3(22) function list.
- Backup frequency set by storage cost instead of function criticality.

## Open points
- 2024/1774 business-continuity articles: text is in `texts/eu/`, but not yet checked paragraph by paragraph.
- Some sources for this note are secondary (Streamlex, Advisera).

## Vocabulary
- **PCA / BCP**: plan de continuité d'activité / business continuity plan.
- **PRA / DRP**: plan de reprise d'activité / disaster recovery plan.
- **BCMS**: business continuity management system (ISO 22301).
- **BIA**: business impact analysis.
- **MTD**: maximum tolerable disruption.
- **RTO**: recovery time objective — maximum time to restore a function.
- **RPO**: recovery point objective — maximum acceptable data loss, in time.
- **Switchover**: moving operations from primary to redundant infrastructure.
- **Segregated restore**: restoring on systems isolated from the compromised source.
