# Verification

<!-- Generated from data/ by scripts/grc.py build. Do not edit by hand: edit data/claims/*.csv. -->

How far each important claim in this repo can be trusted, how it was checked, and what was corrected.
This file replaces `OPEN-QUESTIONS.md`.

> Scope: claims someone would **act on** — deadlines, dates, thresholds, article numbers, competent authorities, scope rules. Not every sentence.

## Status scale

| Status | Meaning |
|---|---|
| ✅ Verified | Checked word-for-word against the official text stored in [`texts/`](texts/). "✅ (bill)" = checked against a bill, not adopted law; "✅ (draft)" = checked against a draft guidance text, not adopted |
| 🟡 Official, not stored | Taken from an official source (EUR-Lex page, CSSF, ILR, Legilux, ENISA, EBA, ISO, NIST) that is not stored in `texts/`, or not re-read word-for-word |
| 🟠 Secondary | Based on secondary sources (commentary, vendor guides) or not yet checked |
| ❌ Corrected | Was wrong in the source research; corrected in the notes — see [Corrections log](#corrections-log) |

**Note-level status** (the `verification:` field in each note's header):
- `verified` — all key claims ✅
- `partial` — key claims mix ✅ and 🟡/🟠
- `unverified` — key claims 🟡/🟠 only, or not yet checked

## How to verify a claim
1. Find the official text in `texts/` (or add it: see [`texts/README.md`](texts/README.md)).
2. Locate the exact article / paragraph and compare the wording.
3. Update the claim in [`data/claims/claims.csv`](data/claims/claims.csv): status, evidence (article + file), date, who checked. This file is generated from that CSV: don't edit it by hand. Format: [`data/SCHEMA.md`](data/SCHEMA.md).
4. If the note was wrong: fix it, set `corrected` to `yes`, add a row to [`data/claims/corrections.csv`](data/claims/corrections.csv), and update the note's `verification:` field and `last_reviewed:` date.
5. Run `python3 scripts/grc.py build` (regenerates this file), then `python3 scripts/grc.py check` (validates the data) and `python3 scripts/grc.py report` (overall state).

---

## Claims register

### DORA — Regulation (EU) 2022/2554 and level 2

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| DORA-01 | DORA applies from 17 January 2025 | ✅ | Art. 64 — `texts/eu/dora/` | 2026-12-11 | Claude | dora-overview, landscape |
| DORA-02 | Initial notification: ≤ 4 h from classification as major and ≤ 24 h from awareness | ✅ | Del. Reg. 2025/301 Art. 5(1)(a) — `texts/eu/dora-rts-incident-reporting-2025-301/` | 2026-12-11 | Claude | incident-reporting, dora-overview, crosswalk, checklists |
| DORA-03 | Classified major later than 24 h after awareness → initial within 4 h of classification | ✅ | 2025/301 Art. 5(2) | 2026-12-11 | Claude | incident-reporting |
| DORA-04 | Intermediate report ≤ 72 h from submission of the initial notification, even if nothing changed | ✅ | 2025/301 Art. 5(1)(b) | 2026-12-11 | Claude | incident-reporting, dora-overview |
| DORA-05 | Final report ≤ one month after the (latest) intermediate report | ✅ | 2025/301 Art. 5(1)(c) | 2026-12-11 | Claude | incident-reporting, dora-overview |
| DORA-06 | Weekend/bank-holiday "noon next working day" relief does **not** apply to credit institutions' initial and intermediate reports | ✅ ❌ | 2025/301 Art. 5(4)–(5) | 2026-12-11 | Claude | incident-reporting, dora-overview, crosswalk, checklists |
| DORA-07 | Unable to meet a deadline → inform the authority before it expires, with reasons | ✅ | 2025/301 Art. 5(3) | 2026-12-11 | Claude | incident-reporting |
| DORA-08 | TLPT at least every 3 years for entities identified by the authority | ✅ | Art. 26(1) — `texts/eu/dora/` | 2026-12-11 | Claude | dora-overview, checklists |
| DORA-09 | Significant credit institutions may only use external testers for TLPT | ✅ | Art. 26(8) | 2026-12-11 | Claude | dora-overview |
| DORA-10 | Register of information covers all ICT contractual arrangements at entity, sub-consolidated and consolidated level | ✅ | Art. 28(3) | 2026-12-11 | Claude | register, crosswalk |
| DORA-11 | Continuity plans tested at least yearly and after substantive change; cyber-attack and switchover scenarios (non-micro) | ✅ | Art. 11 | 2026-12-11 | Claude | pra-pca |
| DORA-12 | Backup frequency based on criticality/confidentiality; restore on physically and logically segregated systems; integrity checks and reconciliations | ✅ | Art. 12 | 2026-12-11 | Claude | pra-pca |
| DORA-13 | Register filed in the 15 templates of ITS 2024/2956 (B_01.01 … B_99.01) | ✅ | ITS 2024/2956 Art. 5, Annex I — `texts/eu/dora-its-register-of-information-2024-2956/` | 2026-12-11 | Claude | register, checklists |
| DORA-14 | Major = critical services affected (Art. 6) AND malicious unauthorised access (9(5)(b)) or ≥ 2 other thresholds | ✅ | RTS 2024/1772 Art. 6, 8 — `texts/eu/dora-rts-incident-classification-2024-1772/` | 2026-12-11 | Claude | major-incident-classification, incident-reporting |
| DORA-17 | Thresholds: > 10 % or > 100 000 clients; > 30 % counterparts; > 10 % transactions (number or value); > 24 h duration or > 2 h downtime (critical ICT); 2+ Member States; > €100 000 | ✅ | RTS 2024/1772 Art. 9 | 2026-12-11 | Claude | major-incident-classification, incident-reporting |
| DORA-18 | Recurring incidents: ≥ 2 in 6 months, same root cause, collectively major; monthly check; not micro/Art. 16(1) | ✅ | RTS 2024/1772 Art. 8(2) | 2026-12-11 | Claude | major-incident-classification |
| DORA-19 | Economic impact counted without financial recoveries; day-to-day costs, improvements, insurance premiums excluded | ✅ | RTS 2024/1772 Art. 7 | 2026-12-11 | Claude | major-incident-classification |
| DORA-20 | ICT providers identified by LEI or EUID; non-EU legal persons LEI only | ✅ ❌ | ITS 2024/2956 Art. 3(5), B_05.01.0020 | 2026-12-11 | Claude | register |
| DORA-21 | Register covers all direct (incl. intra-group) providers; subcontractors underpinning critical functions; first extra-group subcontractor of intra-group providers | ✅ | ITS 2024/2956 Art. 3(2), B_05.02 | 2026-12-11 | Claude | register |
| DORA-22 | B_06.01 requires RTO and RPO per function in hours; B_07.01 only for services supporting critical functions | ✅ | ITS 2024/2956 Annex I B_06.01, B_07.01 | 2026-12-11 | Claude | register, pra-pca |
| DORA-23 | Amounts in units; ISO 8601 dates; ISO 3166 countries; ICT service types S01–S19 | ✅ | ITS 2024/2956 Annex I, Annex III | 2026-12-11 | Claude | register |
| DORA-24 | CSV convention: quote strings containing commas | 🟡 | ESA reporting package (not in the ITS, not stored) | — | — | register |
| DORA-25 | Internal testers → external testers every three tests; significant credit institutions external testers only | ✅ | DORA Art. 26(8) | 2026-12-11 | Claude | tlpt-tiber-lu, dora-overview |
| DORA-26 | After TLPT: summary of findings, remediation plans and documentation to the TLPT authority | ✅ | DORA Art. 26(6) | 2026-12-11 | Claude | tlpt-tiber-lu |
| DORA-27 | RTS 2025/1190 timelines: preparation pack 3 months, scope 6 months, active red team ≥ 12 weeks with weekly reports, red-team report 4 weeks after, remediation 8 weeks after Art. 12(7) notification; internal testers lead + 2 members, 12 months; mixed team = internal | ✅ | RTS 2025/1190 — `texts/eu/dora-rts-tlpt-2025-1190/` | 2026-12-11 | Claude (found by Johnny) | tlpt-tiber-lu, checklists |
| DORA-28 | RTS 2025/1190 Art. 2(2) presumptive TLPT categories (G-SII/O-SII, PI/EMI thresholds, CSD, CCP, trading venues, insurers) | ✅ | RTS 2025/1190 Art. 2 | 2026-12-11 | Claude (found by Johnny) | tlpt-tiber-lu |
| DORA-29 | TLPT gates: authority validates initiation pack and control team, approves internal testers, scope (after management body), TI report, red-team plan, plan changes and leg-ups (with control team), validates post-detection measures, approves test summary report; risk assessment only consulted | ✅ | RTS 2025/1190 Art. 8, 10, 11, 12 | 2026-12-11 | Claude (found by Johnny) | tlpt-tiber-lu |
| DORA-30 | Provider requirements: TI ≥ 3 references, manager 5 y + member 2 y, ≥ 3 assignments; external testers ≥ 5 references, manager 5 y + 2 testers 2 y, ≥ 5 assignments; insurance, CVs, independence; TI always external; no contracting if authority objects | ✅ | RTS Art. 7, 8(11); DORA Art. 27(2)(c) | 2026-12-11 | Claude (found by Johnny) | tlpt-tiber-lu, checklists |
| DORA-31 | Replay and purple teaming within 10 weeks of end of active testing; suspension or limited purple teaming (prior validation) counted in the 12 weeks | ✅ | RTS Art. 11(10), 12(5) | 2026-12-11 | Claude | tlpt-tiber-lu |
| DORA-32 | Host TLPT authorities: 20 working days to decide on participation | ✅ | RTS (cooperation article) | 2026-12-11 | Claude (found by Johnny) | tlpt-tiber-lu |
| DORA-33 | Testers: certified by a Member State accreditation body or adherence to formal codes of conduct/ethical frameworks; independent assurance or audit report; indemnity insurance. RTS asks TI providers for certifications "appropriate under recognised market standards" — no scheme named | ✅ | DORA Art. 27(1); RTS Art. 7(1)(a) | 2026-12-11 | Claude (found by Johnny) | tlpt-tiber-lu |
| DORA-34 | Intermediate report minimum content: 12 items (a)–(l), incl. reference code, occurrence, recovery, classification criteria, type, TTPs, functional areas, infrastructure, clients' financial interest, other authorities, temporary actions, IoCs | ✅ | 2025/301 Art. 3 | 2026-12-11 | Claude | dora-intermediate-final |
| DORA-35 | Updated intermediate report without undue delay and in any case when regular activities are recovered; final ≤ 1 month after the latest updated intermediate report | ✅ | 2025/301 Art. 5(1)(b)–(c) | 2026-12-11 | Claude | dora-intermediate-final |
| DORA-36 | Unable to meet a deadline → inform the authority without undue delay, no later than the deadline, with reasons | ✅ | 2025/301 Art. 5(3) | 2026-12-11 | Claude | dora-intermediate-final |
| DORA-37 | Final report content: root causes, resolution and root-cause dates, resolution, resolution-authority info, direct and indirect costs and recoveries, recurring incidents | ✅ | 2025/301 Art. 4 | 2026-12-11 | Claude | dora-intermediate-final |
| DORA-38 | Economic impact: costs and losses listed in Art. 7(1) (a)–(h), without recoveries; exclusions Art. 7(2) (maintenance, skills upkeep, post-incident enhancements, insurance premiums); estimates allowed; amounts summed | ✅ | 2024/1772 Art. 7 | 2026-12-11 | Claude | dora-intermediate-final, major-incident-classification |
| DORA-39 | Economic-impact threshold: costs and losses exceeded or likely to exceed EUR 100 000 | ✅ | 2024/1772 Art. 9(6) | 2026-12-11 | Claude | dora-intermediate-final |
| DORA-40 | ITS fields: intermediate 3.1–3.35, final 4.1–4.16, general 1.1–1.15 with 1.1 = report type; update earlier fields; estimates flagged; final-only fields optional at intermediate stage | 🟡 | ITS 2025/302 Annex I (not stored) | 2026-12-11 | research (Johnny) | dora-intermediate-final, cssf-edesk-incident-filing |
| DORA-41 | 4.13 gross costs, positive, thousands of units, no netting; extra glossary items (P&L charges, provisions, pending losses, uncollected revenues, timing losses); 4.14 recoveries whenever received; aggregated report sums all entities | 🟡 | ITS 2025/302 Annex I/II glossary (not stored) | 2026-12-11 | research (Johnny) | dora-intermediate-final |
| DORA-42 | Field 3.35 (IoCs) limited to entities in scope of NIS2 | 🟡 | ITS 2025/302 (not stored) — check | 2026-12-11 | research (Johnny) | dora-intermediate-final |
| DORA-43 | CSSF expects named systems in 3.28, non-empty 3.34, specific 4.6 | 🟠 | CSSF instructions (see LU-24), not stored | 2026-12-11 | research (Johnny) | dora-intermediate-final |
| DORA-44 | ITS 2024/2956 of 29.11.2024 (OJ 2.12.2024): 15 linked templates B_01.01–B_99.01; technology-neutral open tables linked by keys | ✅ | ITS 2024/2956 title, recitals, Annex I | 2026-12-11 | Claude | register |
| DORA-45 | Filing is an xBRL-CSV package under the ESA taxonomy; EBA page hosts data model, validation rules, DPM 4.0 layout, taxonomy, sample xBRL-CSV package, and the 2024 dry-run xlsb (not the filing format) | 🟡 | EBA DORA preparation page (not stored) | 2026-12-11 | research (Johnny) | register |
| DORA-15 | Del. Reg. 2024/1774 business continuity: policy states criteria to activate and deactivate plans (Art. 24(1)(a)(iv)); response and recovery plans based on the BIA (Art. 26(1)); alternative options when primary recovery is not feasible (Art. 26(3)) | ✅ | RTS 2024/1774 Art. 24, 26 — `texts/eu/dora-rts-ict-risk-2024-1774/` | 2026-12-17 | Claude | pra-pca, ict-risk-framework |
| DORA-16 | Corrigenda to the 27.12.2022 OJ text | 🟠 | Not checked | — | — | dora-overview |
| DORA-46 | Entity remains fully responsible for compliance when it uses ICT services (Art. 28(1)(a)); strategy on ICT third-party risk incl. CIF policy, not required from microenterprises and Art. 16(1) entities (Art. 28(2)) | ✅ | DORA Art. 28(1)–(2) — `texts/eu/dora/` | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-47 | Authority informed in a timely manner of any planned CIF arrangement and when a function becomes critical or important; yearly report on new arrangements | ✅ | DORA Art. 28(3) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-48 | Before contracting: CIF assessment, supervisory conditions, all risks incl. concentration, due diligence, conflicts of interest (Art. 28(4)); four minimum termination grounds (Art. 28(7)); exit strategies and tested exit plans for CIF (Art. 28(8)) | ✅ | DORA Art. 28(4)–(8) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-49 | Concentration check: provider not easily substitutable or several CIF arrangements with the same or closely connected providers; subcontracting: third-country risk, insolvency law, long or complex chains | ✅ | DORA Art. 29 | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-50 | Contract in one written document incl. SLAs; Art. 30(2) minimum clauses for all ICT contracts (a)–(i), incl. incident assistance at no extra cost or a cost set ex ante; Art. 30(3) extra clauses for CIF (a)–(f), incl. TLPT participation, unrestricted access/inspection/audit rights, transition period | ✅ | DORA Art. 30 | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-51 | CTPP designation criteria (systemic impact, G-SII/O-SII reliance, CIF reliance, substitutability); exclusions (financial entities providing ICT to others, Eurosystem-overseen, intra-group, single-Member-State providers); reasoned statement within 6 weeks; oversight starts ≤ 1 month after notification; list updated yearly | ✅ | DORA Art. 31(1)–(9) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-52 | Third-country CTPP may be used only if it sets up an EU subsidiary within 12 months of designation | ✅ | DORA Art. 31(12) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-53 | CTPP answers Lead Overseer recommendations within 60 calendar days; authorities may, as a last resort, require entities to suspend or terminate the use of a CTPP service | ✅ | DORA Art. 42(1)–(6) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-54 | ESAs published the first list of designated CTPPs on 18 November 2025 | 🟡 | ESA press release 18.11.2025 (EBA, ESMA, EIOPA sites) — list PDF not stored | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-55 | RTS 2024/1773: adopted 13.3.2024, OJ 25.6.2024, in force 15.7.2024; management body reviews the CIF policy at least once a year; named senior manager; independent review and audit plan for CIF services | 🟡 | Del. Reg. 2024/1773 Art. 3, 11 — EUR-Lex CELEX 32024R1773 (not stored) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-56 | RTS 2024/1773: certifications and audit reports may not be relied on solely over time (Art. 8(3)); a documented, periodically reviewed and tested exit plan for each CIF arrangement (Art. 10) | 🟡 | Del. Reg. 2024/1773 Art. 8, 10 — EUR-Lex (not stored) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-57 | RTS 2025/532 (adopted 24.3.2025, OJ 2.7.2025): conditions for subcontracting CIF services; material changes notified well in time with a notice period to approve or object; termination right if changes are made despite objection or CIF subcontracting not permitted | 🟡 | Del. Reg. 2025/532 Art. 3–6 — EUR-Lex (not stored) | 2026-12-17 | Claude | ict-third-party-risk |
| DORA-58 | RTS 2024/1774: automated vulnerability scanning at least weekly on ICT assets supporting critical or important functions; track third-party and open-source libraries; responsible disclosure procedures | ✅ | RTS 2024/1774 Art. 10 — `texts/eu/dora-rts-ict-risk-2024-1774/` | 2026-12-17 | Claude | ict-risk-framework |
| DORA-59 | RTS 2024/1774: access rights reviewed at least every 6 months for systems supporting critical or important functions, at least yearly for others; strong authentication for remote, privileged, CIF and public-facing access | ✅ | RTS 2024/1774 Art. 21(e)(iv) and (f)(ii) | 2026-12-17 | Claude | ict-risk-framework |
| DORA-60 | RTS 2024/1774: logging of access, capacity, change, operations, network traffic; logs protected against tampering and deletion; logging failures detected; clocks synchronised | ✅ | RTS 2024/1774 Art. 12 | 2026-12-17 | Claude | ict-risk-framework |
| DORA-61 | RTS 2024/1774: inventory of accepted residual ICT risks with justification, reviewed at least once a year | ✅ | RTS 2024/1774 Art. 3(d) | 2026-12-17 | Claude | ict-risk-framework |
| DORA-62 | RTS 2024/1774: CCP maximum recovery time and CSD RTO ≤ 2 hours; trading venues resume trading within or close to 2 hours | ✅ | RTS 2024/1774 Art. 24(2)–(4) | 2026-12-17 | Claude | ict-risk-framework |
| DORA-63 | Testing programme for all except microenterprises; independent testers; all ICT systems and applications supporting critical or important functions tested at least yearly | ✅ | DORA Art. 24(1)–(6) — `texts/eu/dora/` | 2026-12-17 | Claude | resilience-testing |
| DORA-64 | TLPT testers: suitability, TI/pentest/red-team expertise, certification or code of conduct, assurance on risk management, professional indemnity insurance; internal testers need authority approval and an external TI provider | ✅ | DORA Art. 27 | 2026-12-17 | Claude | resilience-testing, tlpt-tiber-lu |
| DORA-65 | Information sharing within trusted communities, protecting confidentiality, GDPR and competition rules; authority notified on validation and cessation of membership | ✅ | DORA Art. 45 | 2026-12-17 | Claude | resilience-testing |

### Luxembourg / CSSF

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| LU-01 | NIS2 Law of 5 May 2026 published in Mémorial A n° 225 on 6 May 2026 | ✅ | `texts/lu/loi-5-mai-2026-nis2/` | 2026-12-11 | Claude | nis2-law, nis2-overview |
| LU-01b | In force 10 May 2026 | 🟡 | No entry-into-force article in the law; general publication rule + ILR page | — | — | nis2-law, nis2-overview |
| LU-02 | CSSF (not ILR) is the NIS2 competent authority for banking and FMIs (Annex I 3°, 4°), and for 8°/9° activities it supervises | ✅ | Art. 3 — `texts/lu/loi-5-mai-2026-nis2/` | 2026-12-11 | Claude | nis2-law, landscape, incident-reporting |
| LU-03 | Art. 1(8) of the Law of 5 May 2026 transposes NIS2 Art. 4: equivalent sectoral act (DORA) → law's provisions incl. Chapter 6 don't apply; equivalence via Art. 12(1)–(2) or Art. 14(1)–(6) | ✅ | Art. 1(8) — `texts/lu/loi-5-mai-2026-nis2/`; bill 8364 commission report (15.04.2026) for the DORA link | 2026-12-11 | Claude (found by Johnny) | nis2-law, landscape, incident-reporting, checklists |
| LU-10 | Art. 1(5): law does not apply to entities excluded from DORA under DORA Art. 2(4) (scope exclusion, not lex specialis) | ✅ | Art. 1(5) | 2026-12-11 | Claude | nis2-law |
| LU-11 | Fines: Art. 12/14 breaches up to €10m or 2 % (essential), €7m or 1.4 % (important); other breaches ≤ €250 000; penalty ≤ €1 250/day, ≤ €25 000 total | ✅ | Art. 25–26 | 2026-12-11 | Claude | nis2-law |
| LU-12 | Registration within 2 months of entry into force; changes within 2 weeks | ✅ | Art. 11(4) | 2026-12-11 | Claude | nis2-law |
| LU-13 | Essential entities notify their Art. 12 measures; modalities by règlement or circular of the competent authority | ✅ ❌ | Art. 12(3) | 2026-12-11 | Claude | nis2-law |
| LU-14 | HCPN = single point of contact and cyber-crisis authority; CSIRTs = GOVCERT.LU (State, critical entities) and CIRCL (others) | ✅ | Art. 5–7 | 2026-12-11 | Claude | nis2-law |
| LU-04 | CSSF NIS2 modalities for banks (registration, Art. 12(3) notification) | 🟠 | Not found | — | — | nis2-law |
| LU-05 | DORA incident reports via CSSF eDesk / S3 API; fallback ictrisksupervision@cssf.lu (Circular 25/893) | 🟡 | CSSF circular (not stored) | — | — | incident-reporting, checklists |
| LU-22 | Non-DORA PSPs (e.g. POST Luxembourg) report all ICT incidents under 25/893 (DORA rules); EU-branch of another Member State's entity reports to home authority | 🟡 | Circular 25/893 and CSSF communiqué 28.05.2025 (not stored) | 2026-12-11 | research (Johnny) | cssf-dora-circulars, incident-reporting |
| LU-23 | Circular 24/847 regime for other entities: classify ≤ 24 h from detection, initial ≤ 4 h, intermediate ≤ 3 working days, final ≤ 20 working days; replaced 11/504 | 🟡 | Circular 24/847 (not stored); **status after NIS2 law to re-check** | 2026-12-11 | research (Johnny) | cssf-dora-circulars, incident-reporting |
| LU-24 | 25/893 form uses ITS 2025/302 fields; eDesk role "IT Incident Notifier", S3 role "IT Expert"; CSSF instructions of 29.09.2026 (ESA operational instructions 16.09.2026): justify reclassification, all incident types, recovery actions | 🟡 | CSSF user guide and communiqué 29.09.2026 (not stored) | 2026-12-11 | research (Johnny) | cssf-dora-circulars |
| LU-25 | eDesk filing: IT Incident Notifier role (assigned by the Advanced User); S3 role IT Expert; procedure names; sections in order; Submit greyed out until saved and complete, pop-up confirmation = filing; PDF attachments sent with their section; comments sent with Publish; significant cyber threats in a separate report | 🟡 ❌ | CSSF Major ICT-related Incident Notification user guide (17.01.2025) — re-read on cssf.lu (not stored) | 2026-12-17 | Claude | cssf-edesk-incident-filing |
| LU-26 | CSSF guide to interpreting and resolving RoI submission error messages, published 11.2.2026, PDF 658 KB, English only | 🟡 | CSSF page read — not stored; the page does not say whether significant institutions file through the CSSF (LU-27 still open) | 2026-12-11 | Claude | register |
| LU-27 | Who files the RoI where (CSSF guidance Table 1): ECB-supervised EU parents, and subsidiaries of ECB-supervised EU parents in Luxembourg or the euro area → parent's consolidated register **to the ECB**, at the highest SSM consolidation level incl. other-sector DORA entities in the prudential scope (ESAs FAQ 5); others to the CSSF or the parent's same-sector NCA | 🟡 ❌ | CSSF *Register of information: guidance tables on submission to the CSSF* (7.4.2025, upd. 24.4.2025) — read word-for-word, not stored (CSSF reuse terms unchecked) | 2026-12-11 | Claude (found by Johnny) | register |
| LU-06 | Circulars 25/882, 25/892, 25/893, 26/915 form the DORA layer; 20/750 and 22/806 realigned | 🟡 | CSSF communiqué 27.08.2026 | — | — | cssf-circulars, dora-overview |
| LU-07 | Circulars 25/880, 25/881, 25/883 (9 April 2025) split PSP / non-DORA / non-ICT outsourcing | 🟡 | CSSF update 09.04.2025 | — | — | cssf-circulars, eba |
| LU-08 | 2026 RoI filing to the CSSF via eDesk 11 Feb – 31 Mar 2026, excluding entities under direct ECB supervision; third-country branches of DORA entity types file too, same window (ESA Q&A DORA102–3097); **only** third-country branches of credit institutions (head office in a third country): 30 June 2026, best effort; next collection 31 Mar 2027; zip naming convention | 🟡 | CSSF communiqués 11.2.2026, 17.2.2026, 17.3.2026 — read, not stored; zip naming from CSSF guide (not stored) | 2026-12-11 | Claude (sources found by Johnny) | register |
| LU-09 | AI Act authorities (bill 8476 as deposited): CNPD default market-surveillance authority and single point of contact; CSSF for AI placed on the market, put into service or used by supervised entities; CAA, ILNAS, ILR, ALMPS, ALIA, judicial authority by derogation | ✅ (bill) | Bill 8476 Art. 7, 13 — `texts/lu/projet-de-loi-8476-ia/` | 2026-12-11 | Claude (found by Johnny) | ai-act-bill-8476, ai-act-overview, incident-reporting, landscape |
| LU-18 | TIBER-LU Implementation Document (20.06.2025): joint BCL–CSSF programme and TCT; voluntary + DORA tests; adheres to TIBER-EU; replaces earlier guide; scope = RTS Art. 9(1) + volunteers | 🟡 | Read word-for-word; not stored (CSSF/BCL reuse terms unchecked) | 2026-12-11 | Claude | tlpt-tiber-lu |
| LU-18b | CSSF is the TLPT authority for its supervised entities | 🟡 | CSSF page (not stored) | — | research (Johnny) | tlpt-tiber-lu |
| LU-20 | TCT oversees but doesn't run the test; test manager approvals = authority decisions; test-manager independence from day-to-day supervision encouraged; recognition can be refused; attestation contents | 🟡 | TIBER-EU Framework 2025 (ECB, not stored) | 2026-12-11 | research (Johnny) | tlpt-tiber-lu |
| LU-21 | No closed list of TI certifications (CSSF, BCL, TIBER-EU); procurement guidance gives codes-of-conduct examples (Ethical Security Testers, OSIRA) and due-diligence questions | 🟡 | TIBER-EU service provider procurement guidance 2025 (ECB, not stored); TIBER-LU document has no vendor or certification list (checked) | 2026-12-11 | research (Johnny) | tlpt-tiber-lu |
| LU-19 | ECB TIBER-EU SSM guide applies to mandatory TLPT of ECB-supervised significant institutions | 🟠 | Research cited the TIBER-LU document, which does not say this; confirm against ECB/CSSF sources | 2026-12-11 | — | tlpt-tiber-lu |
| LU-15 | Bill 8476 still in committee after the Conseil d'État opinion of 10 July 2026; not adopted | 🟡 | Parliamentary dossier chd.lu (not stored); re-check | 2026-12-11 | research (Johnny) | ai-act-bill-8476 |
| LU-16 | Notifying authorities: ILNAS/OLAS and CGPD; ALMPS for Annex I 11–12; CNPD notified body for law-enforcement/immigration/asylum systems | ✅ (bill) | Bill 8476 Art. 2, 6 | 2026-12-11 | Claude | ai-act-bill-8476 |
| LU-17 | Bill fines: €35m/7 % (Art. 5), €15m/3 % (incl. deployers, Art. 50), €7.5m/1 % (misleading info); SMEs lower amount; CSSF/CAA collect their own | ✅ (bill) | Bill 8476 Art. 16 | 2026-12-11 | Claude | ai-act-bill-8476 |
| LU-28 | Circular 25/883 (9.4.2025, immediate effect): for DORA entities fully covered by 22/806, Part I still applies to non-ICT outsourcing and Part II (ICT) no longer applies; DORA entities covered only for ICT are removed from scope; non-DORA entities keep Parts I and II; Art. 125-1 UCITS ManCos keep 22/806 in full; cloud clauses duplicating DORA repealed | 🟡 | Circular CSSF 25/883 points 3–4 — cssf.lu PDF (not stored) | 2026-12-17 | Claude | cssf-22-806, cssf-circulars |
| LU-29 | 22/806: prior notification of critical or important outsourcing at least 3 months before it takes effect (1 month for a Luxembourg support PFS, Art. 29-1 to 29-6 LFS); late or non-conforming = not notified | 🟡 | Circular CSSF 22/806 (as amended by 25/883 and 26/915) point 59 — cssf.lu PDF (not stored) | 2026-12-17 | Claude | cssf-22-806 |
| LU-30 | 25/882: DORA entities notify planned ICT arrangements supporting critical or important functions at least 3 months ahead (1 month for support PFS under Art. 29-3, 29-5, 29-6 LFS), on CSSF forms; register of information submitted yearly | 🟡 | Circular CSSF 25/882 points 11–20 — cssf.lu PDF (not stored) | 2026-12-17 | Claude | cssf-22-806, ict-third-party-risk |
| LU-31 | 25/882: access to data covered by professional secrecy must comply with Art. 41(2a) LFS; a provider without such access may access the data only under the supervision of a person in charge of ICT at the entity | 🟡 | Circular CSSF 25/882 points 5, 7 — cssf.lu PDF (not stored) | 2026-12-17 | Claude | cssf-22-806 |
| LU-32 | Art. 41 LFS: secrecy punished under Art. 458 Criminal Code; no secrecy toward Luxembourg providers supervised by CSSF/ECB/CAA and bound by criminal secrecy (2bis, 1st subpara.); other providers only if the client accepted the outsourcing, the type of information and the country, and the people with access are bound by law or a confidentiality agreement (2bis, 2nd subpara.) | 🟡 | LFS Art. 41(1), (2bis) — CSSF consolidated version (page updated 11.7.2026), not stored | 2026-12-17 | Claude | cssf-22-806 |
| LU-33 | Circular 25/893 (28 May 2025, amended by 26/915) and 25/892 (28 May 2025, applies Joint ESA Guidelines JC 2024 34) addressed to DORA entity types; 25/893 repealed 21/787 | 🟡 | CSSF circular pages (cssf.lu) — not stored | 2026-12-17 | Claude | cssf-circulars |
| LU-34 | On 17 Dec 2026 the CSSF page lists Circular 24/847 (5 Jan 2024) with no repeal or amendment notice | 🟡 | CSSF page circular-cssf-24-847 (read 2026-12-17) | 2026-12-17 | Claude | cssf-circulars |
| LU-35 | CSSF communiqué 9 April 2025: requirements of 20/750 that also applied to non-DORA entities remain applicable to them; 25/880 transposes EBA/GL/2025/02 for PSPs and adds Art. 105-1(2) LPS reporting | 🟡 | CSSF communiqué 09.04.2025 (cssf.lu) | 2026-12-17 | Claude | eba, cssf-circulars |

### NIS2 — Directive (EU) 2022/2555

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| NIS2-01 | Transposition deadline 17 October 2024 | ✅ | Art. 41(1) — `texts/eu/nis2/` | 2026-12-11 | Claude | nis2-overview |
| NIS2-02 | Early warning ≤ 24 h, incident notification ≤ 72 h from awareness | ✅ | Art. 23(4)(a)–(b) | 2026-12-11 | Claude | nis2-overview, incident-reporting |
| NIS2-03 | Final report ≤ one month after the incident notification; progress report if ongoing | ✅ | Art. 23(4)(d)–(e) | 2026-12-11 | Claude | nis2-overview, incident-reporting |
| NIS2-04 | Art. 21(2)(a)–(j) minimum measures list | ✅ | Art. 21(2) — `texts/eu/nis2/` | 2026-12-11 | Claude | nis2-overview, checklists |
| NIS2-05 | Art. 4: sector-specific Union acts with equivalent obligations displace NIS2 provisions incl. Chapter VII | ✅ | Art. 4(1)–(2) | 2026-12-11 | Claude | landscape, nis2-overview |
| NIS2-06 | Medium-sized = < 250 staff and turnover ≤ €50m and/or balance sheet ≤ €43m (small < 50 / €10m; micro < 10 / €2m) | ✅ | Rec. 2003/361/EC Annex Art. 2 — `texts/eu/sme-definition-recommendation-2003-361/` | 2026-12-11 | Claude | nis2-overview |
| NIS2-07 | Management bodies approve the Art. 21 measures, oversee implementation, can be held liable; members must follow training | ✅ | NIS2 Art. 20 — `texts/eu/nis2/` | 2026-12-17 | Claude | nis2-measures |
| NIS2-08 | Significant incident = severe operational disruption or financial loss for the entity, or considerable material or non-material damage to others; notify recipients where appropriate; notification does not increase liability | ✅ | NIS2 Art. 23(1)–(3) | 2026-12-17 | Claude | nis2-measures |
| NIS2-09 | Trust service providers notify incidents affecting trust services within 24 h (instead of 72 h); CSIRT replies within 24 h of the early warning where possible | ✅ | NIS2 Art. 23(4) last subparagraph and 23(5) | 2026-12-17 | Claude | nis2-measures |
| NIS2-10 | IR 2024/2690 (17.10.2024, OJ 18.10.2024) applies to DNS, TLD, cloud, data centre, CDN, MSP, MSSP, marketplaces, search engines, social networks, trust services; in force on the twentieth day after publication | ✅ | IR 2024/2690 title, Art. 1, 16 — `texts/eu/nis2-implementing-regulation-2024-2690/` | 2026-12-17 | Claude | nis2-measures |
| NIS2-11 | IR 2024/2690 significant incident: direct financial loss > €500 000 or 5 % of turnover (lower), trade-secret exfiltration, death, health damage, successful suspectedly malicious unauthorised access able to cause severe disruption, recurring rule, Art. 5–14 thresholds | ✅ | IR 2024/2690 Art. 3 | 2026-12-17 | Claude | nis2-measures |
| NIS2-12 | IR 2024/2690 recurring incidents: ≥ 2 in 6 months, same apparent root cause, together meeting the Art. 3(1)(a) financial-loss criterion | ✅ | IR 2024/2690 Art. 4 | 2026-12-17 | Claude | nis2-measures |
| NIS2-13 | IR 2024/2690 Annex: 13 sections; security policy reviewed at least annually (1.1.2); risk assessment and treatment plan at least annually (2.1.4); backups not in the same network, integrity checks, recovery tests (4.2) | ✅ | IR 2024/2690 Annex | 2026-12-17 | Claude | nis2-measures |

### GDPR — Regulation (EU) 2016/679

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| GDPR-01 | Breach notification to the authority without undue delay, where feasible ≤ 72 h after awareness | ✅ | Art. 33(1) — `texts/eu/gdpr/` | 2026-12-11 | Claude | incident-reporting |
| GDPR-02 | CNPD channel: email Word form V2 to databreach@cnpd.lu, no portal, optional GPG; preliminary/complete/complementary notifications; no financial-sector regime | 🟡 | CNPD pages and form (not stored) | 2026-12-11 | research (Johnny) | gdpr-breach-notification-cnpd, incident-reporting |
| GDPR-03 | Art. 33(2)–(5): processor without undue delay; minimum content; phased information; document all breaches | ✅ | GDPR Art. 33 — `texts/eu/gdpr/` | 2026-12-11 | Claude | gdpr-breach-notification-cnpd |
| GDPR-04 | Art. 34: high risk → inform data subjects; exceptions (encryption, later measures, disproportionate effort → public communication) | ✅ | GDPR Art. 34 | 2026-12-11 | Claude | gdpr-breach-notification-cnpd, incident-reporting |
| GDPR-05 | Art. 30 fixes content, not form: controller fields (a)–(g) incl. joint controller; processor fields (a)–(d); written incl. electronic; available on request | ✅ | GDPR Art. 30(1)–(4) | 2026-12-11 | Claude | gdpr-records |
| GDPR-06 | Exemption below 250 staff unless risk, non-occasional processing, or special-category/criminal data | ✅ | GDPR Art. 30(5) | 2026-12-11 | Claude | gdpr-records |
| GDPR-07 | Commission may lay down SCCs for Art. 28 contracts (28(7)); authorities may adopt their own (28(8)); use is optional (28(6)); Commission did so in Implementing Decision 2021/915 of 4.6.2021 (OJ 7.6.2021), based on Art. 28(7) GDPR and Art. 29(7) Reg. 2018/1725 | ✅ 🟡 | GDPR Art. 28(6)–(8) ✅; Decision 2021/915 EUR-Lex metadata read, text not stored 🟡 | 2026-12-11 | Claude | gdpr-records |
| GDPR-08 | Transfer SCCs: Implementing Decision 2021/914 of 4.6.2021 (OJ 7.6.2021), Art. 46(2)(c) | 🟡 | EUR-Lex (not stored; page not reachable from here) | 2026-12-11 | research (Johnny) | gdpr-records |
| GDPR-09 | EDPB DPIA template v1.0: dated 10.3.2026, announced 14.4.2026, adopted for public consultation until 9.6.2026; not mandatory; authorities to adopt it as sole standard or meta-template; no final post-consultation version found | 🟡 | EDPB news 14.4.2026 — read, not stored | 2026-12-11 | Claude (sources found by Johnny) | gdpr-records |
| GDPR-10 | Authority Art. 30 models: DSK controller/processor (Feb 2018), CNIL ODS for small organisations (page 20.8.2019); CNPD publishes no template — page updated 26.3.2026 says no single format, points to French, Belgian, Bavarian models, recommends adapting one | 🟡 | CNPD page read; DSK, CNIL per research — not stored | 2026-12-11 | Claude (sources found by Johnny) | gdpr-records |

### AI Act — Regulation (EU) 2024/1689 (consolidated 27.07.2026)

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| AI-01 | High-risk duties (Ch. III Sect. 1–3): 2 Dec 2027 (Annex III), 2 Aug 2028 (Annex I) | ✅ | Art. 113(c) — `texts/eu/ai-act-consolidated-2026-07-27/` | 2026-12-11 | Claude | ai-act-overview, worksheet, iso-42001 |
| AI-02 | Omnibus-added prohibitions (Art. 5(1)(ba)–(bb), 5(1a)–(1b)) from 2 Dec 2026 | ✅ | Art. 113(a) | 2026-12-11 | Claude | ai-act-overview, worksheet |
| AI-03 | Articles 102–110 apply from 27 July 2026 | ✅ | Art. 113(d) | 2026-12-11 | Claude | ai-act-overview |
| AI-04 | Annex III 5(b) = creditworthiness/credit score of natural persons (fraud detection excluded); 5(c) = life and health insurance | ✅ | Annex III point 5 | 2026-12-11 | Claude | ai-act-overview, worksheet, checklists |
| AI-05 | FRIA required for deployers of Annex III 5(b)–(c) before deployment | ✅ | Art. 27(1) | 2026-12-11 | Claude | ai-act-overview, worksheet, checklists |
| AI-06 | A DPIA can meet some FRIA obligations; the FRIA complements it | ✅ | Art. 27(4) | 2026-12-11 | Claude | worksheet |
| AI-07 | Serious incident: ≤ 15 days; 2 days for widespread / Art. 3(49)(b); 10 days if death; incomplete initial report allowed | ✅ | Art. 73(2)–(5) | 2026-12-11 | Claude | incident-reporting, ai-act-overview, checklists |
| AI-08 | Art. 73 is in Chapter IX and applies from 2 Aug 2026 | ✅ ❌ | Chapter IX Sect. 2; Art. 113 | 2026-12-11 | Claude | incident-reporting |
| AI-09 | Profiling of natural persons → always high-risk; Art. 6(3) assessment documented before market, registration under Art. 49(2) | ✅ | Art. 6(3)–(4) | 2026-12-11 | Claude | worksheet |
| AI-10 | Art. 17 provider QMS is in Chapter III Section 3 | ✅ | Consolidated text structure | 2026-12-11 | Claude | iso-42001 |
| AI-11 | Implementing Decision (EU) 2026/2274 (12 Oct 2026, OJ 14 Oct 2026) publishes EN 18286:2026 (AI Act QMS, incl. post-market monitoring) | ✅ | `texts/eu/ai-act-harmonised-standards-decision-2026-2274/` | 2026-12-11 | Claude | iso-42001, ai-act-42001 crosswalk |
| AI-12 | GPAI transition for models placed before 2 Aug 2025 (Art. 111(3)) | 🟠 | Not re-checked in consolidated text | — | — | ai-act-overview |
| AI-13 | Art. 6(5) guidelines not adopted by 2 Feb 2026; draft published 19 May 2026, feedback until 23 July 2026 | 🟡 | Commission and AI Act Service Desk pages (not stored) | 2026-12-11 | research (Johnny) | ai-act-overview, worksheet |
| AI-14 | Draft guidelines: 5(b) = creditworthiness or credit score (either); out: applicant file-prep tools, post-grant prudential monitoring, company assessment on business data only, owner guaranteeing a company loan | ✅ (draft) | Annex III chapter para. 299, 73–74 and examples — `texts/eu/ai-act-draft-guidelines-high-risk-classification-2026/` | 2026-12-11 | Claude (found by Johnny) | ai-act-overview, worksheet |
| AI-15 | Draft guidelines: fraud exception only if fraud detection is the main intended use; AML/CFT linked to credit scoring stays 5(b); no fraud exception in 5(c) (only a distinct system escapes) | ✅ (draft) | Annex III chapter para. 306–309, 321 | 2026-12-11 | Claude (found by Johnny) | ai-act-overview, worksheet, checklists |
| AI-16 | Draft guidelines: pricing alone not 5(b) unless integrated with creditworthiness assessment; only essential services count (not securities, margin trading, complex instruments, premium cards, leisure/travel loans) | ✅ (draft) | Annex III chapter para. 300–305 | 2026-12-11 | Claude | ai-act-overview, worksheet, checklists |
| AI-17 | Draft guidelines: broadly presented multi-purpose / GPAI systems not consistently excluding high-risk uses are deemed high-risk; disclaimer alone insufficient | ✅ (draft) | General principles para. 12 | 2026-12-11 | Claude | ai-act-overview, worksheet |
| AI-18 | Draft guidelines: profiling = automated processing + personal data + evaluation of personal aspects (cumulative) | ✅ (draft) | General part para. 109–112 | 2026-12-11 | Claude | ai-act-overview, worksheet |
| AI-19 | 5(c): in scope life underwriting and group premium pricing; out claims management and product design without individual risk assessment | ✅ (draft) | AI Act Service Desk "Essential Services" print (11.12.2026), stored | 2026-12-11 | Claude (found by Johnny) | ai-act-overview |
| AI-21 | AML system deployed by an obliged entity for its own AML obligations acts on its own behalf → not Annex III point 6 (law enforcement) | ✅ (draft) | General part (example after para. 75) — draft PDF; Service Desk "Horizontal issues" | 2026-12-11 | Claude (found by Johnny) | ai-act-overview |
| AI-22 | Art. 6(3)(a)–(d) examples: procedural sorting/OCR/filing without ranking; (b) not a substantially different solution; (c) past decisions only; (d) indexing/searching/linking, low impact; filter removes provider and deployer Chapter III duties | ✅ (draft) | General part para. 76–107 — draft PDF | 2026-12-11 | Claude | ai-act-overview, worksheet |
| AI-23 | Preparatory example: references to legal provisions, jurisdiction and internal guidelines without analysing the case | 🟡 | Service Desk "Horizontal issues" text (stored); not found in the stored draft PDF — possibly updated wording | 2026-12-11 | research (Johnny) | ai-act-overview |
| AI-24 | Profiling blocks the filter: recruiter-deviation tool evaluating recruiters' personal characteristics; customs consignment risk is not profiling | ✅ (draft) | General part para. 109–112 and examples | 2026-12-11 | Claude | ai-act-overview |
| AI-20 | Art. 6(3) examples: factual chatbot, summaries, translation, speech-to-text with human review → filter; personalised legal-answer chatbot and decisive fraud flagging → high-risk | ✅ (draft) | AI Act Service Desk "Essential Services" print (11.12.2026), stored | 2026-12-11 | Claude (found by Johnny) | ai-act-overview, worksheet |
| AI-25 | Regulation (EU) 2026/1744 (8.7.2026, OJ 24.7.2026) in force on the third day after publication; Art. 102–110 apply from 27 July 2026 | ✅ | Reg. 2026/1744 Art. 1(40), Art. 4 — `texts/eu/ai-act-digital-omnibus-2026-1744/` | 2026-12-17 | Claude | digital-omnibus |
| AI-26 | AI literacy (new Art. 4): providers and deployers take measures to support AI literacy of staff; no obligation to guarantee a specific level for any individual | ✅ | Reg. 2026/1744 Art. 1(5) | 2026-12-17 | Claude | digital-omnibus |
| AI-27 | New Art. 4a: providers of high-risk systems may exceptionally process special categories of personal data for bias detection and correction, under conditions (a)–(f) | ✅ | Reg. 2026/1744 Art. 1(6) | 2026-12-17 | Claude | digital-omnibus |
| AI-28 | New Art. 6(1a)–(1c): AI used only for non-safety assistance, optimisation, efficiency, automation, convenience or quality control is not a safety component, unless its failure would endanger health and safety | ✅ | Reg. 2026/1744 Art. 1(8) | 2026-12-17 | Claude | digital-omnibus |
| AI-29 | Art. 111 transition: legacy high-risk systems covered only if significantly changed; systems for public authorities comply by 2 August 2030; generative systems placed on the market before 2 August 2026 meet Art. 50(2) by 2 December 2026 | ✅ | Reg. 2026/1744 Art. 1(39) | 2026-12-17 | Claude | digital-omnibus |

### ECB Banking Supervision (SSM)

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| ECB-01 | Priority 2 in 2026-28 and 2027-29 is operational resilience and ICT; DORA implementation, esp. ICT third-party risk and incident response | ✅ | Priorities 2026-28 §2.3; 2027-29 §2.3 — `texts/ecb/` | 2026-12-11 | Claude | ssm-priorities |
| ECB-02 | 2025 SREP: operational and ICT risk worst average scores; recurring weaknesses in cyber strategies, cyber-incident management, TPRM | ✅ | Priorities 2026-28 p. 11 | 2026-12-11 | Claude | ssm-priorities |
| ECB-03 | 2026-28 work programme: follow-up of material shortcomings, two OSI campaigns (cyber, TPRM) targeting more vulnerable banks, TLPT, ICT change-management review, cloud-dependency deep dive | ✅ | Priorities 2026-28 pp. 11–12 | 2026-12-11 | Claude | ssm-priorities |
| ECB-04 | CTPP oversight launched January 2026; complements, does not substitute, banks' TPRM | ✅ | Priorities 2026-28 p. 12 | 2026-12-11 | Claude | ssm-priorities |
| ECB-05 | 2027-29: priorities broadly similar; 2026 SREP deficiencies in cyber practices, basic cyber hygiene, TPRM; non-EU cloud concentration, low substitutability, weak exit and migration | ✅ | Priorities 2027-29 pp. 2, 11–12 | 2026-12-11 | Claude | ssm-priorities |
| ECB-06 | 2027-29 activities: system-wide ICT remediation (refocusing exercise), cyber OSI continued and TPRM OSI extended, TLPT, change-management extension, cloud-dependency review, PQC survey, frontier-AI action plans after Dear CEO letter with ESRB warning, Lead Overseer risks passed to banks | ✅ | Priorities 2027-29 pp. 12–14 | 2026-12-11 | Claude | ssm-priorities |
| ECB-07 | Outsourcing Register 2024 (ref. 31.12.2023, 3rd year): ~82% of critical external contracts difficult/impossible to substitute (~80% before), ~95% of those hard to reintegrate; ~50% of budget to top 30; 26.6% of critical external ICT services from non-EU/EEA (21.8%) | 🟡 | ECB 2024 Outsourcing Register horizontal analysis, pp. 2, 13, 16, 17, 20 — read word-for-word, not stored (no reuse statement) | 2026-12-11 | Claude | ssm-priorities |
| ECB-08 | Average per SI: ICT outsourcing ~€83.9m (~€82.2m before, +2.1%); cloud ~€57m (€50.2m, +13.5%); nearly all banks have cloud contracts for critical functions | 🟡 | Supervision Newsletter 19.2.2025 — read, not stored; **not** in the horizontal analysis PDF | 2026-12-11 | Claude (sources found by Johnny) | ssm-priorities |
| ECB-09 | Cloud guide: not legally binding, no rules beyond DORA; addressed to directly supervised institutions; proportionality per DORA Art. 4; same expectations where a non-CSP provider relies on cloud for critical or important functions | ✅ | Cloud guide §1.1–1.2 — `texts/ecb/ecb-guide-cloud-outsourcing-2025/` | 2026-12-11 | Claude | ecb-cloud-guide |
| ECB-10 | Cloud guide good practices: abrupt CSP discontinuation must not exceed max tolerable downtime/data loss; don't rely only on DR certifications; exit plan before go-live, independently verified; unique keys; data-location country list; independent monitoring tools; joint audits | ✅ | Cloud guide §2.2–2.5 | 2026-12-11 | Claude | ecb-cloud-guide |
| ECB-11 | Publication dates: priorities 18.11.2025 and 19.11.2026 (with SREP results); cloud guide 16.7.2025 (696 comments, 26 respondents) | 🟡 | ECB press releases 18.11.2025, 19.11.2026, 16.7.2025 — read, not stored; not in the PDFs | 2026-12-11 | Claude (sources found by Johnny) | ssm-priorities, ecb-cloud-guide |
| ECB-12 | 2024 cyber resilience stress test: launched Jan 2024, 109 banks, 28 enhanced (actual IT recovery test, on-site visits), all preventive measures fail and core databases damaged, results 26.7.2024 | 🟡 | ECB press release 26.7.2024 — read, not stored | 2026-12-11 | Claude (sources found by Johnny) | ssm-priorities |
| ECB-13 | Elderson interview 10.12.2026: ICT second-largest category of outstanding measures; almost half of banks insufficient DORA progress | 🟠 | Interview (not stored) | 2026-12-11 | research (Johnny) | ssm-priorities |

### Tools (third-party)

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| TOOL-01 | CISO Assistant community code AGPLv3; `enterprise/` and ghcr.io/intuitem/ binaries under intuitem Commercial Licence; README lists DORA RoI, DORA incident reporting, GDPR processings, and ISO 27001 / NIS2 / GDPR / DORA libraries | ✅ | Repo LICENSE.md and README (commit of 2026-12-11) | 2026-12-11 | Claude | tools |
| TOOL-02 | cairn AGPLv3; OpenGRC Elastic License 2.0; dora-roi-validator MIT; DORA-Audit-Mapper MIT, RoI ITS not loaded | ✅ | Repo licence files and READMEs | 2026-12-11 | Claude | tools |
| TOOL-03 | dora-roi-validator runs 116 ESA data-quality checks on xBRL-CSV (README: DPM 1.6, RoI 2026 cycle) | 🟡 | Project README (claims by the author, not tested) | 2026-12-11 | Claude | tools |
| TOOL-04 | SimpleRisk open core with paid extras; eramba code accessible but not open source; lesleyxyz repo = 2024 dry-run Excel; grcskills / grc-os are prompt packs | 🟠 | Research only | 2026-12-11 | research (Johnny) | tools |

### Standards and guidance

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| STD-01 | ISO/IEC 27001:2022 Edition 3, published Oct 2022 | 🟡 | ISO catalogue page | — | — | iso-27001-overview |
| STD-02 | ISO clause and Annex A wording | 🟠 | Copyrighted; licensed copy needed | — | — | crosswalks |
| STD-03 | ENISA mapping table v1.2 (Sept 2025) is advisory; maps 2024/2690 to ISO 27001 etc.; rows 1.1 and 7.1 | 🟡 | ENISA xlsx (not stored) | — | — | iso-27001-official-mappings |
| STD-04 | ISO/IEC 42001:2023 Edition 1, Dec 2023 | 🟡 | ISO catalogue page | — | — | iso-42001 |
| STD-05 | NIST AI RMF 1.0 (NIST AI 100-1), 26 Jan 2023 | 🟡 | NIST page | — | — | nist-ai-rmf |
| STD-06 | EBA/GL/2025/02 applies from 20 May 2025; only payment-user relationship management (old GL 3.8) remains | 🟡 | EBA press release | — | — | eba |
| STD-07 | NIST CSF 2.0 (CSWP 29, 26 Feb 2024): 6 functions incl. new GOVERN, 22 categories; profiles; tiers Partial, Risk Informed, Repeatable, Adaptive | 🟡 | NIST CSWP 29 PDF (nvlpubs.nist.gov) — not stored | 2026-12-17 | Claude | nist-csf-2 |
| STD-08 | ISO/IEC 27005:2022, Edition 4, published October 2022 (2022-10-25), guidance to fulfil ISO/IEC 27001 risk requirements; replaces 27005:2018 | 🟡 | ISO catalogue 80585; IEC webstore | 2026-12-17 | Claude | iso-27005 |
| STD-09 | ISO/IEC 27005:2022 content (event-based and asset-based risk identification; annex examples) | 🟠 | Described from the table of contents and general knowledge; standard text not consulted | — | — | iso-27005 |
| STD-10 | ISO/IEC 27701:2025, Edition 2, published 14 October 2025, standalone PIMS (no longer an extension to 27001/27002), replaces 27701:2019; EN ISO/IEC 27701:2025 supersedes EN ISO/IEC 27701:2021 | 🟡 | ISO catalogue 85819; IEC webstore; BSI/CEN preview | 2026-12-17 | Claude | iso-27701 |
| STD-11 | ISO/IEC 27001:2022/Amd 1:2024 (Climate action changes) published 23 Feb 2024; ISO/IEC 27001:2013 certificates expired or withdrawn by 31 Oct 2025 (IAF MD 26 transition) | 🟡 | ISO catalogue 88435; IEC webstore; IAF MD 26 as applied by certification and accreditation bodies | 2026-12-17 | Claude | iso-27001-overview |
| STD-12 | NIST AI RMF core functions GOVERN, MAP, MEASURE, MANAGE; Generative AI Profile NIST AI 600-1 released 26 July 2024 | 🟡 | nist.gov publication pages | 2026-12-17 | Claude | nist-ai-rmf |
| STD-13 | IR 2024/2690 recital 3: requirements based on standards such as ISO/IEC 27001, ISO/IEC 27002, ETSI EN 319401 and technical specifications such as CEN/TS 18026:2024 | ✅ | IR 2024/2690 recital 3 — `texts/eu/nis2-implementing-regulation-2024-2690/` | 2026-12-17 | Claude | iso-27001-official-mappings |
| STD-14 | Glossary EN/FR/DE terms for DORA, NIS2, GDPR and the AI Act read in the French and German versions on EUR-Lex | 🟡 | EUR-Lex FR and DE HTML of 32022R2554, 32022L2555, 32016R0679, 32024R1689 (not stored) | 2026-12-17 | Claude | glossary |

### Other EU texts (not yet stored)

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| EU-01 | eIDAS 2 in force 20 May 2024; wallet within 24 months and private relying-party acceptance within 36 months of the implementing acts (Art. 5a(1), 5f(2)); banking named; micro/small excluded; user's voluntary request | ✅ | `texts/eu/eidas2/` | 2026-12-11 | Claude | eidas2 |
| EU-01b | Calendar dates ≈ 24 Dec 2026 / ≈ 24 Dec 2027 | 🟡 | Calculated from the implementing acts' entry into force (not printed in 2024/1183) | — | — | eidas2 |
| EU-02 | Relying-party registration under Impl. Reg. 2025/848 (access and registration certificates); validation on the relying party (Art. 5b(9)) | ✅ | `texts/eu/eidas2/`, `texts/eu/eidas2-relying-party-registration-2025-848/` | 2026-12-11 | Claude | eidas2-relying-party |
| EU-03 | Luxembourg wallet and relying-party registrar | 🟠 | Not confirmed | — | — | eidas2 |
| EU-04 | Data Act applies from 12 Sept 2025; reduced switching charges until 12 Jan 2027, prohibited from 12 Jan 2027 | ✅ | Art. 50, 29 — `texts/eu/data-act/` | 2026-12-11 | Claude | data-act |
| EU-05 | Data Act switching: notice ≤ 2 months; transition ≤ 30 calendar days; data retrieval ≥ 30 days | ✅ | Art. 25 | 2026-12-11 | Claude | data-act |
| EU-05b | Functional equivalence only for infrastructure-type services; measures against unlawful third-country governmental access | ✅ | Art. 30(1), 32 | 2026-12-11 | Claude | data-act |
| EU-06 | PSD2 SCA: two or more elements (knowledge/possession/inherence) → authentication code; dynamic linking to amount and payee for remote payments; independence of elements | ✅ | PSD2 Art. 97; RTS 2018/389 Art. 4, 5, 9 — `texts/eu/psd2/`, `texts/eu/psd2-rts-sca-2018-389/` | 2026-12-11 | Claude | psd2, eidas2 |
| EU-08 | Using SCA exemptions requires at least quarterly fraud monitoring, remote / non-remote | ✅ | RTS 2018/389 Art. 21 | 2026-12-11 | Claude | psd2 |
| EU-09 | PSD2 Art. 95: operational and security risk framework; annual risk assessment to the competent authority | ✅ | PSD2 Art. 95 (original OJ text; later amendments not checked) | 2026-12-11 | Claude | psd2 |
| EU-07 | PSD3/PSR adopted: Parliament approved the Council first-reading position at second reading on 15 Dec 2026 (Council position 29 Oct 2026; ECON recommendations A10-0322/2026 and A10-0323/2026); signature and OJ publication pending as of 16 Dec 2026 | 🟡 | Parliament press release 20261210IPR49330 and A10-0322/0323/2026 (not stored); **volatile — re-check on OJ publication** | 2026-12-16 | research (Johnny) | psd2 |
| EU-10 | PSR applies 21 months after entry into force; VoP for all credit transfers + liability after 27 months; PSD3 transposition 21 months | 🟠 | Secondary (fintechweekly) on the Council text; confirm in OJ text | 2026-12-11 | research (Johnny) | psd2 |
| EU-11 | Agreed PSR security changes: VoP, next-business-day refunds, bank-impersonation refunds, platform liability, SCA independence, AISP 180 days, SCA delegation = outsourcing | 🟠 | Parliament legislative train + law-firm summary; confirm in OJ text | 2026-12-11 | research (Johnny) | psd2 |
| EU-13 | PSR Art. 60 bank impersonation limited to the consumer's own PSP and its channels; 15 business days; unauthorised even with SCA; SCA logs not enough proof; failed-controls liability; platform recourse | 🟠 | Parliament press release 21.11.2025 (official, not stored) + secondary (lawyerd, feedzai); confirm in OJ text | 2026-12-11 | research (Johnny) | psd2 |
| EU-12 | Euro verification of payee under Instant Payments Regulation (EU) 2024/886: euro-area PSPs since 9 Oct 2025; non-euro Member States by 9 July 2027 | 🟠 | Secondary; regulation not stored | 2026-12-11 | research (Johnny) | psd2 |
| EU-14 | COM(2025) 837 (19.11.2025, 2025/0360(COD)) proposes an ENISA-run single-entry point for NIS2, CER, DORA, GDPR and eIDAS notifications (channel only), applying 18 months after entry into force (extendable to 24); GDPR Art. 33 notification only for high risk, within 96 h | 🟡 | EPRS briefing PE 785.675 (March 2026) — proposal not stored | 2026-12-17 | Claude | digital-omnibus |
| EU-15 | Council mandate on COM(2025) 837 (21 Oct 2026): national entry point in each Member State plus an EU-level incident reporting information point instead of the single EU entry point | 🟡 | Council press release 21.10.2026 (consilium.europa.eu) | 2026-12-17 | Claude | digital-omnibus |
| EU-16 | COM(2025) 837 in Parliament: ITRE and LIBE jointly responsible; draft report 22 June 2026; over 1 750 amendments; no plenary position when read | 🟡 | EP Legislative Train (europarl.europa.eu) | 2026-12-17 | Claude | digital-omnibus |
| EU-17 | Cybersecurity Act 2019/881 (OJ L 151, 7.6.2019): ENISA set up for an indefinite period (Art. 68); assurance levels basic/substantial/high (Art. 52); self-assessment only at basic (Art. 53); certification voluntary unless law requires (Art. 56(2)); Art. 58, 60, 61, 63–65 apply from 28 June 2021 (Art. 69) | 🟡 | Reg. 2019/881 — EUR-Lex (not stored) | 2026-12-17 | Claude | cybersecurity-act |
| EU-18 | Regulation (EU) 2025/37 (19.12.2024; OJ 15.1.2025) extends the certification framework to managed security services | 🟡 | EUR-Lex; EP Legislative Observatory 2023/0108(COD) | 2026-12-17 | Claude | cybersecurity-act |
| EU-19 | EUCC (Impl. Reg. 2024/482, OJ 7.2.2024) applies from 27 February 2025; Common Criteria ISO/IEC 15408 and CEM ISO/IEC 18045; substantial = AVA_VAN.1–2, high = AVA_VAN.3–5; certificate validity ≤ 5 years unless the national authority approves | 🟡 | Impl. Reg. 2024/482 Art. 2, 4, 12, 50 — EUR-Lex (not stored) | 2026-12-17 | Claude | cybersecurity-act |
| EU-20 | Commission proposed a Cybersecurity Act 2 on 20 January 2026 (COM(2026) 11, 2026/0011(COD)) repealing 2019/881: ENISA mandate, certification framework, ICT supply chain security | 🟡 | Commission digital-strategy page; EP Legislative Observatory | 2026-12-17 | Claude | cybersecurity-act |

### Cyber Resilience Act — Regulation (EU) 2024/2847

| ID | Claim | Status | Evidence | Checked | By | Notes using it |
|---|---|---|---|---|---|---|
| CRA-01 | CRA applies from 11 December 2027; Art. 14 from 11 September 2026; Chapter IV (Art. 35–51) from 11 June 2026 | ✅ | CRA Art. 71(2) — `texts/eu/cyber-resilience-act/` | 2026-12-17 | Claude | cra-overview |
| CRA-02 | Products placed on the market before 11 December 2027 are covered only if substantially modified — but Art. 14 reporting applies to them | ✅ | CRA Art. 69(2)–(3) | 2026-12-17 | Claude | cra-overview |
| CRA-03 | Actively exploited vulnerability: early warning ≤ 24 h, notification ≤ 72 h, final report ≤ 14 days after a corrective measure is available; severe incident: 24 h, 72 h, final ≤ one month after notification; via the single reporting platform to the coordinator CSIRT and ENISA | ✅ | CRA Art. 14(1)–(4) | 2026-12-17 | Claude | cra-overview |
| CRA-04 | Support period at least five years unless expected use is shorter; each security update available ≥ 10 years or the rest of the support period, whichever is longer | ✅ | CRA Art. 13(8)–(9) | 2026-12-17 | Claude | cra-overview |
| CRA-05 | Fines up to €15m or 2.5 % (Annex I, Art. 13–14), €10m or 2 %, €5m or 1 %; Art. 64(10) carve-outs for micro/small manufacturers missing the 24 h early warning and for open-source stewards | ✅ | CRA Art. 64 | 2026-12-17 | Claude | cra-overview |
| CRA-06 | Excluded: medical devices (2017/745), IVD (2017/746), motor vehicles (2019/2144), aviation (2018/1139), marine equipment (2014/90/EU); cloud services outside a manufacturer's responsibility are not covered, NIS2 covers cloud (recital 12) | ✅ | CRA Art. 2(2)–(4), recital 12 | 2026-12-17 | Claude | cra-overview |
| CRA-07 | Annex III class I includes password managers, VPN, SIEM, operating systems, routers; class II hypervisors, firewalls, IDS/IPS; Annex IV critical: security boxes, smart meter gateways, smartcards and secure elements | ✅ | CRA Annex III–IV | 2026-12-17 | Claude | cra-overview |

---

## Open items (priority)

| Priority | Action | Unlocks |
|---|---|---|
| 4 | Store ITS 2025/302 (CELEX 32025R0302) and check fields 3.x, 4.x, glossary, 3.35 scope and 4.12 wording | DORA-40 … DORA-42, LU-24 |
| 5 | Check Data Act Art. 30(5) export wording; check consolidated PSD2 for later amendments to Art. 95 | data-act, EU-09 |
| 7 | Adopted 15 Dec 2026 (second reading); on OJ publication: store the PSR and PSD3 texts, verify EU-10, EU-11 and fix application dates; add Instant Payments Regulation 2024/886 for EU-12 | EU-07, EU-10 … EU-12 |
| 11 | Check whether Circular CSSF 24/847 was repealed or amended after the NIS2 law (10 May 2026); store 25/893 and 24/847 if reuse terms allow | LU-05, LU-22 … LU-24 |
| 8 | Re-check bill 8476 status and amended text (committee report, adoption) | LU-09, LU-15 … LU-17 |
| 10 | Confirm LU-19 (ECB TIBER-EU SSM guide for significant institutions) on ecb.europa.eu / bankingsupervision.europa.eu | LU-19 |
| 9 | Replace the draft Art. 6 guidelines with the adopted version when published and re-check AI-14 … AI-18 | AI-13 … AI-18 |
| 3 | Store RTS 2024/1773 (CELEX 32024R1773) and RTS 2025/532 (CELEX 32025R0532) with scripts/fetch-eu-texts.sh and check them word for word | DORA-55 … DORA-57 |
| 12 | Check CSSF reuse terms; if allowed, store Circulars 22/806 (consolidated), 25/882, 25/883, 26/915 and the consolidated LFS (Art. 41) in texts/lu/ and re-check LU-28 … LU-32 word for word | LU-28 … LU-32 |

## Recheck schedule
- **Volatile** (re-check monthly): PSD3/PSR status, CSSF circulars, Luxembourg NIS2 modalities, AI Act guidelines and harmonised standards.
- **Stable** (re-check every 6 months or on amendment): EU regulations and RTS in `texts/eu/`.
- When EUR-Lex publishes a new consolidated version of a stored text, add it and re-run the claims that cite it.

## Corrections log

| Date | Claim | What the research said | What the official text says | Source of the error |
|---|---|---|---|---|
| 2026-12-11 | DORA-06 | Weekend/bank-holiday "noon next working day" rule applies to a bank's DORA reports | Art. 5(5) of 2025/301 excludes credit institutions for the initial notification and intermediate report; only the final report benefits | Research note (incident cheat sheet and crosswalk) |
| 2026-12-11 | AI-08 | Art. 73 sits in "Chapter III, Section 5" | Art. 73 is in Chapter IX, Section 2; applies from 2 Aug 2026 | Research note (incident cheat sheet) |
| 2026-12-11 | LU-19 | ECB SSM guide applies to significant institutions — cited to the TIBER-LU Implementation Document | The TIBER-LU document does not mention it; claim kept as unverified | Research note (TLPT) — wrong citation |
| 2026-12-11 | LU-09 | Research table of market-surveillance authorities omitted ILNAS (Art. 7(5)) and ALIA (Art. 7(8)) | Both are designated by derogation in the bill | Research note (bill 8476) — omission, not error |
| 2026-12-11 | LU-13 | ILR règlement N26/10 described as covering notification of measures "under Art. 12(1)–(2)" | The notification duty is **Art. 12(3)** (of the measures taken under 12(1)–(2)), for **essential** entities | Research note (first landscape note) |
| 2026-12-11 | DORA-20 | Missing LEI is a register error for all providers ("a 20-character LEI") | Providers that are legal persons may use LEI **or EUID**; only non-EU legal persons must use an LEI (ITS Art. 3(5)) | Research note (register) |
| 2026-12-11 | DORA-24 | Comma-quoting rule presented as an ITS requirement | Not in ITS 2024/2956; it is an ESA reporting-package convention | Research note (register) |
| 2026-12-11 | AI-07 | 10-day death clock "not found, uncertain" | Art. 73(4): 10 days if a person died | Research extract was incomplete |
| 2026-12-11 | DORA-39 | Field 4.12 threshold "in Articles 7 and 14 of Delegated Regulation (EU) 2024/1772" | 2024/1772 has 13 articles; costs are defined in Art. 7, the EUR 100 000 threshold is Art. 9(6). If the ITS itself says "Art. 14", recheck once stored | Research note (final report) |
| 2026-12-11 | GDPR-07 | "There is no official EU template for an Article 28 processor agreement" | GDPR Art. 28(7) lets the Commission lay down standard clauses for Art. 28 contracts; it did so in Implementing Decision (EU) 2021/915 (optional to use) | Research note (templates) |
| 2026-12-11 | LU-27 | "Significant institutions still file [the register of information] through the CSSF, not directly to the ECB" | CSSF guidance tables (Table 1): an ECB-supervised group reports the consolidated register to the ECB; the 2026 eDesk filing excludes entities under direct ECB supervision | Research note (templates) |
| 2026-12-17 | LU-25 | eDesk filing requires a LuxTrust account | The incident user guide does not name LuxTrust; it refers to the eDesk Authentication User Guide for connection prerequisites | Research note (eDesk runbook) |
