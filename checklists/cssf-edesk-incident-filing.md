---
title: Runbook — filing a major ICT incident with the CSSF in eDesk (DORA 25/893 and 24/847)
domain: guidance
jurisdiction: Luxembourg
source: CSSF "Major ICT-related Incident Notification" user guide — https://www.cssf.lu/wp-content/uploads/Major-ICT-related-Incident-Notification-User-Guide.pdf ; eDesk procedure page — https://www.cssf.lu/en/Document/major-ict-related-incident-notification/ ; Circular CSSF 25/893
version: CSSF user guide published 17 January 2025 (not stored), re-read 2026-12-17
last_reviewed: 2026-12-17
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [cssf, edesk, incident-reporting, dora, circular-25-893, circular-24-847, runbook]
---

# Runbook — filing a major ICT incident in CSSF eDesk

## In one sentence
Classify first, then file the **initial → intermediate → final** sections in eDesk under the right procedure; a saved draft is **not** a notification — only the confirmed **Submit** is.

## Before an incident (set up now)
- [ ] Every person who may file has a working **eDesk account** (connection prerequisites: CSSF *eDesk Authentication User Guide*; the incident user guide itself does not name the authentication provider).
- [ ] The entity's **Advanced User** has given them the eDesk role **IT Incident Notifier** (no extra sign-off). Without it, the procedure isn't visible.
- [ ] If you use the **S3 API** (JSON file): someone has the **IT Expert** role and the integration is tested.
- [ ] The fallback mailbox **ictrisksupervision@cssf.lu** is in the incident procedure (Circular 25/893: use it only if eDesk **and** S3 are down, within the deadline, explaining why).
- [ ] Out-of-hours: since credit institutions get **no weekend relief** for the initial and intermediate reports (RTS 2025/301 Art. 5(5)), at least one notifier is on call.

## During the incident
1. **Classify** against RTS 2024/1772 (`regulations/eu/dora/dora-major-incident-classification.md`). Record the classification time — the **4 h** clock starts there (and ≤ 24 h from awareness). Don't open the form instead of classifying.
2. Sign in to **eDesk** (https://edesk.apps.cssf.lu) → **Access to procedures** → **Advanced search**: `Major ICT`.
3. Open the right procedure:
   - DORA entities and non-DORA PSPs: **"DORA Major ICT-related incident and significant cyber threat notification"** (Circular 25/893).
   - Entities still under 24/847: **"CSSF 24/847 Major ICT-related incident notification"**.
4. Dashboard → **CREATE A NEW DORA INCIDENT REPORT** (or **CREATE A NEW INCIDENT REPORT** for 24/847).
5. **Initial notification** (24/847: *Initial information*): what happened, when detected and classified, contacts, why it is major.
6. Fill all mandatory fields and **save**; check the **Information & validation** side panel (report information, inconsistencies report, actions) — Submit stays greyed out while the form is incomplete or unsaved.
7. **Submit** and **confirm the pop-up**. ✅ This is the filing. Note the time.
8. **Intermediate report** (24/847: *Incident cause, classification and impact*): DORA within **72 h of the initial submission**, even if nothing changed; update on relevant change, when regular activities are recovered, or on CSSF request.
9. **Final report** (24/847: *Root cause, follow up and additional information*): DORA within **one month** of the latest intermediate report, once root cause is known and actual figures replace estimates; review and update earlier sections.
10. Sections must go **in order** — a later one can't be submitted first. **Attachments** (Add on the section; **PDF only**) are sent only when that section is submitted.

## After submission
- The dashboard lists each report with submission dates and channel (eDesk or S3); open it (folder icon / double-click) to consult, update, and **exchange comments with the CSSF** — a comment is sent only with **Publish** (Save keeps a draft) and cannot be edited or deleted afterwards.
- **Significant cyber threats** (DORA, voluntary): separate report with its own dashboard and button **CREATE A NEW SIGNIFICANT CYBER THREAT REPORT**, not the three-phase form; no reclassification option.
- Follow the **CSSF instructions of 29 Sept 2026**: concrete causes, impact, systems and third parties; justify any reclassification to non-major; all applicable incident types; recovery actions or why none.
- In parallel, if personal data is involved: **CNPD** notification within 72 h (`regulations/eu/gdpr/gdpr-breach-notification-cnpd.md`).

## Pitfalls
- Saved draft ≠ notification.
- Nobody on call with the IT Incident Notifier role at the weekend.
- Starting with the intermediate section, or attaching files to a section you don't submit.
- Using the 24/847 procedure as a DORA entity (or the reverse).
- Forgetting the client notice where clients' financial interests are affected (DORA Art. 19(3)).

## See also
- [DORA intermediate and final reports: content and fields 3.x / 4.x](../regulations/eu/dora/dora-intermediate-and-final-reports.md)

## Vocabulary
- **eDesk**: CSSF online portal for supervised entities.
- **eDesk Authentication User Guide**: CSSF guide with the connection prerequisites for eDesk.
- **Advanced User**: entity administrator in eDesk who assigns roles.
- **S3 API**: CSSF machine-to-machine channel (JSON files).
