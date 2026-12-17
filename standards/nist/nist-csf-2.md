---
title: NIST Cybersecurity Framework (CSF) 2.0 — functions, categories, profiles and tiers
domain: standard
jurisdiction: US (used internationally)
source: NIST CSWP 29, "The NIST Cybersecurity Framework (CSF) 2.0", 26 February 2024 — https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf
version: CSF 2.0 (CSWP 29) of 26 February 2024; read 2026-12-17
last_reviewed: 2026-12-17
verification: partial   # official NIST source, not stored — see VERIFICATION.md
tags: [nist, csf, csf-2, govern, framework, profiles, tiers, mapping]
---

# NIST CSF 2.0

## In one sentence
A voluntary, outcome-based framework that sorts cybersecurity into **six functions** — **Govern**, Identify, Protect, Detect, Respond, Recover — and **22 categories**, with **profiles** to describe current and target state and **tiers** to describe rigour.

## Who it applies to
Any organisation, any size or sector. Version 2.0 drops the old title "Framework for Improving Critical Infrastructure Cybersecurity". It is not law in the EU; banks use it as a common language and for benchmarking.

## Key elements

### Core — functions and categories
| Function | Categories |
|---|---|
| **GOVERN (GV)** — set, communicate and monitor strategy, expectations and policy | GV.OC organisational context · GV.RM risk management strategy · GV.RR roles, responsibilities and authorities · GV.PO policy · GV.OV oversight · GV.SC cybersecurity supply chain risk management |
| **IDENTIFY (ID)** — understand current risks | ID.AM asset management · ID.RA risk assessment · ID.IM improvement |
| **PROTECT (PR)** — safeguards | PR.AA identity management, authentication and access control · PR.AT awareness and training · PR.DS data security · PR.PS platform security · PR.IR technology infrastructure resilience |
| **DETECT (DE)** — find and analyse attacks | DE.CM continuous monitoring · DE.AE adverse event analysis |
| **RESPOND (RS)** — act on incidents | RS.MA incident management · RS.AN incident analysis · RS.CO incident response reporting and communication · RS.MI incident mitigation |
| **RECOVER (RC)** — restore | RC.RP incident recovery plan execution · RC.CO incident recovery communication |

Categories break down into subcategories (outcomes). Some 1.1 subcategories were moved, so numbering has gaps.

### Profiles and tiers
- **Organisational profiles**: a **current** profile and a **target** profile; the gap drives the action plan. **Community profiles** are shared baselines for a sector or use case.
- **Tiers**: 1 Partial · 2 Risk Informed · 3 Repeatable · 4 Adaptive — rigour of governance and management practices, not a maturity score to certify.

### What changed from 1.1
- New **GOVERN** function (governance and supply-chain risk brought to the top).
- Scope widened to all organisations, not only critical infrastructure.

## What an auditor / regulator expects
CSF itself is not audited in the EU. It is useful as a **crosswalk hub**: DORA Art. 5–6 and NIS2 Art. 20 map well to GOVERN; DORA Art. 28–30 and NIS2 Art. 21(2)(d) to GV.SC; DORA incident reporting to RS.CO.

## Practice
A bank's security team builds a current and target profile with CSF categories, then maps each gap to the DORA or NIS2 article that makes it mandatory. Board reporting by function (GV, ID, PR, DE, RS, RC) is easy to read.

## Pitfalls
- Presenting a CSF tier as compliance evidence for DORA: the regulator asks for DORA's own requirements.
- Using 1.1 category codes (e.g. PR.AC) in 2.0 work: they were reorganised (now PR.AA).

## Related
- `nist-ai-rmf.md` · `../iso-27001/iso-27001-overview.md` · `../../mappings/dora-iso-27001-crosswalk.md`

## Vocabulary
- **Function / category / subcategory**: the three levels of the CSF Core, from broad to specific outcomes.
- **Profile**: description of current or target outcomes for an organisation.
- **Tier**: how rigorous cybersecurity risk governance and management are.
- **C-SCRM**: cybersecurity supply chain risk management (GV.SC).
