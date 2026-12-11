---
title: DORA — overview for a Luxembourg bank
domain: regulation
jurisdiction: EU (with Luxembourg practice)
source: Regulation (EU) 2022/2554, OJ L 333, 27.12.2022 — https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng ; Delegated Regulation (EU) 2024/1774 ; Delegated Regulation (EU) 2025/301
version: OJ text of 27 December 2022 (later corrigenda not checked); 2025/301 Art. 5 checked against the official text 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, ict-risk, incident-reporting, tlpt, third-party-risk, register-of-information, cssf]
---

# DORA — Digital Operational Resilience Act

## In one sentence
EU regulation, applicable since **17 January 2025**, that requires financial entities to manage ICT risk, report major ICT incidents, test their resilience, control their ICT third-party providers and may share threat information.

## Who it applies to
- The financial entities listed in **Article 2(1)(a)–(u)**: credit institutions, payment and e-money institutions, investment firms, crypto-asset service providers, CSDs, CCPs, trading venues, trade repositories, AIFMs, management companies, data reporting service providers, insurance and reinsurance undertakings and intermediaries, IORPs, credit rating agencies, critical benchmark administrators, crowdfunding providers, securitisation repositories.
- ICT third-party providers are **not** "financial entities"; they fall under the oversight regime (Art. 2(2), Art. 31–44).
- Some lightly regulated entities are outside or only partly inside scope (recitals 37–39; Art. 2(3)–(4)).
- **Proportionality** (Art. 4): duties scale with size, risk profile and complexity. Microenterprises and Art. 16(1) entities may use a **simplified ICT risk framework** (Art. 16).

## Key requirements
Five pillars (Art. 1):

| Pillar | Articles | Essentials |
|---|---|---|
| ICT risk management | 5–16 | Management body accountable (Art. 5); ICT risk framework (Art. 6); protection, detection, response and recovery, backup, learning (Art. 7–14); simplified regime (Art. 16). Detailed by **Delegated Regulation (EU) 2024/1774** (RTS under Art. 15 and 16(3), drafted jointly by the ESAs). |
| Incident reporting | 17–23 | Classification of major incidents (Art. 18; criteria and thresholds in RTS 2024/1772 — see `dora-major-incident-classification.md`); reporting (Art. 19): **initial notification → intermediate report(s) → final report** once root cause and actual impact are known. **Deadlines are in the Art. 20 RTS — Delegated Regulation (EU) 2025/301, Art. 5 — not in Art. 19:** initial ≤ 4 h from classification as major and ≤ 24 h from awareness; intermediate ≤ 72 h from the initial notification; final ≤ one month after the (latest) intermediate report. The weekend/bank-holiday "noon next working day" relief (Art. 5(4)) does **not** apply to credit institutions' initial and intermediate reports (Art. 5(5)). Art. 23 pulls payment-related operational/security incidents of banks, payment institutions, AISPs and e-money institutions into this chapter. Voluntary notification of significant cyber threats. |
| Resilience testing | 24–27 | Testing programme for all except microenterprises. **TLPT at least every 3 years** only for entities identified by the authority (excluding Art. 16(1) entities and microenterprises); scope validated by the authority (Art. 26). Significant credit institutions (Art. 6(4) of Reg. 1024/2013) may use **only external testers**. |
| ICT third-party risk | 28–30 | Entity remains **fully responsible** (Art. 28); **register of information** of **all** ICT contractual arrangements, at entity and consolidated level, flagging critical or important functions; at least yearly report to the authority (Art. 28(3)); minimum contract clauses — audit, access, exit, subcontracting (Art. 30). |
| Oversight of CTPPs | 31–44 | Critical ICT third-party providers overseen by the ESAs as Lead Overseers. |
| Information sharing | 45 | Voluntary threat-intelligence sharing arrangements. |

## What an auditor / regulator expects
- ICT risk framework and strategy **approved by the management body**.
- Risk assessment and controls mapped to Art. 6–14 and Delegated Regulation 2024/1774.
- Incident classification criteria and a **worked major-incident file** (initial, intermediate, final).
- Testing programme; if designated, TLPT with authority-validated scope, tester independence and remediation.
- **Complete register of information** with critical or important functions flagged, plus the annual Art. 28(3) report.
- Contracts meeting Art. 30 (audit, access, exit, subcontracting).
- Evidence that the entity, not the vendor, owns compliance.

## Practice (Luxembourg bank)
- The CSSF confirms DORA applies since 17 January 2025 to the financial entities it supervises.
- Luxembourg layer: **Circular CSSF 25/882** (ICT third-party services, as amended), **25/893** (major ICT-incident and significant cyber-threat reporting), **25/892** (aggregated annual costs and losses of major ICT incidents, per joint ESA guidelines), **26/915** of 27 August 2026 (extends the set to certain third-country branches). See `regulations/luxembourg/cssf/cssf-dora-circulars.md`.
- Pre-DORA Circulars **20/750** and **22/806** were realigned: for DORA entities, DORA prevails on ICT risk and ICT outsourcing.
- **Worked example:** a bank uses a cloud core-banking provider. It records the arrangement in the register of information, decides whether it supports a critical or important function, keeps the Art. 30 clauses in the contract, and, if a major ICT incident hits payments, files through the **CSSF channel under Circular 25/893**, not only in an internal ticket.

## Pitfalls
- Treating DORA as "ISO 27001 plus a policy".
- Forgetting that outsourcing does not transfer legal responsibility (Art. 28).
- A register covering only cloud, or only critical functions — it must cover **all** ICT contractual arrangements.
- Assuming TLPT is universal — it applies only to identified entities, with authority-validated scope.
- Looking for reporting deadlines in Art. 19 — they are in RTS 2025/301.
- Applying the weekend-to-noon rule to a bank's initial or intermediate report (excluded by 2025/301 Art. 5(5)).
- Missing Art. 23 for payment-related incidents.
- Third-country branch scope was only settled in Luxembourg in August 2026 (Circular 26/915).

## Open points
- Corrigenda to the 27 December 2022 OJ text: not checked.

## Related
- [ECB cloud guide and SSM ICT priorities](../ecb-ssm/README.md)
- `mappings/incident-reporting-dora-nis2-gdpr-ai-act.md`
- `mappings/dora-iso-27001-crosswalk.md`
- `regulations/eu/dora/dora-register-of-information.md`
- `regulations/eu/dora/dora-major-incident-classification.md`
- `regulations/luxembourg/cssf/tlpt-tiber-lu.md` — TLPT and TIBER-LU

## Vocabulary
- **Financial entity**: an entity listed in DORA Art. 2(1).
- **ICT risk**: risk to network and information systems that could compromise availability, integrity, confidentiality or continuity of services.
- **Major ICT-related incident**: an incident with high adverse impact, classified under Art. 18 criteria; must be reported.
- **Significant cyber threat**: a threat that could cause a major incident; notification is voluntary.
- **Critical or important function**: a function whose disruption would materially impair performance, soundness or continuity of services.
- **ICT third-party service provider**: a company providing ICT services (cloud, software, data, etc.) to a financial entity.
- **CTPP**: critical ICT third-party provider, designated by the ESAs and directly overseen.
- **Register of information**: the inventory of all ICT contractual arrangements required by Art. 28.
- **TLPT**: threat-led penetration testing — red-team test on live production systems based on real threat intelligence.
- **RTS / ITS**: regulatory / implementing technical standards that detail a regulation.
- **ESAs**: European Supervisory Authorities — EBA, ESMA, EIOPA.
- **Proportionality**: duties adapted to size, risk profile and complexity.
- **Simplified ICT risk management framework**: lighter regime of Art. 16 for microenterprises and listed entities.
- **AISP**: account information service provider (payment services).
