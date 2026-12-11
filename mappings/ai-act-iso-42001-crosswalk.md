---
title: AI Act ↔ ISO/IEC 42001:2023 internal crosswalk (unofficial)
domain: mapping
jurisdiction: EU, International
source: AI Act consolidated 02024R1689-20260727; ISO/IEC 42001:2023 clause and Annex A identifiers only; Commission Implementing Decision (EU) 2026/2274
version: Analysis as of 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [ai-act, iso-42001, mapping, crosswalk, en-18286, gap-analysis]
---

# AI Act ↔ ISO/IEC 42001 — internal crosswalk

> **Unofficial.** Neither ISO nor the Commission publishes an AI Act-to-42001 map. ISO identifiers only; no ISO text reproduced.

## In one sentence
42001 covers the organisational method; the AI Act's system-level legal duties (classification, Annex IV file, conformity assessment, incident clocks) have no 42001 equivalent.

**Full** = a 42001 system in the same scope evidences the organisational method. **Partial** = theme present, legal content missing. **None** = no equivalent duty.

| AI Act | Duty | ISO/IEC 42001:2023 | Coverage | Gap |
|---|---|---|---|---|
| Art. 2–3 | Role: provider, deployer, importer, distributor | 4.1–4.3 | Partial | Scope must name the legal role per system |
| Art. 4 | AI literacy | 7.2, 7.3 | Partial | No literacy duty sized to the Act |
| Art. 5 | Prohibited practices | 4.2, 8.1 | **None** | A policy is not a prohibition analysis |
| Art. 6, Annex III | High-risk classification incl. Art. 6(3) | 4.3, 6.1 | **None** | No use-case classification, no written derogation |
| Art. 9 | Lifecycle risk management for a high-risk system | 6.1, 8.2, 8.3, A.5, A.6 | Partial | Act requires a continuous system per system, residual risk accepted by the provider |
| Art. 10 | Data governance | A.4, A.7 | Partial | No Art. 10 bias examination, no special-categories rule |
| Art. 11, Annex IV | Technical documentation | 7.5, A.6 | Partial | Documented information ≠ Annex IV file |
| Art. 12 | Automatic logging | A.6 | Partial | No legal retention, no automatic-log duty |
| Art. 13 | Instructions for use | A.8 | Partial | No mandatory Art. 13 content |
| Art. 14 | Human oversight | A.6, A.9 | Partial | No requirement that a person can intervene, override or stop |
| Art. 15 | Accuracy, robustness, cybersecurity | 6.1, A.6 (+ ISO 27001) | Partial | No metric, no adversarial-robustness duty |
| Art. 17 | Provider QMS | Clauses 4–10 | Partial | Closest overlap; legal QMS needs the Art. 17 list. Presumption via **EN 18286**, not 42001 |
| Art. 18 | 10-year documentation retention | 7.5 | **None** | No legal retention period |
| Art. 26 | Deployer duties | A.9, 8.1 | Partial | No "use only per instructions", no Art. 26 input-data control |
| Art. 27 | FRIA before deployment | A.5, 6.1 | Partial | AI impact assessment ≠ Art. 27 FRIA; not timed to before first use |
| Art. 43, 48, 49 | Conformity assessment, CE marking, EU database | — | **None** | Market-access acts |
| Art. 72 | Post-market monitoring | 9.1, A.6 | Partial | No plan in the required form |
| Art. 73 | Serious-incident reporting (15 d / 2 d / 10 d) | A.3, A.8, 10.2 | **None** | No authority, no clocks |
| Art. 51–55 | GPAI models incl. systemic risk | 4.3, 6.1 | **None** | No model-level duties |
| Art. 99 | Fines | — | **None** | — |

## Practice — keep outside the SoA
- System inventory: role, intended purpose, risk class, written Art. 6(3) reason if used.
- Annex IV file, logs, instructions for use for each high-risk system the bank provides.
- Human-oversight design: who can override a credit decision, and proof they can.
- Art. 27 FRIA, done before first use where it applies.
- Conformity assessment, CE marking, EU database registration when applicable.
- Serious-incident procedure with the 15 / 2 / 10-day limits.
- A note that **EN 18286**, not the 42001 certificate, is the harmonised standard for the provider QMS.

## Luxembourg bank
- **In-house credit scoring**: bank is provider and deployer. 42001 holds policy, impact assessment, roles, lifecycle; it doesn't classify (Annex III 5(b)), produce Annex IV or run Art. 73. DORA still governs the platform. Three separate files.
- **Vendor scorecard**: 42001 helps with Art. 26-type oversight, but is insufficient for Art. 27 and for the vendor's Art. 17 QMS.

## Vocabulary
- **SoA**: Statement of Applicability.
- **FRIA**: fundamental-rights impact assessment (Art. 27).
- **Post-market monitoring**: provider's ongoing collection and review of real-world performance data (Art. 72).
- **GPAI**: general-purpose AI model.
