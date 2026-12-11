---
title: DORA — intermediate and final reports of a major ICT incident (RTS 2025/301, ITS 2025/302)
domain: regulation
jurisdiction: EU
source: Delegated Regulation (EU) 2025/301 Art. 3–5 — texts/eu/dora-rts-incident-reporting-2025-301/ ; Delegated Regulation (EU) 2024/1772 Art. 7, 9(6) — texts/eu/dora-rts-incident-classification-2024-1772/ ; Implementing Regulation (EU) 2025/302 Annex I fields 3.x and 4.x (not stored)
version: OJ texts of 20.2.2025 (2025/301) and 25.6.2024 (2024/1772); ITS 2025/302 fields from research, not re-read
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, incident-reporting, intermediate-report, final-report, root-cause, economic-impact, rts-2025-301, its-2025-302, cssf-edesk]
---

# DORA intermediate and final reports

## In one sentence
After the initial notification, a major ICT incident needs an **intermediate report** within **72 h** (even if nothing changed) and a **final report** within **one month** of the latest intermediate report. The minimum content is set by **Art. 3 and 4 of RTS 2025/301** and the fields by **Annex I of ITS 2025/302** (sections 3 and 4).

## Who it applies to
All DORA financial entities that classify an ICT-related incident as major (RTS 2024/1772). In Luxembourg, CSSF-supervised entities file through eDesk. See [CSSF eDesk incident filing](../../../checklists/cssf-edesk-incident-filing.md).

## Timing (RTS 2025/301 Art. 5) ✅

| Report | Deadline | Weekend / bank-holiday relief for a credit institution |
|---|---|---|
| Intermediate | ≤ 72 h from **submission** of the initial notification, even if status or handling has not changed. **Updated** intermediate report without undue delay, and in any case when regular activities are recovered | **No** (Art. 5(5)) |
| Final | ≤ 1 month after the intermediate report, or the **latest updated** intermediate report | Yes: noon of the next working day (Art. 5(4)) |

If a deadline can't be met, inform the competent authority **before the deadline expires** and explain why (Art. 5(3)).

## Intermediate report

### Minimum content (RTS 2025/301 Art. 3) ✅
At least:
- (a) the authority's incident reference code, where applicable
- (b) date and time of occurrence
- (c) date and time regular activities were recovered, where applicable
- (d) how the criteria in Art. 1–8 of RTS 2024/1772 were met
- (e) incident type
- (f) threats and techniques used, where applicable
- (g) affected functional areas and business processes
- (h) affected infrastructure components
- (i) impact on clients' financial interests
- (j) reporting to other authorities
- (k) temporary actions taken or planned to recover
- (l) indicators of compromise, where applicable

### Template fields 3.1–3.35 (ITS 2025/302 Annex I) 🟡
General fields 1.1–1.15 are filled again, with 1.1 = *intermediate report*. Update any initial-notification fields that are no longer accurate. Where exact figures are not available, use estimates and say so.

| Block | Fields | Points to watch |
|---|---|---|
| Identification and timing | 3.1 reference code · 3.2 occurrence (UTC, mandatory; latest occurrence for a recurring incident) · 3.3 recovery (if downtime 3.16 is filled) | |
| Clients, counterparts, transactions | 3.4–3.8 clients and counterparts (number, %, relevant ones hit) · 3.9–3.11 transactions (number, %, value) · 3.12 actual / estimate / no impact | |
| Reputation, duration, geography | 3.13–3.14 reputational impact · 3.15–3.17 duration, downtime, actual or estimate · 3.18–3.19 impact in other EEA Member States | 3.18–3.19 only if the geographical-spread threshold is met |
| Classification and cause | 3.20–3.21 data losses · 3.22 critical services · 3.23–3.24 incident type · 3.25–3.26 threats and techniques | 3.23: select **every** type that applies; add *Payment-related* and *External event* where relevant |
| Systems, clients' money, response | 3.27 functional areas and processes · 3.28–3.29 infrastructure components · 3.30 clients' financial interest · 3.31–3.32 other authorities · 3.33–3.34 temporary actions · 3.35 IoCs | 3.28: name the actual systems hit 🟠 · 3.31: a CNPD notification goes here · 3.34: never empty — if no action, say why; third-party actions count 🟠 · 3.35: reportedly limited to NIS2-scope entities 🟡 |

Fields required only for the final report can be filled early if known; they are not mandatory yet.

## Final report

### Minimum content (RTS 2025/301 Art. 4) ✅
All of:
- (a) root causes
- (b) dates and times the incident was resolved and the root causes addressed
- (c) how the incident was resolved
- (d) information relevant for resolution authorities, where applicable
- (e) direct and indirect costs and losses, and financial recoveries
- (f) recurring incidents, where applicable

### Template fields 4.1–4.16 (ITS 2025/302 Annex I) 🟡
General fields 1.1–1.15 again, with 1.1 = *final report*. Update earlier fields that are no longer accurate.

| Block | Fields | Points to watch |
|---|---|---|
| Root cause (mandatory) | 4.1 high-level cause (malicious actions, process failure, system failure, human error, external event; one or more) · 4.2 detailed cause · 4.3 further granularity (only where 4.2 requires it) · 4.4 other · 4.5 narrative | 4.5: sequence of events and reasons; for malicious causes, modus operandi, TTPs, entry vector and how the cause was found; for a third-party origin, consistent with 2.8 and 3.23 |
| Resolution (mandatory) | 4.6 permanent resolution · 4.7 root cause addressed (UTC) · 4.8 incident resolved (UTC) · 4.9 why the date moved | 4.6: per action, who acted (entity / provider / both), procedure changes, extra controls with dates, how they address the root cause, lessons learnt. Not a high-level summary 🟠 |
| Resolution authorities (if in scope) | 4.10 risk to critical functions · 4.11 effect on resolvability | 4.11: BRRD Art. 1(1) entities also cover solvency/liquidity, operational continuity, capital, and whether ICT contracts stay enforceable in resolution |
| Economic impact (mandatory) | 4.12 threshold met? · 4.13 gross costs and losses · 4.14 recoveries | See below |
| Recurrence (where applicable) | 4.15 recurring non-major incidents · 4.16 their dates and times | |

### Economic impact: fields 4.12–4.14

**Field 4.12** asks whether costs and losses **exceeded or are likely to exceed EUR 100 000**. The threshold is in **RTS 2024/1772 Art. 9(6)** ✅. (The research cited "Articles 7 and 14 of 2024/1772"; that RTS has no Art. 14. See the corrections log.)

**Field 4.13**: gross direct and indirect costs and losses, as a **positive amount in thousands of units**, **without** subtracting recoveries 🟡.

| Included (RTS 2024/1772 Art. 7(1)) ✅ | Also included (ITS glossary) 🟡 | Excluded (Art. 7(2)) ✅ |
|---|---|---|
| Expropriated funds or financial assets the entity is liable for, incl. theft | Direct P&L charges: impairments, settlement charges, write-downs | **Recoveries** (go in 4.14) |
| Replacement or relocation of software, hardware, infrastructure | Provisions or reserves for probable losses | General maintenance of infrastructure, equipment, hardware and software |
| Staff costs: replacement, relocation, extra staff, overtime, recovering lost skills | Pending losses in suspense accounts | Keeping staff skills up to date |
| Fees for breach of contractual obligations | Material uncollected revenues (e.g. fee waiver used instead of compensation) | Spending to enhance the business afterwards: upgrades, improvements, risk-assessment work |
| Customer redress and compensation | Timing losses over more than one financial year that create legal risk | Insurance premiums |
| Forgone revenues | | |
| Internal and external communication | | |
| Advisory: legal, forensic, remediation | | |

- Use data available at the time of reporting; **estimate** what can't yet be determined (Art. 7(3)) ✅. Sum all the costs and losses (Art. 7(4)) ✅.
- In an **aggregated** report, add the figures of all entities covered 🟡.

**Field 4.14**: financial recoveries related to the original loss, in thousands of units, **whenever** the money is received 🟡.

## What an auditor or the CSSF expects
- Evidence that each deadline was met, counted from the right event (initial **submission** for the intermediate report), with no weekend relief for the intermediate report.
- An updated intermediate report once regular activities are recovered, not only the first 72 h report.
- A final report whose root cause (4.5) and permanent fixes (4.6) are concrete enough to track as remediation actions with owners and dates.
- A cost figure (4.13) that can be traced back to finance data, built gross, with recoveries separate.
- Consistency between the final, intermediate and initial reports, and with the CNPD notification if there was a personal-data breach.

## Practice
- Open a cost-tracking code in finance as soon as the incident is classified major. Collecting costs a month later is unreliable.
- Keep a reporting timeline: classification time, initial submission time, the 72 h deadline, recovery time, the latest intermediate report, the one-month deadline.
- Tie 4.6 to your post-incident review and risk register, so the controls and dates you report are the ones you actually track.

## Pitfalls
- Netting insurance or other recoveries off the cost figure. 4.13 is gross; recoveries go in 4.14.
- Counting improvement projects launched after the incident as incident costs (Art. 7(2)(b)).
- Counting the 72 h from awareness or from classification instead of from **submission** of the initial notification.
- Leaving 3.34 empty, or selecting only one incident type in 3.23.
- Generic labels in 3.28 ("IT systems") or a summary-only 4.6.

## Open points
- ITS 2025/302 is not stored: fields 3.x and 4.x, "thousands of units", the glossary items and the 3.35 scope are 🟡 until it is added (CELEX 32025R0302).
- Check the exact wording of field 4.12 in the ITS (Art. 7 and 9(6) of 2024/1772 expected).
- The CSSF expectations on 3.28, 3.34 and 4.6 come from research on CSSF instructions (LU-24), not a stored text.

## Related
- [DORA major-incident classification](dora-major-incident-classification.md)
- [Incident reporting: DORA, NIS2, GDPR, AI Act](../../../mappings/incident-reporting-dora-nis2-gdpr-ai-act.md)
- [CSSF DORA circulars](../../luxembourg/cssf/cssf-dora-circulars.md)
- [CSSF eDesk incident filing runbook](../../../checklists/cssf-edesk-incident-filing.md)

## Vocabulary
- **Intermediate report**: the second DORA report, on how the incident is being handled; it can be updated several times.
- **Final report**: the third report, with root causes, the permanent fix and costs.
- **Root cause**: the underlying reason the incident happened, as opposed to the visible symptom.
- **Gross costs and losses**: the total cost before deducting any money recovered (insurance, refunds).
- **Financial recoveries**: money recovered in relation to the original loss, such as an insurance payout.
- **IoC (indicator of compromise)**: a technical trace of an attack, such as an IP address, a domain or a file hash.
- **BRRD**: Bank Recovery and Resolution Directive 2014/59/EU; "resolution" means the orderly winding-up or restructuring of a failing bank.
- **UTC**: Coordinated Universal Time, the time reference the template requires.
