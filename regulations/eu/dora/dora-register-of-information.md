---
title: DORA register of information — content, critical-function classification, common mistakes
domain: regulation
jurisdiction: EU, Luxembourg
source: DORA Art. 3(22), 28(3); Implementing Regulation (EU) 2024/2956 — https://eur-lex.europa.eu/eli/reg_impl/2024/2956/oj/eng ; CSSF RoI submission news (Feb 2026) and guide
version: ITS 2024/2956 of 29 November 2024; CSSF 2026 cycle; read 2026-12-11
last_reviewed: 2026-12-11
verification: unverified   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, register-of-information, roi, its-2024-2956, critical-or-important-function, cssf, edesk]
---

# DORA register of information (RoI)

## In one sentence
The full inventory of **all** ICT contractual arrangements (DORA Art. 28(3)), kept at entity, sub-consolidated and consolidated level and filed in the **15 templates** of Implementing Regulation (EU) 2024/2956 — not a list of cloud vendors, and not a list of critical contracts only.

## Who it applies to
Every DORA financial entity. In Luxembourg the **CSSF** collects the register and forwards it to the ESAs.

## Required content (ITS 2024/2956, Art. 5)
Column codes and closed lists are in Annex I of the ITS and the EBA data model — don't invent values.

| Template | Holds |
|---|---|
| B_01.01 | Entity maintaining the register (entity / sub-consolidated / consolidated) |
| B_01.02 | Entities in the consolidation scope — LEI, legal name, country of licence, entity type (closed list), parent LEI mandatory |
| B_01.03 | Branches |
| B_02.01 | Each contractual arrangement — general information |
| B_02.02 | Specific information: ICT service and the function it supports |
| B_02.03 | Link between an intra-group arrangement and an external provider in the same supply chain |
| B_03.01 | Entity signing to receive the service |
| B_03.02 | ICT third-party provider signing to provide it |
| B_03.03 | Group entity providing ICT services inside the group |
| B_04.01 | Entities using the service |
| B_05.01 | Direct providers and subcontractors |
| B_05.02 | ICT service supply chain |
| B_06.01 | Identification of functions |
| B_07.01 | Assessment of ICT services supporting a critical or important function (or a material part) |
| B_99.01 | Entity's own terms and the closed lists used |

**Scope rules:** all ICT services from direct providers, **including intra-group**; **subcontractors** where they effectively underpin a service supporting a critical or important function.

**Format rules:** 20-character **LEI** (ISO 17442); country ISO 3166-1 alpha-2; dates `yyyy-mm-dd`; closed lists for entity type, country, ICT service type; amounts **in units**; keys filled; strings containing commas quoted.

## How a function is classified
- **Art. 3(22):** a function whose disruption would materially impair the entity's financial performance, the soundness or continuity of its services, or continuing compliance with its authorisation or financial-services law.
- **No official list** (Commission / EIOPA Q&A): the entity decides case by case, considering e.g. whether the function is essential to a key service or legal obligation, impact on financial stability or the real economy, and substitutability.
- The classification feeds the register: **B_06.01** names the function, **B_02.02** links contract → service → function, **B_07.01** is filled **only** for services supporting a critical or important function (substitutability, exit, audit, impact, alternatives). A non-critical contract is still in B_02 — just not in B_07.01.

## Practice (Luxembourg bank)
- Usual critical candidates: payments, licence-relevant customer onboarding, regulatory reporting, the core ledger. Usually not: email, marketing site hosting, tools that can be dropped without impairing authorisation. The test is **impact of disruption**, not contract value or vendor size.
- **2026 CSSF cycle:** entities not supervised by the ECB filed via **eDesk between 11 February and 31 March 2026**, as plain CSV files in a zip using ESA folder and file names. The submitting LEI must be known to the CSSF, and someone must hold the eDesk role "DORA Reporting". Third-country branches of credit institutions: best-effort deadline 30 June 2026.
- Zip naming: `LEI.IND_Country_Version_ReferenceDate_Timestamp.zip` (or `CON` for consolidated) — otherwise rejected.

## Common mistakes
- Filing only cloud, only outsourcing, or only critical contracts.
- Leaving out intra-group ICT (a parent data centre or group SOC counts).
- Stopping at the direct vendor instead of including underpinning subcontractors (B_05).
- Reusing the EBA outsourcing label or an ISO asset rating as the DORA flag — re-decide against Art. 3(22).
- Flagging a whole vendor critical instead of the function and supporting service.
- Missing LEIs or trade names instead of legal names.
- Free text in closed fields; amounts in thousands.
- Wrong zip naming.
- Relying on the 2024 dry-run tolerance for partial registers.
- Filing on the last day — file early to fix validation errors.

## What it does not replace
Art. 30 contract clauses, exit plans, or the yearly cost-and-loss report. The register is what the CSSF and ESAs use to see concentration and designate CTPPs.

## Open points
- ITS 2024/2956 not yet in `texts/eu/`; template details here come from the research note — check Annex I before filling.
- Some sources behind this note are secondary (SpringLex, Advisera): verify against the ITS and CSSF guide.

## Vocabulary
- **RoI**: register of information.
- **ITS**: implementing technical standard.
- **LEI**: Legal Entity Identifier, 20-character global company code (ISO 17442).
- **Intra-group provider**: a group company providing ICT services to the entity.
- **Subcontractor**: a provider's own supplier in the supply chain.
- **Substitutability**: how easily a service or provider can be replaced.
- **eDesk**: the CSSF online portal.
- **CTPP**: critical ICT third-party provider.
