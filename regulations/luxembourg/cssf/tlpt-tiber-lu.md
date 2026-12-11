---
title: TLPT in Luxembourg — DORA threat-led penetration testing and TIBER-LU (BCL–CSSF)
domain: guidance
jurisdiction: EU, Luxembourg
source: DORA Art. 26–27, 46 (texts/eu/dora/) ; Delegated Regulation (EU) 2025/1190 — texts/eu/dora-rts-tlpt-2025-1190/ ; TIBER-LU Implementation Document (20.06.2025) — https://www.cssf.lu/wp-content/uploads/TIBER-LU_Implementation_Guide.pdf ; CSSF page "ICT and cyber risk – for DORA entities"
version: DORA Art. 26, RTS 2025/1190 and TIBER-LU Implementation Document (20.06.2025) checked word-for-word 2026-12-11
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
- **RTS: Delegated Regulation (EU) 2025/1190** of 13 Feb 2025 (OJ 18 June 2025): identification, internal testers, scope, phases, closure, remediation, mutual recognition — drafted in line with TIBER-EU (checked).

## Who is identified (RTS 2025/1190 Art. 2, checked)
**Presumed in scope** unless the authority's assessment shows a test isn't justified:
- Credit institutions that are **G-SIIs or O-SIIs** (or part of one).
- Payment institutions with payment transactions **> €150 bn** in each of the two preceding years.
- E-money institutions **> €150 bn** payment transactions or **> €40 bn** outstanding e-money in each of those years.
- CSDs and CCPs.
- Trading venues with the highest national market share in a listed instrument class, or **> 5 %** EU share, in each of the two preceding years.
- Insurers only after a two-step filter: subset with GWP **> €1.5 bn**, technical provisions **> €10 bn** and (life or composite) assets **> 3.5 %** of the national total; then required if GWP **> €3 bn**, technical provisions **> €30 bn** or assets **> 10 %**.

**Others**: only after an overall assessment of ICT risk profile and maturity, sector impact and financial-stability concerns (size, cross-border activity, interconnectedness, substitutability, complexity, group ICT sharing, threat landscape, dependence of critical functions on ICT, third-party arrangements, supervisory outcomes, continuity maturity).

## Test cycle (RTS 2025/1190, checked)
1. **Notification** by the TLPT authority → the entity initiates the test.
2. **Preparation**: within **3 months**, project charter and high-level plan, control-team lead, tester type (internal / external / both), communication channels → authority validates → control team set up. **Scope specification within 6 months** of notification.
3. **Threat intelligence**: targeted threat-intelligence report, **approved by the authority**.
4. **Red-team execution**: red-team test plan approved by the control team and the authority; active phase **≥ 12 weeks**, at least **weekly** progress reports. Testers submit the **red-team test report within 4 weeks** of the end of the active phase.
5. **Closure**: blue team informed; tester and blue-team reports; **replay / purple teaming**.
6. **Remediation**: within **8 weeks** of the Art. 12(7) notification, remediation plan and Art. 26(6) documentation to the TLPT authority (and competent authority if different).

**Internal testers** (checked): need TLPT-authority approval; a test lead plus **at least two additional members**, each employed by the entity or an intra-group ICT provider for the **preceding 12 months**; defensive capability must not be impaired. A **mixed** internal–external team counts as an internal-tester test (recital 27).

## Luxembourg set-up (TIBER-LU Implementation Document, 20 June 2025 — checked)
- **TIBER-LU Implementation Document**, 20 June 2025: the TIBER-LU Framework (joint BCL–CSSF, communicated 3 Nov 2021) was revised after DORA (TLPT, 17 Jan 2025) and the revised **TIBER-EU** (ECB, 11 Feb 2025). It **replaces** the earlier Implementation Guide and templates.
- The programme covers **voluntary** and **DORA-mandated** tests; it **adheres to the updated TIBER-EU** documentation, with possible local supplementary guidance published on BCL and CSSF websites.
- In scope: entities **mandated under RTS Art. 9(1)** plus entities **selected by BCL and CSSF** that agree to test voluntarily.
- **TIBER Cyber Team (TCT)**: joint BCL–CSSF authority-side team. Contacts: tiber@cssf.lu, tiber@bcl.lu.
- The entity's **control team** runs the test and is the only party with the full picture during execution; external TI and red-team providers do the intelligence and attack simulation.
- The CSSF is the TLPT authority for entities it supervises (CSSF page "ICT and cyber risk – for DORA entities", not stored).
- For **ECB-supervised significant institutions**, research reported an ECB TIBER-EU SSM implementation guide applies to mandatory TLPT — **not stated in the TIBER-LU document; to verify** against ECB/CSSF sources.

## Authority oversight — who decides what

The **TIBER Cyber Team (TCT)** oversees; it does **not** run the test. The entity (control team) owns planning, risk controls and outcomes. For each test the TCT appoints a **test manager** (and alternate) who acts for the authority.

### Approval and validation gates (RTS 2025/1190 Art. 8–13, checked)

| Deliverable | Authority action | When |
|---|---|---|
| TLPT initiation pack (charter, high-level plan, control-team lead, tester choice, channels, code name) | **Validate** if complete and fit for an effective test | Within 3 months of notification |
| Control-team composition (and changes) | **Validate** if adequate | After initiation |
| Use of internal testers | **Approve** (DORA Art. 27(2)(a)) | Before testing |
| Scope specification | **Management body approves first**, then the authority **approves** | Within 6 months of notification |
| Targeted threat-intelligence report | **Approve** | Before the red-team plan |
| Red-team test plan | **Approve** | Before active testing |
| Changes to the plan (timeline, scope, targets, flags) | **Approve** — control-team lead + test managers | During testing |
| Added or adapted leg-ups | **Approve** — control team + test managers | During testing |
| Measures to continue secretly after detection | **Validate** (test managers) | If detected |
| Limited purple teaming instead of continuing (exceptional risk) | **Prior validation** | Last resort |
| Test summary report (Annex VII; non-sensitive version on request) | **Approve** | Within 8 weeks of the notice that the red- and blue-team reports are complete |
| Remediation plan + Art. 26(6) documentation | To the TLPT authority (and competent authority if different) | Same 8 weeks (Art. 13) |

**Not approval gates (checked):**
- **Risk assessment and risk-management measures**: the control team must **consult** the test managers before testing and **revise** them if the authority finds them inadequate (Art. 8(10)).
- **Red- and blue-team reports**: assessed for completeness against Annexes V and VI; the authority's notice starts the 8-week clock (Art. 12(7)).
- **Weekly progress reports**: monitoring only.
- **Provider selection**: the control team selects and documents compliance; it sends evidence to the test managers **before contracting** and **must not contract** if the authority considers a provider non-compliant (Art. 8(11)).

**Closure (checked):** red-team report within 4 weeks of the end of active testing; **replay and purple teaming within 10 weeks**; mutual feedback between control team, blue team, testers and TI provider — test managers **may** give feedback (Art. 12).

**Cross-border (checked):** host-country TLPT authorities have **20 working days** to decide whether to take part.

### TLPT providers (RTS Art. 7(1), DORA Art. 27, checked)

| Requirement | Threat-intelligence provider | External testers |
|---|---|---|
| Always external? | **Yes** (DORA Art. 27(2)(c), RTS definition) | Yes, by definition |
| CVs and certifications to recognised market standards | ✓ | ✓ |
| Professional indemnity insurance (misconduct, negligence) | ✓ | ✓ |
| References | ≥ **3** | ≥ **5** |
| Team | Manager **5 years** in TI + ≥ 1 member **2 years** | Manager **5 years** + ≥ **2** testers with **2 years** each |
| Previous assignments (combined) | ≥ **3** | ≥ **5** |
| Independence | No simultaneous blue-team or conflicting work for the entity or in-scope third parties; **separated from and not reporting to** the same company's red team | Not employed by a TI provider doing blue-team work for in-scope parties |

- **Exception (Art. 7(2))**: a provider missing some requirements only in exceptional circumstances with documented risk mitigation — the authority can still block contracting.
- No CSSF/BCL approved-vendor list; the TCT doesn't recommend suppliers.

**Certifications — no closed list**
- **RTS Art. 7(1)(a)** (checked): CVs and copies of certifications *appropriate under recognised market standards* — no scheme named.
- **DORA Art. 27(1)** (checked), written for testers: highest suitability and reputability; expertise in TI, pentest and red teaming; **certified by an accreditation body in a Member State or adherence to formal codes of conduct or ethical frameworks**; independent assurance or audit report on risk management of the TLPT (incl. confidentiality and redress); professional indemnity insurance.
- **TIBER-EU service provider procurement guidance 2025** (not stored): recognised TI and OSINT qualifications, possibly generic security or red-team certifications; **deliberately no list of recommended certifications**; review the certification itself, not the badge name. Expects adherence to a professional **code of conduct** — examples: *Code of Conduct for Ethical Security Testers*, *OSIRA Code of Conduct*. Due-diligence questions: EU accreditation or industry body, formal code of conduct, international security/risk certifications.
- Certificates are never enough alone: named individuals, references, experience split, insurance and independence are checked too; copies go to the test managers with the compliance evidence **before** contracting.

### Test manager role and attestation (TIBER-EU 2025, not stored)
- Sector, cyber and project-management experience; must be able to challenge testers; approvals count as **authority decisions**.
- TIBER-EU strongly encourages test-manager roles to be held by people **not** doing day-to-day supervision of that entity.
- The test manager may **refuse TIBER recognition** if the test isn't run properly → no attestation, no mutual recognition.
- **Attestation** (DORA Art. 26(7) for TLPT): issued after the test summary report and remediation plan are approved; records dates, critical functions in and out of scope, entities and third parties involved, internal testers used or not, provider compliance, length of active testing, authorities involved, documents examined.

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
- Signing with a TI provider or red team before the test managers have seen the compliance evidence.
- Treating the risk assessment as "approved" — it is consulted on, and must be revised if the authority disagrees.
- Using the same company for TI and red team without staff separation.

## Open points
- TIBER-LU Implementation Document read but not stored (CSSF/BCL reuse terms not checked) — link in Sources.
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
