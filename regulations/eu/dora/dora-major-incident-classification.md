---
title: DORA — when is an ICT incident "major"? Classification criteria and thresholds (RTS 2024/1772)
domain: regulation
jurisdiction: EU
source: Delegated Regulation (EU) 2024/1772, OJ 25.6.2024 — texts/eu/dora-rts-incident-classification-2024-1772/ ; DORA Art. 18–19
version: OJ text of 25 June 2024; checked word-for-word 2026-12-11
last_reviewed: 2026-12-11
verification: verified   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, incident-classification, major-incident, materiality-thresholds, significant-cyber-threat, rts-2024-1772]
---

# DORA major-incident classification

## In one sentence
An ICT-related incident is **major** — and starts the DORA reporting clock — when it **affects critical services** and either involves a **successful malicious unauthorised access** that may cause data loss, or meets **two or more** other materiality thresholds.

## Who it applies to
All DORA financial entities. The recurring-incident rule does not apply to microenterprises and Art. 16(1) entities.

## The decision rule (Art. 8)

```
Critical services affected? (Art. 6)
   ├─ No  → not major
   └─ Yes → Successful malicious unauthorised access that may result in data losses? (Art. 9(5)(b))
              ├─ Yes → MAJOR
              └─ No  → Two or more other thresholds met (Art. 9(1)–(6))?
                         ├─ Yes → MAJOR
                         └─ No  → not major (but check the recurring rule)
```

**Critical services affected (Art. 6)** — the incident:
- (a) affects ICT services or systems supporting **critical or important functions**; or
- (b) affects financial services requiring **authorisation, registration** or supervision; or
- (c) is a **successful, malicious and unauthorised access** to the entity's network and information systems.

## Materiality thresholds (Art. 9)

| Criterion | Threshold met if… |
|---|---|
| **Clients, counterparts, transactions** (9(1)) | > **10 %** of clients using the service · > **100 000** clients using the service · > **30 %** of financial counterparts · > **10 %** of the daily average **number** of transactions · > **10 %** of the daily average **value** of transactions · **relevant** clients/counterparts (Art. 1(3)) affected |
| **Reputational impact** (9(2)) | Any of: media coverage · repetitive complaints from different clients · likely failure to meet regulatory requirements · likely material loss of clients (Art. 2) |
| **Duration and downtime** (9(3)) | Duration > **24 h** · or service downtime > **2 h** for ICT services supporting critical or important functions |
| **Geographical spread** (9(4)) | Impact in **two or more Member States** (Art. 4) |
| **Data losses** (9(5)) | (a) impact on availability, authenticity, integrity or confidentiality with adverse effect on business objectives or regulatory compliance · (b) successful malicious unauthorised access that may result in data losses |
| **Economic impact** (9(6)) | Costs and losses > **€100 000** (or likely to exceed) |

Estimates are allowed when actual numbers can't be determined (Art. 1(5), 9(1)), based on comparable reference periods.

## How to measure
- **Duration** (Art. 3(1)): from occurrence to resolution; if occurrence unknown, from detection; if it happened before detection, from the first trace in logs. Estimates allowed.
- **Downtime** (Art. 3(2)): from full or partial unavailability to restoration of the pre-incident service level (including delayed services).
- **Economic impact** (Art. 7): sum direct and indirect costs **without deducting recoveries** — expropriated funds, replacement of hardware/software, staff costs, contractual penalties, redress to customers, forgone revenue, communication, advisory/legal/forensic costs. **Exclude** day-to-day costs, post-incident improvements, insurance premiums.

## Recurring incidents (Art. 8(2))
Incidents that are individually not major count as **one major incident** when they:
- occurred **at least twice within 6 months**;
- share the **same apparent root cause**;
- **collectively** meet the major-incident rule.
Assess **monthly**. Not applicable to microenterprises and Art. 16(1) entities.

## Significant cyber threats (Art. 10) — voluntary notification
All three must hold: (a) could affect critical or important functions, other financial entities, third parties or clients; (b) **high probability** of materialisation (vulnerabilities, threat-actor capability and intent, persistence); (c) if materialised, could meet the critical-services criterion, the clients/transactions threshold or the geographical threshold.

## Other points
- **Cross-border relevance** (Art. 11): root cause in another Member State, or significant impact there on clients, branches/group entities, FMIs or third-party providers.
- **GDPR unaffected** (recital 15): a personal data breach still follows GDPR recording and notification rules, separately.

## What an auditor / regulator expects
- A written classification procedure that applies Art. 6, 8 and 9 exactly, with the thresholds encoded (e.g. in the incident tool).
- For each significant incident: the classification worksheet with each criterion, the data used or estimated, and the decision timestamp — the **4 h reporting clock starts at classification**.
- A monthly recurring-incident review record.
- The economic-impact calculation per Art. 7.

## Practice (Luxembourg bank)
- **Ransomware encrypting a server that supports payments**: critical services (6(a), 6(c)) + successful malicious access (9(5)(b)) → **major immediately**, regardless of other thresholds.
- **Online banking down 3 h, 5 % of clients, no attack**: critical services (6(a)) + downtime > 2 h (9(3)(b)) = one threshold → **not major** unless a second one is met (e.g. media coverage → reputational 9(2)).
- **Three short outages of the same API in 5 months** with the same root cause: check whether together they meet the rule → possibly **one major incident**.

## Pitfalls
- Skipping the critical-services gate: without it, nothing is major.
- Counting recoveries against economic impact (Art. 7 says without financial recoveries).
- Measuring duration from detection when logs show an earlier start.
- Forgetting the monthly recurring-incident check.
- Treating classification as a one-off: reclassify as facts emerge; the 4 h clock runs from the moment it becomes major.

## Related
- [DORA intermediate and final reports](dora-intermediate-and-final-reports.md)
- `mappings/incident-reporting-dora-nis2-gdpr-ai-act.md` — reporting clocks once major
- `regulations/eu/dora/dora-overview.md`

## Vocabulary
- **Major ICT-related incident**: an incident meeting Art. 8 of this RTS; must be reported under DORA Art. 19.
- **Critical services**: here, services meeting Art. 6 (critical functions, authorised services, or malicious access).
- **Materiality threshold**: the numeric or qualitative test for each criterion.
- **Financial counterpart**: a financial entity with a contractual arrangement with the reporting entity.
- **Relevant client**: a client whose impact affects the entity's business objectives or market efficiency (Art. 1(3)).
- **Root cause**: the underlying reason for the incident (DORA Art. 20).
- **Significant cyber threat**: a threat meeting Art. 10; notification is voluntary.
