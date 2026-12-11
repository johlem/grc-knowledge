---
title: AI system classification worksheet (AI Act role, risk level, Art. 6(3), FRIA)
domain: guidance
jurisdiction: EU
source: AI Act consolidated 02024R1689-20260727 Art. 3, 5, 6, 25, 27, 49, 50, Annex III ; AI Act Service Desk (Art. 6, Art. 27)
version: Checked against the consolidated text 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [ai-act, classification, worksheet, template, fria, article-6-3, high-risk]
---

# AI system classification worksheet

> Fill this in **before build**, not after go-live. It applies Art. 3, 6 and 27; it is not a classification decision and not legal advice. The Commission's Art. 6 guidelines are still a **draft** (published 19 May 2026): use them as guidance only — see the AI Act note.

## 1. Identify the system

| Field | Answer |
|---|---|
| System name and version | |
| Intended purpose (one sentence: what it is meant to do, not what it could do) | |
| Who it is for (internal staff / customers / public / other) | |
| Placed on the market, put into service, or output used in the EU? (No to all three → stop. A local install can still be "put into service") | |
| Date | |
| Person who signs the classification | |

## 2. Role (for this system, not the company)

| Question | Yes / No | Consequence |
|---|---|---|
| You develop it (or have it developed) and place it on the market / put it into service under your name? | | **Provider** (Art. 3) |
| You use it under your authority, professionally? | | **Deployer** |
| You put your name on a system already on the market, substantially modified it, or changed its intended purpose? | | You **become the provider** (Art. 25) — redo this sheet |
| You only run someone else's model without placing that model on the market? | | Not the GPAI model provider; can still be provider/deployer of the **application** |

A local LLM app is often both deployer and provider of the *application*, not of the foundation model.

**Write the intended purpose narrowly and consistently** (instructions, internal docs, any marketing). Draft Commission guidelines (para. 12): a system presented as broadly applicable that does not consistently exclude high-risk uses is deemed to include them — a disclaimer alone doesn't help.

## 3. Risk level — stop at the first hit

| Step | Test | Result |
|---|---|---|
| A | Intended purpose matches an **Art. 5 prohibited practice** (incl. points applying from 2 Dec 2026)? | Yes → **do not build** |
| B | Safety component of an **Annex I** product requiring third-party conformity assessment? | Yes → high-risk **Art. 6(1)**; Art. 6(3) not available; duties from 2 Aug 2028 |
| C | Intended purpose in **Annex III**? Bank-relevant: **5(b)** creditworthiness **or** credit score of natural persons (fraud detection excluded — draft guidelines: only if fraud detection is the **main** intended use; AML/CFT linked to credit scoring stays in 5(b). Out: pricing alone, non-essential services such as securities, margin trading or leisure loans, companies on business data only, owner guaranteeing a company loan, applicant file-preparation tools, complaint handling, post-grant prudential monitoring, collateral valuation); **5(c)** life and health insurance risk assessment and pricing (no fraud exception). Also check biometrics, employment, education, essential public services, law enforcement, migration, justice | Yes → presumptively high-risk **Art. 6(2)** → section 4; duties from 2 Dec 2027 |
| D | GPAI model you place on the market? | Chapter V duties; doesn't by itself make the application high-risk |
| E | None of the above | Not high-risk. Check **Art. 50** transparency (tell people they interact with AI). No Art. 9–15 file, no FRIA |

**Conclusion (one line):** prohibited / high-risk Art. 6(1) / high-risk Art. 6(2) / not high-risk / GPAI only → ______

## 4. Art. 6(3) exception (only if section 3 ended at C)

Not high-risk only if **no significant risk of harm** to health, safety or fundamental rights (incl. not materially influencing the decision) **and** at least one fits:

| Condition | Fits? Evidence |
|---|---|
| (a) Narrow procedural task | |
| (b) Improves the result of a completed human activity | |
| (c) Detects patterns/deviations in prior human decisions, not replacing/influencing them without proper human review | |
| (d) Preparatory task for an Annex III assessment | |

**Per condition (draft guidelines):** (a) sorting, OCR, filing, duplicate or incomplete-form flagging — no ranking, hiding or next-step suggestions; (b) flagging errors in *finalised* human work — not proposing a substantially different solution; (c) analysing *past* decisions for quality assurance — not live cases or staff appraisal; (d) indexing, searching, linking before the assessment, with very low impact on it.

**Examples (AI Act Service Desk, Annex III point 5):** filter applies to a chatbot giving factual answers, report summarisation, translation, speech-to-text summaries — when a human reviews the output. It does **not** apply to a chatbot giving personalised legal answers that drive the decision, or to fraud-flagging that decides further scrutiny.

**Override:** a system that performs **profiling of natural persons** is always high-risk (Art. 6(3), last subparagraph). Profiling = automated processing **of personal data** to **evaluate personal aspects** (all three needed — draft guidelines para. 110–112). A credit score is profiling; a local chatbot that doesn't evaluate people isn't.
If you claim the exception: **document the assessment before** placing on the market / putting into service, **register under Art. 49(2)** and keep it for the authority (Art. 6(4)). A README sentence is not that assessment.

## 5. Fundamental-rights impact assessment (Art. 27)

| # | Question | Yes / No |
|---|---|---|
| 1 | High-risk under **Art. 6(2)** after section 4? (Art. 6(1) systems are outside Art. 27) | |
| 2 | Annex III area other than **point 2** (critical infrastructure, excluded)? | |
| 3 | Body governed by public law, private entity providing public services, **or deployer of Annex III 5(b) or 5(c)**? | |
| 4 | If 1–3 yes: do the FRIA **before first use** — process and intended purpose, period and frequency, people affected, risks of harm (using the provider's Art. 13 instructions), human oversight, measures if risks materialise incl. complaints | |
| 5 | Notify the market-surveillance authority with the AI Office template (unless Art. 46(1) exempts) | |

A **DPIA does not replace** the FRIA: under **Art. 27(4)**, where a DPIA already meets some obligations, the FRIA *complements* it. Update the FRIA when any element changes.

## 6. Worked example (not a decision)
A local LLM app that summarises documents staff already have — no customer scoring, no HR decision, no output sent to clients as the bank's decision → **step E**, if the purpose stays that narrow. Deployer, and provider of the app if put into service under the bank's name. No Art. 6(3) (never in Annex III), no FRIA; Art. 50 may still apply.
Pointed at consumer credit files with output influencing the decision → **reclassify**: step C (5(b)), profiling override blocks Art. 6(3), Art. 27 FRIA before first use.

## 7. Sign-off

| Item | Name and date |
|---|---|
| Classification | |
| Art. 6(3) memo (if used), stored where | |
| FRIA required? | Yes / No |
| If yes, done before first use? | |
| Market-surveillance notification sent? | Yes / No / not required |
| Reopen this sheet if | intended purpose, users, or human-review design changes |

## Vocabulary
- **Intended purpose**: the use the provider designed the system for.
- **Put into service**: first use in the EU for its intended purpose, incl. own use.
- **Substantial modification**: a change not foreseen by the provider that affects compliance or the intended purpose.
- **Profiling**: automated processing to evaluate personal aspects of a natural person (GDPR meaning).
- **FRIA**: fundamental-rights impact assessment.
- **DPIA**: GDPR data protection impact assessment (Art. 35).
