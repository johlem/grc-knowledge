---
title: ISO/IEC 42001:2023 — AI management system, and what it is not
domain: standard
jurisdiction: International (with EU AI Act angle)
source: ISO catalogue — https://www.iso.org/standard/42001 ; AI Act consolidated 02024R1689-20260727 Art. 17, 40 ; Commission Implementing Decision (EU) 2026/2274 — texts/eu/ai-act-harmonised-standards-decision-2026-2274/
version: Edition 1, published December 2023; read 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [iso-42001, aims, ai-act, en-18286, harmonised-standard, qms]
---

# ISO/IEC 42001:2023

## In one sentence
The voluntary international standard for an **AI management system (AIMS)**; it organises how a company governs AI, but it is **not** a route to AI Act conformity and does not replace classification, technical documentation or CE marking.

## Who it applies to
Any organisation that develops, provides or uses AI systems and chooses to use it. Full title: *Information technology — Artificial intelligence — Management system*. Published December 2023 (stage 60.00 on 2 Dec 2023). Certification is optional.

## Key requirements (structure only)
- **Clauses 4–10**: context and scope, leadership and AI policy, planning, support, operation, performance evaluation, improvement.
- Planning includes an **AI risk assessment**, **risk treatment**, an **AI system impact assessment** and a **Statement of Applicability**.
- **Annex A** (normative): reference controls grouped A.2–A.10 — policy, organisation, resources, impact, lifecycle, data, information to interested parties, use, third parties. **Annex B**: implementation guidance.
- Not every Annex A control must apply; inclusions and exclusions are justified in the SoA.
- ISO text is copyrighted: **don't cite control titles from this note in an audit file** — use a licensed copy.

## What it is not (AI Act)
- **Presumption of conformity** (AI Act Art. 40) only comes from **harmonised standards** cited in the Official Journal, and only for what they cover.
- **Commission Implementing Decision (EU) 2026/2274** of 12 Oct 2026 (OJ 14 Oct 2026) — checked — publishes the reference of **EN 18286:2026** *Artificial intelligence — Quality management system for EU AI Act regulatory purposes* — for the provider QMS, incl. post-market monitoring. **The presumption does not attach to an ISO/IEC 42001 certificate.**
- Art. 17 (provider QMS) is in Chapter III Section 3: applies from **2 Dec 2027** (Annex III) / **2 Aug 2028** (Annex I). EN 18286 can be used earlier; it does not pull the legal duty forward.

## What an auditor expects
Certification auditor: AIMS scope, AI policy, risk and impact assessments, SoA with justified exclusions, operating evidence, internal audit, management review, corrective action.

## Practice (Luxembourg bank)
42001 can hold the AI policy, impact assessments, roles and lifecycle records. It does **not** classify a credit-scoring model under Annex III, produce the Annex IV file, or start the Art. 73 clock. See `mappings/ai-act-iso-42001-crosswalk.md` and `templates/ai-system-classification-worksheet.md`.

## Pitfalls
- Presenting a 42001 certificate as AI Act compliance.
- Asking a vendor for a 42001 certificate instead of the Art. 13 instructions for use.
- Confusing EN 18286 (harmonised, AI Act QMS) with ISO/IEC 42001 (voluntary AIMS).

## Open points
- The EN 18286 standard itself is sold by CEN/national bodies; only its citation was checked.

## Vocabulary
- **AIMS**: AI management system.
- **AI system impact assessment**: ISO 42001 assessment of an AI system's effects on people and society — not the AI Act Art. 27 FRIA.
- **Harmonised standard**: European standard cited in the OJ that gives a presumption of conformity with an EU law.
- **Presumption of conformity**: compliance with the standard is presumed to meet the matching legal requirements.
- **EN 18286**: harmonised standard for the AI Act provider QMS.
- **CE marking**: mark showing a product meets EU requirements after conformity assessment.
