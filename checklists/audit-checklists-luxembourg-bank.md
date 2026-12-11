---
title: Audit checklists — DORA, NIS2, AI Act, ISO 27001 (Luxembourg bank)
domain: guidance
jurisdiction: EU, Luxembourg, International
source: DORA; Delegated Regulations 2024/1772, 2025/301; ITS 2024/2956; Circulars CSSF 25/882, 25/892, 25/893; NIS2 Art. 4, 20, 21, 23; AI Act Art. 6, 9–17, 26, 27, 73; ISO/IEC 27001:2022 (structure only)
version: Working checklists as of 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [audit, checklist, evidence, dora, nis2, ai-act, iso-27001, cssf-inspection]
---

# Audit checklists

> Working checklists, not a published CSSF questionnaire, not legal advice. A "yes" without the named file does not pass.

## In one sentence
For each regime: the evidence to show and the questions an inspector or auditor will ask.

## DORA

**Show:**
- [ ] Management-body approval of the ICT risk framework, digital operational resilience strategy and risk tolerance, plus training records (Art. 5)
- [ ] The framework, the independent control function, the last internal audit of the framework (Art. 6)
- [ ] Asset and dependency map marked with critical or important functions (Art. 3(22))
- [ ] Policies **and operating evidence** for protection, detection, response, backup, restoration (Art. 8–12); changes after the last incident or test (Art. 13)
- [ ] Classification procedure against 2024/1772 and **one complete major-incident file** (initial, intermediate, final) meeting 2025/301 Art. 5 — no weekend relief for a bank's initial/intermediate reports (Art. 5(5))
- [ ] The eDesk submission, or the fallback email to ictrisksupervision@cssf.lu if the portal failed
- [ ] Client notice where clients' financial interests were affected
- [ ] Testing programme; only if identified by the CSSF: TLPT scope approval, tester independence, remediation (Art. 24–27)
- [ ] Register of information in the 15 ITS 2024/2956 templates, incl. intra-group ICT and underpinning subcontractors; last CSSF filing and validation result
- [ ] Art. 30 clauses, exit plans, audit and access rights; professional-secrecy arrangement under Art. 41(2a) of the Law on the financial sector where the provider can see client data (Circular 25/882)
- [ ] Notification made before a planned ICT arrangement supporting a critical or important function took effect

**Inspector will ask:**
- Who approved the ICT risk tolerance, and when was it last reviewed?
- Which functions are critical or important, and which disruption test did you use? (There is no ESA list.)
- Show a non-critical contract that is still in the register.
- Walk the last major incident from detection to the three CSSF reports. Where is the 4 h and 24 h evidence?
- Not designated for TLPT? Show the ordinary testing programme.
- Designated? Show the CSSF notification, preparation pack (3 months), scope (6 months), approved TI report and red-team plan, closure and purple-team record, remediation plan within 8 weeks of closure (RTS 2025/1190), and external testers every three tests if internal testers are used (DORA Art. 26(8)). Show the provider compliance file (RTS Art. 7(1): references, team experience, insurance, independence) sent to the test managers **before** contracting, and the replay/purple-teaming record (within 10 weeks).
- Cloud core-banking provider: LEI, data locations, subcontractors, exit plan, who at the bank is responsible.
- Where is the end-of-day accounting backup if the ledger is outside Luxembourg, and who is the cloud officer if a third party operates the cloud?

## NIS2

**Show:**
- [ ] **Scope memo first**: DORA is the sectoral regime (NIS2 Art. 4, transposed by **Art. 1(8)** of the Law of 5 May 2026 — not Art. 1(5)); the same law makes the CSSF the authority for banking
- If a residual NIS2 duty remains:
- [ ] Management-body approval, oversight, training (Art. 20)
- [ ] Measures mapped to Art. 21(2)(a)–(j)
- [ ] Significant-incident pack able to produce a 24 h early warning, 72 h notification and one-month final report (Art. 23)

**Inspector will ask:**
- Why is this incident a DORA file to the CSSF and not an ILR notification? Show the Art. 4 analysis.
- Which systems are in Art. 21 scope? (All systems used to operate or provide services.)
- Supply-chain assessment for a direct supplier not already in the DORA register?
- Who on the board was trained? Minutes?
- Don't treat Implementing Regulation 2024/2690 or ENISA guidance as binding on a bank.

## AI Act

**Show:**
- [ ] Written role and classification per system: provider/deployer; prohibited / high-risk / transparency-only / GPAI; written reasons if Art. 6(3) derogation used
- [ ] For credit scoring: reliance on **Annex III point 5(b)** (creditworthiness / credit score of natural persons, fraud detection excluded); insurance: **5(c)** (life and health)
- [ ] High-risk provider: Art. 9 risk file, data governance, Annex IV documentation, logs, instructions for use, human-oversight design, QMS, conformity assessment, 10-year retention
- [ ] Deployer: provider instructions, named overseers, input-data controls, monitoring, **FRIA before use** where Art. 27 applies (5(b) and 5(c) deployers)
- [ ] Serious-incident rule (Art. 73): 15 days outer limit; 2 days for widespread infringement or Art. 3(49)(b); 10 days if a person died; incomplete initial report allowed

**Inspector will ask:**
- Provider, deployer, or both for this scorecard?
- Intended purpose, and which Annex III point?
- If you rely on the fraud-detection exception: show fraud detection is the **main** intended use; AML/CFT tooling linked to credit scoring is still 5(b) (Commission draft guidelines, May 2026, para. 307–309).
- If you claim the credit model is out of 5(b) because it serves only non-essential services (e.g. margin credit) or only pricing: show it in the intended purpose and the documentation (para. 300, 304–305).
- Show that a human can override the credit decision, and name that person.
- Why was this outage not an Art. 73 report? If it was: causal-link note and the clock.
- Don't answer with the ISO certificate or the DORA framework — they don't classify the model.

## ISO/IEC 27001:2022 (certification audit, not a CSSF inspection)

**Show:**
- [ ] Scope, risk assessment, treatment plan
- [ ] Statement of Applicability with a reason for every exclusion
- [ ] Operating evidence for included controls
- [ ] Competence records, last internal audit, last management review, open corrective actions

**Auditor will ask:** does the scope include the systems supporting critical or important functions, or only a subsidiary?
**The CSSF will then ask:** where are the register, the major-incident file, and the TLPT file if designated? The certificate is not that evidence.

## What fails all four
- A policy with no operating record.
- A scope that omits the outsourced core.
- One incident ticket used as the CSSF, CNPD and AI Act file.
- An ISO exclusion treated as a DORA waiver.

## Vocabulary
- **Operating evidence**: records showing a control actually runs (logs, tickets, reports), not just that a policy exists.
- **FRIA**: fundamental-rights impact assessment (AI Act Art. 27).
- **QMS**: quality management system.
- **Scope memo**: a written analysis of which laws apply and why.
- **Law on the financial sector**: Luxembourg law of 5 April 1993; Art. 41 covers professional secrecy.
