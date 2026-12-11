---
title: TLPT in Luxembourg — DORA threat-led penetration testing and TIBER-LU (BCL–CSSF)
domain: guidance
jurisdiction: EU, Luxembourg
source: DORA Art. 26–27, 46 (texts/eu/dora/) ; Delegated Regulation (EU) 2025/1190 — https://eur-lex.europa.eu/eli/reg_del/2025/1190/oj/eng ; TIBER-LU Implementation Document (20.06.2025) — https://www.cssf.lu/wp-content/uploads/TIBER-LU_Implementation_Guide.pdf ; CSSF page "ICT and cyber risk – for DORA entities"
version: DORA Art. 26 checked word-for-word 2026-12-11; RTS 2025/1190 and TIBER-LU from research (not stored)
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, tlpt, tiber-lu, tiber-eu, red-team, cssf, bcl, rts-2025-1190]
---

# TLPT in Luxembourg — DORA and TIBER-LU

## In one sentence
Luxembourg runs threat-led penetration testing as a **joint BCL–CSSF programme**: the **CSSF** is the DORA TLPT authority for entities it supervises, and mandatory DORA tests and voluntary TIBER-LU tests follow the revised **TIBER-EU** framework.

## Who it applies to
- **Mandatory (DORA)**: financial entities **identified** and **notified** by the TLPT authority. There is **no published list**.
- **Voluntary (TIBER-LU)**: entities selected by the BCL and CSSF that agree to test — not limited to the DORA list.

## Legal basis (checked)
- **DORA Art. 26(1)**: identified entities carry out TLPT **at least every 3 years**.
- **Art. 26(6)**: after testing, once reports and remediation plans are agreed, the entity (and external testers) give the TLPT authority a **summary of findings, the remediation plans and documentation** showing the TLPT was conducted per requirements.
- **Art. 26(8)**: when internal testers are used, **external testers every three tests**; **significant credit institutions use only external testers** (Art. 27(1)(a)–(e)).
- **Art. 27**: tester requirements (suitability, reputation, independence, insurance, certifications).
- **RTS: Delegated Regulation (EU) 2025/1190** (adopted 13 Feb 2025, OJ 18 June 2025): identification, internal testers, scope, phases, closure, remediation, mutual recognition — drafted in line with TIBER-EU (not yet stored).

## Who is identified (RTS 2025/1190 Art. 2, per research)
**Presumed in scope** unless the authority's assessment shows a test isn't justified:
- Credit institutions that are **G-SIIs or O-SIIs** (or part of one).
- Payment institutions with payment transactions **> €150 bn** in each of the two preceding years.
- E-money institutions **> €150 bn** payment transactions or **> €40 bn** outstanding e-money in each of those years.
- CSDs and CCPs.
- Trading venues with the highest national market share in a listed instrument class, or **> 5 %** EU share, in each of the two preceding years.
- Insurers only after a two-step size filter (GWP, technical provisions, assets).

**Others**: only after an overall assessment of ICT risk profile and maturity, sector impact and financial-stability concerns (size, cross-border activity, interconnectedness, substitutability, complexity, group ICT sharing, threat landscape, dependence of critical functions on ICT, third-party arrangements, supervisory outcomes, continuity maturity).

## Test cycle (RTS 2025/1190, per research)
1. **Notification** by the TLPT authority → the entity initiates the test.
2. **Preparation**: within **3 months**, project charter and high-level plan, control-team lead, tester type (internal / external / both), communication channels → authority validates → control team set up. **Scope specification within 6 months** of notification.
3. **Threat intelligence**: targeted threat-intelligence report, **approved by the authority**.
4. **Red-team execution**: red-team test plan approved by the control team and the authority; active phase **≥ 12 weeks**, at least **weekly** progress reports.
5. **Closure**: blue team informed; tester and blue-team reports; **replay / purple teaming**.
6. **Remediation**: within **8 weeks** of the closure notification, remediation plan and Art. 26(6) documentation to the TLPT authority (and competent authority if different).

**Internal testers** (per research): need TLPT-authority approval; a test lead plus at least two members, each employed by the entity or an intra-group ICT provider for the preceding 12 months; defensive capability must not be impaired. A **mixed** internal–external team counts as an internal-tester test.

## Luxembourg set-up (per research)
- **TIBER-LU Implementation Document**, 20 June 2025, replaces the earlier Implementation Guide and templates; adoption by CSSF and BCL originally 3 Nov 2021.
- **TIBER Cyber Team (TCT)**: joint BCL–CSSF authority-side team. Contacts: tiber@cssf.lu, tiber@bcl.lu.
- The entity's **control team** runs the test and is the only party with the full picture during execution; external TI and red-team providers do the intelligence and attack simulation.
- No national interval different from DORA's 3 years.
- For **ECB-supervised significant institutions**, research reports the ECB's TIBER-EU SSM implementation applies to mandatory TLPT — **to verify**.

## What an auditor / regulator expects
- If notified: the notification, the preparation pack (charter, control team, tester choice), scope specification, approved TI report and red-team plan, closure reports, purple-team record, remediation plan within 8 weeks, Art. 26(6) documentation, and the attestation.
- Tester due diligence against DORA Art. 27; for internal testers, authority approval and the RTS conditions.
- If **not** notified: the ordinary digital operational resilience testing programme (Art. 24–25) — not a TLPT nobody asked for.

## Pitfalls
- Assuming every bank must run TLPT: only **identified and notified** entities.
- Treating a yearly pentest or continuity test as TLPT (or the reverse).
- Using internal testers without approval, or not switching to external testers every three tests; significant credit institutions: external only.
- Letting the blue team learn about the test early.
- Missing the 8-week remediation deadline after closure.

## Open points
- RTS 2025/1190 and the TIBER-LU Implementation Document are not stored: thresholds, timelines and internal-tester rules are from research.
- Role of the ECB TIBER-EU SSM guide for Luxembourg significant institutions: to confirm.

## Related
- `regulations/eu/dora/dora-overview.md` — testing pillar
- `checklists/audit-checklists-luxembourg-bank.md`

## Vocabulary
- **TLPT**: threat-led penetration testing — intelligence-led red-team test on live production systems.
- **TIBER-EU / TIBER-LU**: European framework for threat intelligence-based ethical red teaming / its Luxembourg implementation.
- **TLPT authority**: authority designated to run TLPT matters (CSSF in Luxembourg for its supervised entities).
- **TCT**: TIBER Cyber Team (BCL–CSSF).
- **Control team**: small group at the entity that manages the test and keeps it secret.
- **Blue team**: the entity's defenders, not told about the test.
- **Purple teaming / replay**: red and blue teams reviewing the attack together after the test.
- **G-SII / O-SII**: global / other systemically important institution.
- **BCL**: Banque centrale du Luxembourg.
