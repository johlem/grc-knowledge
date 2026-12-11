---
title: Data Act — cloud switching and security for a bank as cloud customer
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2023/2854 — https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng
version: Art. 25, 29, 30(1), 32, 50 checked against texts/eu/data-act/ on 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [data-act, cloud-switching, egress-fees, exit, dora, third-party-risk]
---

# Data Act — cloud switching

## In one sentence
Regulation (EU) 2023/2854 gives cloud customers contractual **switching** rights against data-processing service providers; for a bank it is the legal counterpart of the DORA **exit plan**, not a substitute.

## Who it applies to
In force 11 Jan 2024, applies from **12 Sept 2025**. For a bank, mainly **Chapter VI** (as customer of cloud / data-processing services) and Chapter VII — not the connected-product rules.

## Key requirements
- **Switching charges** (incl. egress): may be reduced until **11 Jan 2027**, **prohibited from 12 Jan 2027**. Standard service fees and early-termination penalties are not switching charges.
- Security during switching: high level of security during transfer and retrieval; the provider isn't required to compromise service security or integrity to switch.
- **Chapter VII**: providers take technical, organisational and legal measures against unlawful **international governmental access** to non-personal data held in the EU. Personal data stay under the GDPR.
- Contract mechanics (Art. 25, checked): maximum **notice** to start switching **≤ two months**; mandatory maximum **transitional period of 30 calendar days**; **minimum data-retrieval period of at least 30 calendar days** after the transitional period. Export in a structured machine-readable format where Art. 30(5) applies (not re-checked). **Functional equivalence** (Art. 30(1)) is an obligation for infrastructure-type providers, not every SaaS.

## What an auditor / regulator expects
The cloud contract marked against Art. 23–32; the exit test in the PRA; a note of which data are personal (outside Art. 32).

## Practice (Luxembourg bank)
Use **one clause set** combining DORA Art. 28/30 exit requirements and Data Act switching mechanics, with no security drop during the move.

## Pitfalls
- Treating the Data Act as the DORA exit plan.
- Expecting functional equivalence from every SaaS tool.
- Assuming every SaaS contract is a "data processing service" — check contract by contract.

## Open points
- Art. 30(5) export wording not re-checked.

## Vocabulary
- **Data processing service**: digital service (cloud, etc.) enabling on-demand access to configurable computing resources.
- **Switching**: moving from one provider to another or to on-premises.
- **Egress charges**: fees for transferring data out of a cloud.
- **Functional equivalence**: achieving the same level of functionality after switching (infrastructure services).
