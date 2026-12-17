---
title: CSSF circulars implementing DORA in Luxembourg
domain: guidance
jurisdiction: Luxembourg
source: CSSF communiqué of 27 August 2026 — https://www.cssf.lu/en/2026/08/application-of-the-digital-operational-resilience-act-dora-to-third-country-branches-in-luxembourg/
version: Circulars as cited by the CSSF on 27 August 2026; circular pages and the 9 April 2025 communiqué re-checked on cssf.lu 2026-12-17
last_reviewed: 2026-12-17
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [cssf, dora, circulars, luxembourg, third-party-risk, incident-reporting, third-country-branches]
---

# CSSF circulars implementing DORA

## In one sentence
The CSSF circulars that form the Luxembourg practical layer of DORA for supervised entities.

## Who it applies to
Financial entities supervised by the CSSF and in DORA scope; since Circular 26/915, also certain third-country branches.

## Key circulars

| Circular | Subject |
|---|---|
| **CSSF 25/882** (9 Apr 2025, as amended by 26/915) | ICT third-party services for DORA entities: notification of planned critical or important arrangements, register of information, plus a chapter keeping 22/806 elements DORA does not cover (see `cssf-22-806-outsourcing-and-professional-secrecy.md`) |
| **CSSF 25/893** (28 May 2025, as amended by 26/915) | Reporting of major ICT-related incidents and significant cyber threats; repealed Circular 21/787 |
| **CSSF 25/892** (28 May 2025, as amended by 26/915) | Applies the Joint ESA Guidelines **JC 2024 34** on estimating aggregated annual costs and losses of major ICT incidents |
| **CSSF 26/915** (27 Aug 2026) | Extends the DORA circular set to third-country branches whose head office would qualify under DORA Art. 2(1)(a)–(t) in its home country (following a Commission Q&A of 17 Dec 2025) |
| **CSSF 25/880** (9 Apr 2025) | Payment service providers: payment-service-user relationship management (retained EBA Guideline 3.8) and PSP ICT assessment — applies **alongside** DORA |
| **CSSF 25/881** (9 Apr 2025) | Cuts Circular 20/750 back so it no longer overlaps DORA; 20/750 still applies to CSSF entities outside DORA |
| **CSSF 25/883** (9 Apr 2025) | Removes ICT outsourcing from Circular 22/806 for DORA entities; non-ICT business-process outsourcing stays under 22/806 |
| **CSSF 20/750, 22/806** (pre-DORA) | Realigned: for DORA entities, DORA prevails on ICT risk and ICT outsourcing |

## ICT incident reporting to the CSSF — two tracks (per research, CSSF documents not stored)

| Entity | Rule | Channel |
|---|---|---|
| DORA financial entities supervised by the CSSF (credit institutions, investment firms, payment and e-money institutions, fund managers, CSDs, CCPs, CASPs, third-country branches) | **Circular CSSF 25/893** (as amended by 26/915) — 24/847 no longer applies to them | eDesk procedure **"DORA Major ICT-related Incident Notification"** or **S3 API** |
| PSPs under the Law of 10 November 2009 that are **not** DORA entities (the circular names POST Luxembourg) | Same DORA classification and reporting via 25/893, for **all** ICT-related incidents (transition of 6 months from 28 May 2025 has ended) | Same |
| Other CSSF-supervised entities | **Circular CSSF 24/847** (also implemented NIS 1 notification; left in place "until NIS 2 is transposed") | eDesk **"Major ICT-related Incident Notification"** or S3 API |
| Luxembourg **branch of an EU entity** with head office in another Member State | Out of scope of 25/893 → report to the **home** authority | Home authority's channel |

**Under 25/893 (DORA):**
- Deadlines = **RTS 2025/301 Art. 5** (checked in the repo): ≤ 4 h from classification and ≤ 24 h from awareness; intermediate ≤ 72 h after the initial notification; final ≤ 1 month after the latest intermediate. Reminder: **no weekend relief for credit institutions' initial and intermediate reports** (Art. 5(5)).
- Only **major** incidents (RTS 2024/1772); significant cyber threats voluntary, same form.
- Form in three sections (initial / intermediate / final) using the fields of **Implementing Regulation (EU) 2025/302**, submitted in that order. eDesk role **"IT Incident Notifier"**; S3 role **"IT Expert"**.
- **Fallback** if eDesk and S3 are down: email **ictrisksupervision@cssf.lu** within the same deadline, explaining why.
- **29 Sept 2026**: the CSSF asked entities to follow the **ESAs' operational instructions of 16 Sept 2026** plus CSSF supplementary instructions — concrete causes, impact, systems and third parties; **justify any reclassification** from major to non-major; list **all** applicable incident types; describe recovery actions or explain why none.

**Under 24/847 (non-DORA entities):** classify within **24 h of detection** (notify anyway if inconclusive); initial information **≤ 4 h** after classification as major; intermediate **≤ 3 working days**; final **≤ 20 working days** after the intermediate; weekends and bank holidays can push classification and initial notification to the next working day; very serious impact → inform the CSSF as soon as possible, even before the form. Covers successful unauthorised access and major or significant incidents. Replaced Circular 11/504.

Step-by-step eDesk filing: `checklists/cssf-edesk-incident-filing.md`.

**Neither** replaces the GDPR notification to the CNPD (databreach@cnpd.lu, 72 h) — see `regulations/eu/gdpr/gdpr-breach-notification-cnpd.md`.

## What an auditor / regulator expects
- Incident reports filed through the CSSF channel defined in 25/893.
- Third-party arrangements managed per DORA Art. 28–30 and 25/882.
- Annual estimate of major-incident costs and losses per 25/892.

## Practice
A major ICT incident affecting payments at a Luxembourg bank is reported via the **25/893 channel**, not just logged internally. A third-country branch should check 26/915 to confirm whether it is in scope.

## Related
- `regulations/eu/eba-ict-guidelines/eba-ict-guidelines-after-dora.md` · `cssf-22-806-outsourcing-and-professional-secrecy.md`

## Pitfalls
- Relying on 20/750 / 22/806 as the main ICT rulebook for a DORA entity — DORA now prevails.
- Assuming third-country branches are out of scope (settled only in August 2026).

## Open points
- Circular texts are not stored in `texts/`; dates and subjects were re-checked on the circular pages, not the full PDFs (except 25/882 and 25/883, read for `cssf-22-806-outsourcing-and-professional-secrecy.md`).
- **Status of Circular 24/847 after the NIS2 law (in force 10 May 2026)**: on 17 December 2026 the CSSF page still lists 24/847 (5 January 2024) with no repeal or amendment notice — check again before relying on it.

## Vocabulary
- **Circular (CSSF)**: a CSSF publication setting requirements or supervisory expectations for supervised entities.
- **Third-country branch**: a Luxembourg branch of a company headquartered outside the EU.
- **Joint ESA guidelines**: guidelines issued together by EBA, ESMA and EIOPA.
