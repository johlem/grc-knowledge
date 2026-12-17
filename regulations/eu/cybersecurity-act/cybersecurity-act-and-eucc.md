---
title: Cybersecurity Act (Regulation (EU) 2019/881), EUCC certification scheme (Implementing Regulation (EU) 2024/482) and the 2026 revision proposal
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2019/881, OJ L 151, 7.6.2019 ; Regulation (EU) 2025/37 (managed security services), OJ L, 15.1.2025 ; Commission Implementing Regulation (EU) 2024/482 (EUCC), OJ L, 7.2.2024 ; Commission proposal COM(2026) 11, 20.1.2026 (procedure 2026/0011(COD)) — EUR-Lex and Commission pages, not stored
version: texts read on EUR-Lex 2026-12-17
last_reviewed: 2026-12-17
verification: partial   # official sources, not stored — see VERIFICATION.md
tags: [cybersecurity-act, csa, enisa, certification, eucc, common-criteria, managed-security-services, csa2]
---

# Cybersecurity Act and EU cybersecurity certification

## In one sentence
The Cybersecurity Act gives **ENISA** a permanent mandate and creates a **European cybersecurity certification framework** for ICT products, services and processes (and, since 2025, **managed security services**); **EUCC** is the first scheme adopted under it, for products evaluated with **Common Criteria**.

## Who it applies to
- Certification is **voluntary** unless Union or Member State law makes it mandatory (Art. 56(2)).
- Manufacturers and providers that seek certification; Member States (national cybersecurity certification authorities, Art. 58); conformity assessment bodies.
- Buyers (banks included) use certificates as assurance evidence; other laws may refer to them (e.g. CRA conformity).

## Key requirements

### Regulation (EU) 2019/881
- Adopted 17 April 2019, OJ L 151 of 7 June 2019. ENISA is set up **for an indefinite period** (Art. 68). Art. 58, 60, 61, 63, 64 and 65 apply from **28 June 2021** (Art. 69).
- **Assurance levels** (Art. 52): **basic** (at least a review of technical documentation), **substantial** (against known risks and attackers with limited skills and resources; check for publicly known vulnerabilities, functional testing), **high** (against state-of-the-art attacks by actors with significant skills and resources; includes penetration testing).
- **Self-assessment** of conformity only for **basic** level, low-risk products (Art. 53).
- The Commission regularly assesses whether schemes should become **mandatory** (Art. 56(3)).
- **National cybersecurity certification authorities** independent of the entities they supervise, with issuing and supervision strictly separated (Art. 58).

### Amendment — Regulation (EU) 2025/37 (managed security services)
- Adopted 19 December 2024, OJ L of 15 January 2025; extends the certification framework to **managed security services** (services such as incident handling, penetration testing, security audits and consulting), so that future EU schemes can certify them.

### EUCC — Implementing Regulation (EU) 2024/482
- Adopted 31 January 2024, OJ L of 7 February 2024; **applies from 27 February 2025** (Art. 50).
- Based on **Common Criteria (ISO/IEC 15408)** and the **Common Evaluation Methodology (ISO/IEC 18045)** (Art. 2).
- Certificates at assurance level **substantial** (vulnerability analysis AVA_VAN.1 or 2) or **high** (AVA_VAN.3 to 5) (Art. 4).
- Certificate validity **does not exceed 5 years** unless the national authority approves otherwise (Art. 12(2)–(3)).
- Self-assessment cannot replace EUCC certification (Art. 6).
- Holders monitor vulnerabilities, perform a **vulnerability impact analysis** and send the report to the certification body without undue delay (Art. 33–35); remediation is proposed under Art. 36.

### Revision proposal — "Cybersecurity Act 2" (not adopted)
- Commission proposal **COM(2026) 11** of **20 January 2026** (procedure 2026/0011(COD)): would **repeal Regulation 2019/881**, revise ENISA's mandate, amend the certification framework and add an EU framework for **ICT supply chain security** against non-technical (third-country supplier) risks. A companion proposal (COM(2026) 13) amends NIS2.
- Status when read: in negotiation (Council working documents comparing the proposal and the Council mandate dated August–September 2026). Check the procedure file before relying on it.

## What an auditor / regulator expects
- Certificates are evidence, not a substitute for DORA or NIS2 due diligence: check scope (target of evaluation), assurance level, validity and vulnerability history.

## Practice
When a bank buys a hardware security module or a smartcard-based authentication product, ask for an **EUCC certificate** (or a recognised Common Criteria certificate), check the **target of evaluation** covers the configuration you will deploy, and note the expiry date in the register of information.

## Pitfalls
- Assuming EU certification is mandatory: it is voluntary unless another act requires it.
- Treating a certificate as valid for every configuration: it covers the evaluated target and version only.
- Citing the CSA2 proposal as law.

## Related
- `../cyber-resilience-act/cra-overview.md` · `../nis2/nis2-measures-and-incident-reporting.md`

## Vocabulary
- **ENISA**: EU Agency for Cybersecurity.
- **Certification scheme**: set of rules and evaluation methods for a type of product, service or process.
- **Common Criteria (ISO/IEC 15408)**: international standard for security evaluation of IT products.
- **AVA_VAN**: the Common Criteria vulnerability analysis component; higher number = stronger attacker assumed.
- **Target of evaluation (TOE)**: the exact product and configuration evaluated.
- **Managed security service**: security service run for a client (incident handling, pentest, audit, consulting).
