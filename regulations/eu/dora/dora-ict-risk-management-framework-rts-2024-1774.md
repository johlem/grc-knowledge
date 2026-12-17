---
title: DORA — the ICT risk management framework in detail (Delegated Regulation (EU) 2024/1774)
domain: regulation
jurisdiction: EU
source: Commission Delegated Regulation (EU) 2024/1774, OJ L, 25.6.2024 — texts/eu/dora-rts-ict-risk-2024-1774/ ; DORA Art. 5–16
version: OJ text of 25 June 2024; articles cited below checked word for word 2026-12-17 (a corrigendum of 15 May 2025 is reported by secondary sources and was not checked)
last_reviewed: 2026-12-17
verification: verified   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, ict-risk-management, rts-2024-1774, vulnerability-management, patching, logging, access-control, business-continuity, simplified-framework]
---

# DORA ICT risk management framework — RTS 2024/1774

## In one sentence
The RTS turns DORA's ICT risk chapter (Art. 5–16) into a list of **policies, procedures and concrete controls** — risk methodology, asset management, cryptography, operations, patching, logging, network security, change, access, incident detection, business continuity — plus a lighter version for small entities.

## Who it applies to
- **Title II (Art. 2–27)**: all DORA financial entities except those under the simplified regime.
- **Title III (Art. 28–41)**: the **simplified ICT risk management framework** for the entities of DORA Art. 16(1) (e.g. small and non-interconnected investment firms, exempted payment and e-money institutions, small IORPs).
- **Art. 1**: everything is applied taking into account size, overall risk profile and complexity.

## Structure (Title II)

| Chapter | Articles | Topic |
|---|---|---|
| I — ICT security policies, procedures, protocols and tools | 2–18 | general elements (2), **ICT risk management (3)**, asset management (4–5), encryption and key management (6–7), ICT operations (8), capacity and performance (9), **vulnerability and patch management (10)**, data and system security (11), **logging (12)**, network security (13), information in transit (14), ICT project management (15), acquisition, development and maintenance (16), change management (17), physical and environmental security (18) |
| II — Human resources and access control | 19–21 | HR policy (19), identity management (20), **access control (21)** |
| III — ICT-related incident detection and response | 22–26 | incident management policy (22), anomaly detection (23), **business continuity policy (24)**, **BCP testing (25)**, **response and recovery plans (26)** |
| V — Report on the framework review | 27 | format and content of the review report (DORA Art. 6(5)) |

## Key requirements (checked against the stored text)

### Risk methodology — Art. 3
- Approved **risk tolerance** level for ICT risk (DORA Art. 6(8)(b)).
- Risk assessment procedure identifying vulnerabilities and threats, with **quantitative or qualitative** impact and likelihood indicators.
- Treatment measures to bring risk within tolerance; monitoring their effectiveness.
- **Residual risks**: identified, roles to **accept** those above tolerance, an **inventory of accepted residual risks with justification**, reviewed **at least once a year**.

### Vulnerability and patch management — Art. 10
- **Automated vulnerability scanning** with frequency and scope by asset classification; for assets supporting critical or important functions **at least weekly** (Art. 10(2), second subparagraph).
- Check that ICT providers handle vulnerabilities and report at least the **critical** ones, with statistics and trends.
- **Track third-party libraries, including open source**, used by services supporting critical or important functions; monitor their versions.
- Procedures for **responsible disclosure** of vulnerabilities to clients, counterparties and the public.
- Patch management: automated identification where possible, **emergency** patching procedures, testing, **deadlines** and escalation.

### Logging — Art. 12
- Define events to log, **retention period** (based on business and security objectives and the risk assessment) and protection of log data.
- Log at least: logical and physical **access control and identity management**, capacity, **change**, ICT operations, **network traffic**.
- Protect logs against **tampering, deletion and unauthorised access**; detect **logging failures**; **synchronise clocks** to a documented reliable time source.

### Access control — Art. 21
- Need-to-know, need-to-use, **least privilege**, including remote and emergency access; **segregation of duties**.
- Limit generic and shared accounts; users identifiable at all times.
- Privileged, emergency and admin access on a **need-to-use or ad-hoc basis**; dedicated admin accounts where possible; **automated privileged access management** where feasible and appropriate.
- Access rights reviewed **at least every 6 months** for systems supporting critical or important functions, **at least yearly** for others; withdrawal without undue delay on leaving.
- **Strong authentication** for remote access, privileged access, access to assets supporting critical or important functions and publicly accessible assets.
- Physical access: identification and logging, ad-hoc granting, monitoring, review.

### ICT business continuity — Art. 24–26
- **Policy (Art. 24)**: objectives linked to the **BIA**; scope, limits and exclusions; timeframe; **criteria to activate and deactivate** continuity, response-and-recovery and crisis-communication plans; governance and escalation; alignment with overall BCP (failure scenarios, **RTO and RPO** for critical or important functions); plans for severe disruptions; alignment with communication policies. Extra rules: CCPs (maximum recovery time **≤ 2 hours**, secondary processing site with a distinct geographical risk profile), CSDs (RTO ≤ 2 hours), trading venues (resume trading within or close to 2 hours, data loss close to zero).
- **Testing (Art. 25)**: based on the BIA and the risk assessment; **severe but plausible** scenarios; ICT services from third-party providers where applicable (consider provider insolvency and political risk); for non-micro entities, **switchover** from primary infrastructure to redundant capacity, backups and facilities; challenge assumptions including governance and crisis communication; results documented, deficiencies reported to the **management body**.
- **Response and recovery plans (Art. 26)**: based on the BIA; activation conditions; short- and long-term recovery including **partial recovery**; success criteria. Scenarios to consider: cyber-attacks and switchovers; failure of a critical function or of an ICT provider (incl. insolvency); loss of premises or data centres; failure of ICT assets or communications; unavailability of key staff; climate, natural disasters, pandemics, physical attacks; **insider attacks**; political and social instability (including in the provider's or data location's jurisdiction); **widespread power outages**. Consider **alternative options** when primary recovery measures are not feasible (26(3)).

### Review report — Art. 27
Submitted in a **searchable electronic format**; contents include: context and executive summary of the risk profile; **date of approval by the management body**; reason for the review; review period; responsible function; changes since the last review; findings with severity; remediation measures with dates, tools, owners, resource impact; justification for unremediated gaps and accepted residual risk; planned developments; conclusions; history of past reviews.

## What an auditor / regulator expects
- A documented risk methodology with a **board-approved tolerance** and a **register of accepted residual risks** reviewed yearly.
- Scan evidence showing **weekly** coverage of assets supporting critical or important functions; patch deadlines and exceptions.
- An **SBOM-like inventory** of third-party/open-source libraries for critical services.
- Logging standard listing events, retention and integrity protection; clock synchronisation evidence.
- **Six-monthly access reviews** for critical systems, PAM in place or a justification why not.
- BCP test reports with switchover scenarios and management-body reporting.
- The Art. 6(5) review report in the Art. 27 format.

## Practice
Gap analysis in a bank: map each article of Title II to an internal policy and a control owner. Typical findings: vulnerability scans monthly instead of weekly on critical assets; access recertification yearly for everything (critical systems need 6 months); no inventory of open-source libraries in in-house apps; BCP tests that never switch to the secondary site.

## Pitfalls
- Reading "at least weekly" as patching weekly: Art. 10 requires **scanning** weekly on critical assets; patch deadlines are set by the entity.
- Same review frequency for all access rights (Art. 21(e)(iv) sets two).
- Logs kept but not protected against tampering or deletion (Art. 12(2)(d)).
- No criteria to **deactivate** continuity plans (Art. 24(1)(a)(iv)).

## Related
- `dora-overview.md` · `../../../standards/iso-22301/pra-pca-dora-iso-22301.md` · `../../../mappings/dora-iso-27001-crosswalk.md`

## Vocabulary
- **Risk tolerance**: the level of ICT risk the management body agrees to accept.
- **Residual risk**: risk left after treatment measures.
- **BIA (business impact analysis)**: analysis of the impact of disruptions on activities, used to set RTO and RPO.
- **RTO / RPO**: recovery time objective (how fast to restore) / recovery point objective (how much data may be lost).
- **Switchover**: moving operations from primary to redundant infrastructure.
- **PAM**: privileged access management, tools that control and record administrator access.
- **SBOM**: software bill of materials, list of components and libraries in a piece of software (term not used by the RTS; used here as shorthand for the Art. 10(2)(d) tracking).
- **Simplified framework**: lighter regime of DORA Art. 16 and RTS Title III.
