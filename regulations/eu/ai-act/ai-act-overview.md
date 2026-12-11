---
title: AI Act — overview, dates after the 2026 Digital Omnibus, and the bank angle
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2024/1689, consolidated 02024R1689-20260727 — https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng ; amended by Regulation (EU) 2026/1744 — https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng
version: Consolidated text of 27 July 2026; Art. 27, 73, 113 and Annex III checked against the official text 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [ai-act, high-risk, provider, deployer, fria, digital-omnibus, credit-scoring]
---

# AI Act — Regulation (EU) 2024/1689

## In one sentence
Risk-based EU law on AI systems and general-purpose AI models; obligations depend on your **role** (provider, deployer…) and the **use case**, not on your sector.

## Who it applies to
- Providers, deployers, importers, distributors and other operators, **wherever established**, when the system is placed on the EU market, put into service in the EU, or its output is used in the EU (Art. 2–3).
- A bank is in scope as a **provider** and/or **deployer**, not because it is a bank.
- Entered into force **1 August 2024** (original OJ 12 July 2024). **Use the consolidated text** as amended by **Regulation (EU) 2026/1744** (Digital Omnibus on AI, 8 July 2026, OJ 24 July 2026).

## Application dates (amended Art. 113)

| What | From |
|---|---|
| Chapters I–II (incl. prohibited practices, AI literacy) | 2 Feb 2025 |
| Art. 5(1)(ba)–(bb) and Art. 5(1a)–(1b) (omnibus-added prohibitions) | **2 Dec 2026** |
| Chapter III Section 4, Chapter V (GPAI), Chapter VII, Chapter XII, Art. 78 (except Art. 101) | 2 Aug 2025 |
| Chapter III Sections 1–3 (except Art. 6(5)) — high-risk under Art. 6(2) / **Annex III** | **2 Dec 2027** |
| Chapter III Sections 1–3 — high-risk under Art. 6(1) / **Annex I** | **2 Aug 2028** |
| Articles 102–110 (amendments to other Union acts) | 27 Jul 2026 |
| Everything else, incl. Chapter IX (Art. 73 serious-incident reporting) | 2 Aug 2026 |
| High-risk systems intended for public authorities (Art. 111) | 2 Aug 2030 |

The general date is still stated as 2 August 2026, but the original high-risk timetable (2 Aug 2026 / 2 Aug 2027) is **superseded** on the points above.

## Key requirements
- **Art. 5** — prohibited practices.
- **Art. 6** — high-risk: safety component under Annex I legislation, or an Annex III use case not caught by the Art. 6(3) derogation. Banking/insurance use cases sit in **Annex III point 5(b)** (creditworthiness or credit score of natural persons, **fraud detection excluded**) and **5(c)** (risk assessment and pricing for life and health insurance) — confirmed in the consolidated text.
- **High-risk provider duties:** risk-management system across the lifecycle (Art. 9); data governance (Art. 10); technical documentation, Annex IV (Art. 11); logging (Art. 12); transparency and instructions for use (Art. 13); human oversight (Art. 14); accuracy, robustness, cybersecurity (Art. 15); QMS (Art. 17); keep documentation **10 years** (Art. 18); conformity assessment before placing on the market (Art. 43); EU database registration where Art. 49 requires.
- **Deployer duties (Art. 26):** follow instructions, assign human oversight, control input data, monitor.
- **Art. 27 — fundamental-rights impact assessment (FRIA)** before deployment for certain deployers, including those of Annex III points 5(b)–(c) systems — the banking/insurance hook (recital 96).
- **Art. 73** — serious-incident reporting by providers: immediately once a causal link (or its reasonable likelihood) is established; at the latest **15 days**; **2 days** for a widespread infringement or an Art. 3(49)(b) incident; **10 days** if a person died (Art. 73(4)); an incomplete initial report is allowed (Art. 73(5)).
- **Chapter V (Art. 51–55)** — GPAI models, extra duties for systemic-risk models.

## Commission guidelines on high-risk classification (draft)
> ⚠️ **Draft, not adopted.** Art. 6(5) required guidelines by 2 Feb 2026; the Commission published a **draft on 19 May 2026** (feedback until 23 July 2026). Guidance only — the Act prevails. Sources: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/library/draft-commission-guidelines-classification-high-risk-ai-systems), [AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/guidelines-classification-high-risk-ai-systems).

- **Annex III 5(b) — two distinct uses**, either is enough: evaluating the **creditworthiness** of natural persons, or establishing their **credit score**. In scope: a score from payment behaviour and income used for consumer credit or a mortgage; a credit-agency score shared with a third party deciding on a loan, housing, healthcare or telecoms. The deployer need not be the party that uses the score.
- **Out of 5(b)**: tools that only help an applicant prepare a credit file without taking part in the formal assessment; post-grant monitoring of credit exposures for internal prudential purposes; assessment of **companies on business data only**, where the system is not intended to evaluate a natural person's personal finances.
- **Fraud-detection exception — read narrowly**: fraud detection must be the **main** intended use. Then the system is outside 5(b) even if its output later feeds a credit assessment (example: detecting forged or altered ID documents, income or bank statements).
- **AML/CFT is not the fraud exception**: outside 5(b) only if its intended use does not include creditworthiness assessment; if functionally linked to and intended for creditworthiness or credit scoring → **high-risk under 5(b)**.
- **5(c)** (life and health insurance) has **no** fraud exception.
- **Art. 6(3)** is a filter for Annex III systems only; the provider's assessment, documented before placing on the market; **not available if the system profiles natural persons** (a profiling 5(b) system stays high-risk).

## What an auditor / regulator expects
- A written **role and risk classification** (prohibited / high-risk / transparency-only / GPAI), with any Art. 6(3) derogation reasoned.
- High-risk provider: risk-management file, data-governance records, Annex IV documentation, logs, instructions for use, oversight design, QMS, conformity-assessment decision, EU database registration, 10-year retention.
- Bank as deployer: provider instructions, oversight assignment, input-data controls, monitoring records, FRIA before use where Art. 27 applies.
- Serious-incident criteria and a reporting clock.

## Practice (Luxembourg bank)
- An **in-house credit-scoring model** for consumer credit is the classic Annex III case: the bank is **provider and deployer**; Chapter III Sections 1–3 duties apply from **2 December 2027**. Prohibited practices already apply.
- A **vendor scorecard** the bank only deploys still triggers deployer duties, and Art. 27 if the annex point matches.
- DORA still governs the ICT platform the model runs on; the AI Act governs the model itself.

## Pitfalls
- Claiming the fraud-detection exception for a model whose main purpose is credit decisioning, or for AML/CFT tooling linked to credit scoring (draft guidelines: still 5(b)).
- Citing the 12 July 2024 OJ dates for high-risk duties — the omnibus moved them.
- "We use AI" is not a compliance status: classification is per role and use case.
- Systems already on the market are not frozen unless Art. 111 conditions hold; a significant change brings the rules forward.
- The omnibus amended more than dates.

## Open points
- GPAI transition for models placed before 2 Aug 2025 (Art. 111(3) original: until 2 Aug 2027): re-check in the consolidated text.
- Luxembourg authorities: **bill no. 8476** (not yet law) designates the CNPD as default market-surveillance authority and the **CSSF** for AI placed on the market, put into service or used by entities it supervises — see `regulations/luxembourg/national-law/ai-act-bill-8476.md`.

## Vocabulary
- **Provider**: develops an AI system (or has it developed) and places it on the market under its own name.
- **Deployer**: uses an AI system under its authority in a professional context.
- **Operator**: umbrella term for provider, deployer, importer, distributor, etc.
- **Intended purpose**: the use the provider designed the system for.
- **High-risk AI system**: a system under Art. 6 (Annex I or Annex III) subject to Chapter III.
- **Annex I / Annex III**: Annex I lists product-safety legislation; Annex III lists high-risk use cases.
- **GPAI model**: general-purpose AI model (e.g. a large language model).
- **Systemic risk**: GPAI models with high-impact capabilities, with extra duties.
- **Conformity assessment**: procedure showing a high-risk system meets the requirements before market placement.
- **QMS**: quality management system.
- **FRIA**: fundamental-rights impact assessment (Art. 27).
- **Serious incident**: an incident causing death, serious harm, serious disruption of critical infrastructure, or breach of fundamental rights.
- **Digital Omnibus on AI**: Regulation (EU) 2026/1744, which amended the AI Act.
