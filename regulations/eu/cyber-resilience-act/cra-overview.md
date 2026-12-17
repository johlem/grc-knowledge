---
title: Cyber Resilience Act (Regulation (EU) 2024/2847) — overview, dates, vulnerability and incident reporting
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2024/2847, OJ L, 20.11.2024 — texts/eu/cyber-resilience-act/
version: OJ text of 20 November 2024; checked word for word 2026-12-17
last_reviewed: 2026-12-17
verification: verified   # verified | partial | unverified — see VERIFICATION.md
tags: [cra, cyber-resilience-act, products-with-digital-elements, secure-by-design, vulnerability-handling, sbom, actively-exploited-vulnerability, ce-marking, open-source]
---

# Cyber Resilience Act (CRA)

## In one sentence
Product law: hardware and software **with digital elements** sold in the EU must meet **essential cybersecurity requirements** (secure by design, no known exploitable vulnerabilities, security updates for the support period) and manufacturers must **report actively exploited vulnerabilities and severe incidents** — reporting from **11 September 2026**, full application **11 December 2027**.

## Who it applies to
- **Products with digital elements** — "a software or hardware product and its remote data processing solutions, including software or hardware components being placed on the market separately" (Art. 3(1)) — whose intended or reasonably foreseeable use includes a data connection to a device or network (Art. 2(1)).
- Obligations fall on **manufacturers** (Art. 13–14), importers, distributors, and **open-source software stewards** (Art. 24, lighter regime).
- **Excluded** (Art. 2(2)–(4)): products under the medical device (2017/745) and in-vitro diagnostic (2017/746) regulations, motor vehicles (2019/2144), aviation products certified under 2018/1139, and marine equipment (Directive 2014/90/EU).
- **Cloud and SaaS**: cloud solutions are "remote data processing" under the CRA only where they meet the Art. 3(2) definition (linked to a product); cloud services designed outside the responsibility of a product manufacturer are out of scope — **NIS2** covers cloud computing services (recital 12).

## Key dates (Art. 71, 69)
| Date | What applies |
|---|---|
| 10 December 2024 | Entry into force (twentieth day after the OJ of 20.11.2024) |
| **11 June 2026** | Chapter IV (Art. 35–51) — notification of conformity assessment bodies |
| **11 September 2026** | **Art. 14 reporting obligations** |
| **11 December 2027** | Everything else |

- Products placed on the market **before 11 December 2027** are covered only if substantially modified afterwards (Art. 69(2)) — **but Art. 14 reporting applies to them too** (Art. 69(3)).

## Key requirements

### Essential requirements — Annex I
- **Part I (product properties)**: designed on the basis of a risk assessment; placed on the market **without known exploitable vulnerabilities**; **secure by default** configuration with reset; vulnerabilities fixable through **security updates** (automatic by default with opt-out where applicable); protection against unauthorised access; confidentiality and integrity of data; **data minimisation**; availability and DoS resilience; reduced attack surface; exploitation mitigation; logging of relevant internal activity.
- **Part II (vulnerability handling)**: identify and document components, including an **SBOM** in a commonly used, machine-readable format covering at least top-level dependencies; remediate without delay, security updates separate from feature updates where feasible; regular tests and reviews; public disclosure of fixed vulnerabilities; **coordinated vulnerability disclosure** policy and a contact address; secure (where applicable automatic) distribution of updates; security updates **free of charge** (unless agreed otherwise for tailor-made B2B products).

### Manufacturer obligations — Art. 13
- Cybersecurity risk assessment, kept up to date and included in the technical documentation.
- Due diligence on third-party components, **including open-source** components; report vulnerabilities found in a component to whoever maintains it.
- **Support period** reflecting the expected time of use — **at least five years** unless the product is expected to be used for less (Art. 13(8)); each security update stays available **at least 10 years** after issue or for the rest of the support period, whichever is longer (Art. 13(9)).
- Technical documentation and EU declaration of conformity kept **10 years** after placing on the market or for the support period, whichever is longer.

### Reporting — Art. 14 (via the ENISA **single reporting platform**, to the coordinator CSIRT and ENISA simultaneously)
| Event | Early warning | Notification | Final report |
|---|---|---|---|
| **Actively exploited vulnerability** | ≤ **24 h** from awareness | ≤ **72 h** | ≤ **14 days** after a corrective or mitigating measure is available |
| **Severe incident** affecting product security | ≤ **24 h** | ≤ **72 h** | ≤ **one month** after the incident notification |

- **Severe** = negatively affects (or can affect) the ability of the product to protect availability, authenticity, integrity or confidentiality of sensitive or important data or functions, **or** has led (or can lead) to malicious code in the product or in users' systems (Art. 14(5)).
- The coordinator CSIRT may ask for an intermediate report (Art. 14(6)).

### Product classes — Art. 7–8, Annex III–IV
- **Important products, class I** (Annex III), e.g. identity management and PAM software, browsers, **password managers**, anti-malware, **VPN**, network management, **SIEM**, boot managers, PKI software, **operating systems**, routers, modems and switches, smart-home assistants and security products, connected toys, some wearables.
- **Important products, class II** (Annex III): hypervisors and container runtimes, **firewalls and IDS/IPS**, tamper-resistant microprocessors and microcontrollers.
- **Critical products** (Annex IV): hardware devices with security boxes, smart meter gateways and other devices for advanced security purposes, **smartcards and secure elements**.
- The class decides the conformity assessment route (Art. 32): self-assessment is not available for every class.

### Penalties — Art. 64
- Annex I and Art. 13–14 breaches: up to **€15 000 000 or 2.5 %** of worldwide annual turnover, whichever is higher (64(2)); other listed obligations: €10 000 000 or 2 % (64(3)); incorrect or misleading information: €5 000 000 or 1 % (64(4)).
- Under Art. 64(10), the fines of paragraphs 3 to 9 do not apply to micro and small manufacturers that miss the **24 h early-warning** deadlines, nor to any infringement by **open-source software stewards**.

## What an auditor / regulator expects (manufacturer)
- Risk assessment, SBOM, vulnerability-handling process and CVD policy.
- Declared **support period** with its justification in the technical documentation.
- A 24 h reporting capability toward the ENISA platform since **11 September 2026**.
- Conformity assessment route matching the product class; CE marking from 11 December 2027.

## Practice
- **A bank as a buyer**: add CRA clauses to procurement of products with digital elements (support period, update policy, SBOM on request, CE marking after 11 December 2027). CRA does not replace DORA due diligence on the supplier.
- **An in-house or independent developer** shipping an Android app or a CLI tool commercially in the EU is a manufacturer: SBOM, CVD contact, support period and the 24 h reporting process are needed; a non-commercial free and open-source project is treated differently (see the open-source steward regime of Art. 24 and the recitals).

## Pitfalls
- Waiting for December 2027: **Art. 14 reporting has applied since 11 September 2026**, also to products already on the market (Art. 69(3)).
- Assuming SaaS is covered (it is under NIS2, not CRA — recital 12).
- Confusing "actively exploited vulnerability" (final report 14 days after the fix is available) with "severe incident" (one month after notification).

## Related
- `../nis2/nis2-measures-and-incident-reporting.md` · `../../../mappings/incident-reporting-dora-nis2-gdpr-ai-act.md`

## Vocabulary
- **Product with digital elements**: hardware or software, and its remote data processing, sold in the EU.
- **Manufacturer**: who develops or manufactures the product, or has it designed, developed or manufactured, and markets it under its own name or trademark, "whether for payment, monetisation or free of charge" (Art. 3(13)).
- **Actively exploited vulnerability**: a vulnerability with reliable evidence that a malicious actor has exploited it without the owner's permission (Art. 3(42)).
- **SBOM (software bill of materials)**: formal record of the components of a product and their supply-chain relationships (Art. 3(39)).
- **CVD**: coordinated vulnerability disclosure.
- **Open-source software steward**: a legal person, other than a manufacturer, that systematically supports the development of free and open-source products intended for commercial activities (Art. 3(14)).
- **Support period**: time during which the manufacturer handles vulnerabilities and provides updates.
- **CE marking**: mark showing conformity with EU product law.
