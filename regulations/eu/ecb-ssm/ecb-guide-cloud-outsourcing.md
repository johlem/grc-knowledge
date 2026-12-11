---
title: ECB Guide on outsourcing cloud services to cloud service providers (2025)
domain: supervision
jurisdiction: EU (SSM — significant institutions)
source: ECB Guide on outsourcing cloud services to cloud service providers — texts/ecb/ecb-guide-cloud-outsourcing-2025/
version: Final guide, 2025 (PDF ISBN 978-92-899-7096-9)
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [ecb, ssm, cloud, outsourcing, dora, third-party-risk, exit-strategy, business-continuity, encryption, iam, audit]
---

# ECB Guide on cloud outsourcing

## In one sentence
The guide explains how the ECB expects directly supervised banks to apply **DORA** to cloud outsourcing. It is **not legally binding**, adds **no rules beyond DORA** and its implementing acts, and gives "good practices" the ECB has seen and assessed as adequate.

## Who it applies to
Institutions directly supervised by ECB Banking Supervision (significant institutions). Proportionality follows **DORA Art. 4**. The same expectations apply where a **non-cloud third-party provider relies on cloud** that underpins the bank's critical or important functions ✅.

## Structure and main expectations ✅

| Area | What the ECB expects (DORA basis) |
|---|---|
| **Governance** | Management body keeps ultimate responsibility (Art. 5(2)). Same diligence as if the service stayed in-house (Art. 28(1)). **Ex ante risk assessment** before contracting (Art. 28(4)): controls on both sides, CSP's ability to give information, own skills, sub-outsourcing chains (Art. 29(2)), lock-in, data location, multi-tenancy, price or quality changes in a concentrated market. Reassess concentration risk **regularly**. Cloud strategy consistent with overall strategy and ICT risk appetite (Art. 6(3), 28(2)) |
| **Availability and resilience** | Backups physically and logically segregated, possibly at another CSP or on-premises (Art. 12). BCM covers an **extreme scenario where some or all cloud services are unavailable**. For critical or important functions, an **abrupt CSP discontinuation must not cause disruption beyond the maximum tolerable downtime or data loss** in the BCP. Patterns: multiple data centres in different locations, hybrid cloud, multiple CSPs without shared data centres |
| **Disaster recovery** | Assess the CSP's DR plans and tests; **don't rely only on DR certifications**. Scenarios: component failure, site loss, region loss, partial failure; tested at least yearly (Art. 11(6)(a)). Document and remediate test deficiencies |
| **Data security** | Encryption in transit, at rest and, where feasible, in use (RTS 2024/1774 Art. 6–7). Full key lifecycle, non-obsolete algorithms, keys **unique to the bank**, not shared with other cloud users. A **list of countries** where each type of data may be stored and processed, covering all data, not only personal data. Include cloud assets in the ICT asset inventory (Art. 8(1)) |
| **IAM** | IAM policy extended to cloud, for technical and business users. MFA for privileged users; regular access reviews; real-time tracking of privileged access; logging of the CSP's own access to bank systems and data. Clear segregation of duties for configuration and keys |
| **Exit and termination** | Exit strategy with roles and estimated costs **before go-live** for critical or important functions (Art. 28(8)). Exit plans realistic and feasible (RTS 2024/1773 Art. 10): milestones, tasks, skills, time and cost estimates; at least an in-depth desktop review; **feasibility independently verified** by someone who didn't write the plan. List of qualified alternative providers. Transition period in the contract; notice period long enough for the exit plan. Suggested termination triggers include CSP merger or sale, relocation of head office or data centre, legal changes, and repeated service-level failures |
| **Oversight and audit** | Verification of compliance can be outsourced, but **responsibility cannot** (Art. 6(10)). Use **independent monitoring tools**, not only the CSP's, for critical or important functions. Don't rely solely on third-party audit reports over time (RTS 2024/1773 Art. 8(3)). Internal audit reviews cloud risks regularly (Art. 6(6)). **Joint audits** by several banks are a good practice, with rotating lead |
| **Incidents** | Outsourcing reporting doesn't move responsibility (Art. 19(5)). Contract clauses for incident and monitoring reports detailed enough to identify affected services |

## What an auditor or the JST expects
- An ex ante risk assessment on file for each cloud arrangement, dated before signature.
- Evidence that BCM and exit plans were **tested**, not just written.
- A data-location list and the means to check the CSP respects it.
- Independent monitoring and audit rights actually used, not only SOC 2 or ISO certificates.

## Pitfalls
- Two hot-synced data centres **in the same location** may not be enough for a critical or important function.
- Relying on the CSP's own monitoring dashboards and certifications.
- An exit plan drafted and approved by the same team, never walked through with the staff who would execute it.

## Open points
- Publication date and consultation details come from the ECB press release, not the guide: published **16.7.2025**; the ECB considered all **696 comments from 26 respondents** 🟡 (read, not stored).

## Related
- [SSM supervisory priorities: ICT and cyber](ssm-supervisory-priorities-ict.md)
- [DORA register of information](../dora/dora-register-of-information.md)
- [Data Act: cloud switching](../data-act/data-act-cloud-switching.md)
- [PRA/PCA, DORA and ISO 22301](../../../standards/iso-22301/pra-pca-dora-iso-22301.md)

## Vocabulary
- **CSP**: cloud service provider.
- **IaaS / PaaS / SaaS**: infrastructure, platform or software provided as a cloud service; the customer controls less as you go from IaaS to SaaS.
- **Lock-in**: dependence on a provider that makes exit hard or costly.
- **Multi-tenancy**: several customers sharing the same cloud infrastructure.
- **BCM**: business continuity management.
- **Maximum tolerable downtime**: the longest a function can be unavailable before the impact becomes unacceptable.
- **Ex ante risk assessment**: risk analysis done before signing a contract.
- **Joint audit**: several customers auditing the same provider together.
