---
title: The Digital Omnibus — AI part adopted (Regulation (EU) 2026/1744) and data/cyber part still a proposal (COM(2025) 837)
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2026/1744 of 8 July 2026, OJ L, 24.7.2026 — texts/eu/ai-act-digital-omnibus-2026-1744/ ; Commission proposal COM(2025) 837, 19.11.2025, procedure 2025/0360(COD) ; EPRS briefing PE 785.675 (March 2026) ; EP Legislative Train ; Council press release 21.10.2026
version: 2026/1744 checked word for word 2026-12-17; COM(2025) 837 status read 2026-12-17
last_reviewed: 2026-12-17
verification: partial   # AI part verified; data/cyber part from official EU summaries, not stored — see VERIFICATION.md
tags: [digital-omnibus, ai-act, simplification, gdpr, incident-reporting, single-entry-point, nis2, dora, data-act]
---

# The Digital Omnibus

## In one sentence
On 19 November 2025 the Commission proposed two "omnibus" regulations to simplify EU digital rules: the **AI** one is **law** (Regulation (EU) 2026/1744, in force since **27 July 2026**); the **data and cyber** one (COM(2025) 837: GDPR, ePrivacy, Data Act, a single incident-reporting entry point) is **still under negotiation**.

## Who it applies to
- 2026/1744: providers and deployers of AI systems (amends the AI Act), plus aviation (2018/1139) and machinery (2023/1230) rules.
- COM(2025) 837 (if adopted): controllers and processors (GDPR), every entity reporting incidents under NIS2, GDPR, DORA, eIDAS or CER.

## Part 1 — Digital Omnibus on AI: Regulation (EU) 2026/1744 (adopted)
Checked against the stored OJ text:
- **Entry into force**: third day after publication on 24.7.2026 (Art. 4).
- **High-risk dates moved** (new Art. 113, third paragraph, (c)): Chapter III Sections 1–3 apply from **2 December 2027** for Annex III systems (Art. 6(2)) and **2 August 2028** for Annex I product systems (Art. 6(1)). Art. 102–110 apply from 27 July 2026 (new point (d)).
- **New prohibitions** (Art. 5(1)(ba)–(bb), from **2 December 2026**): AI systems that generate or manipulate realistic **intimate or sexually explicit images, video or audio of an identifiable person without explicit consent**, and child sexual abuse material — prohibited for placing on the market only where this is the intended purpose or a foreseeable, reproducible outcome without adequate safeguards (Art. 5(1a)).
- **AI literacy** (Art. 4 replaced): providers and deployers "take measures to support the development of AI literacy" of staff; this "does not require" guaranteeing a specific level for any individual; the Commission and Member States support them.
- **Special categories of personal data for bias detection** (new Art. 4a): providers of high-risk systems may exceptionally process them, under strict conditions (no alternative data, pseudonymisation, access controls, no transfer to other parties, deletion, reasons in the records of processing).
- **Safety components** (new Art. 6(1a)–(1c)): AI used only for non-safety assistance, optimisation, efficiency, automation, convenience or quality control is not a safety component, unless its failure would endanger health and safety.
- **Transition** (Art. 111): legacy high-risk systems are covered only if significantly changed after the application date, but systems for **public authorities** must comply by **2 August 2030**; generative systems placed on the market before 2 August 2026 must meet the Art. 50(2) marking duty by **2 December 2026**.
- Details and bank angle: `../ai-act/ai-act-overview.md`.

## Part 2 — Digital Omnibus (data, privacy, cyber): COM(2025) 837 (proposal)
Commission proposal of 19 November 2025 amending, among others, the GDPR (2016/679), ePrivacy Directive, Data Act (2023/2854), NIS2 (2022/2555) and CER Directive (2022/2557), and repealing the Free Flow of Data Regulation, the P2B Regulation, the Data Governance Act and the Open Data Directive (title of the proposal).

**What the Commission proposed (EPRS briefing, March 2026):**
- A **single-entry point (SEP)** for incident reports, developed and maintained by **ENISA** (building on the CRA single reporting platform), covering notifications under **NIS2, CER, DORA, GDPR and eIDAS**. It changes the **channel**, not the substance of each obligation or the recipients. SEP obligations would apply **18 months** after entry into force (extendable to 24 months).
- **GDPR Art. 33**: notify the supervisory authority only for breaches "likely to result in a **high** risk", within **96 hours** instead of 72.

**Council mandate (21 October 2026, Council press release):** replaces the single EU entry point with a **national entry point in each Member State**, plus an EU-level incident-reporting information point.

**Parliament:** ITRE and LIBE jointly responsible; draft report of 22 June 2026, more than 1 750 amendments tabled (EP Legislative Train). No plenary position when read.

**Nothing in Part 2 applies today**: GDPR breaches still go to the CNPD within **72 hours**; DORA, NIS2 channels are unchanged.

## What an auditor / regulator expects
- AI: inventories and plans updated to the **new dates** of 2026/1744 (do not cite the 2024 OJ dates for high-risk duties).
- Data/cyber: no change yet — keep current incident runbooks.

## Pitfalls
- Saying "the Digital Omnibus changed GDPR breach notification": only the **AI** omnibus is law.
- Reading the SEP as a new reporting duty to ENISA: in the proposal ENISA runs the channel and is not added as a recipient.

## Open points
- Follow procedure 2025/0360(COD) (Parliament position, trilogues). Store the proposal text in `texts/eu/` if the reuse terms allow.

## Related
- `../ai-act/ai-act-overview.md` · `../../../mappings/incident-reporting-dora-nis2-gdpr-ai-act.md` · `../gdpr/gdpr-breach-notification-cnpd.md`

## Vocabulary
- **Omnibus regulation**: one act that amends several existing acts at once.
- **Single-entry point (SEP)**: one portal to file incident notifications due under several laws.
- **Trilogue**: negotiation between Parliament, Council and Commission.
- **CER Directive**: Critical Entities Resilience Directive (EU) 2022/2557.
