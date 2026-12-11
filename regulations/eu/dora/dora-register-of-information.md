---
title: DORA register of information — content, critical-function classification, common mistakes
domain: regulation
jurisdiction: EU, Luxembourg
source: DORA Art. 3(22), 28(3); Implementing Regulation (EU) 2024/2956 — texts/eu/dora-its-register-of-information-2024-2956/ ; CSSF RoI submission news (Feb 2026) and guide
version: ITS 2024/2956 of 29 November 2024 (OJ 2.12.2024), checked word-for-word 2026-12-11; CSSF 2026 cycle
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [dora, register-of-information, roi, its-2024-2956, critical-or-important-function, cssf, edesk]
---

# DORA register of information (RoI)

## In one sentence
The full inventory of **all** ICT contractual arrangements (DORA Art. 28(3)), kept at entity, sub-consolidated and consolidated level and filed in the **15 templates** of Implementing Regulation (EU) 2024/2956 — not a list of cloud vendors, and not a list of critical contracts only.

## Who it applies to
Every DORA financial entity. In Luxembourg the **CSSF** collects the register for the entities it receives, and the **ECB** collects consolidated registers of ECB-supervised groups (see "Who you file with" below). Both forward to the ESAs.

## Required content (ITS 2024/2956, Art. 5)
Column codes and closed lists are in Annex I of the ITS (checked); the EBA data model gives the technical format — don't invent values.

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

**Scope rules (Art. 3(2), Annex I B_05.02):**
- all ICT services provided by **direct** ICT third-party providers, **including intra-group** providers;
- **subcontractors** that effectively underpin ICT services supporting a critical or important function (or material part) — i.e. whose disruption would impair security or continuity;
- where an **intra-group** provider uses subcontractors: at least the **first extra-group subcontractor**, even if the function is not critical (B_05.02(d));
- supply chain **rank**: direct provider = 1, subcontractors > 1 (Art. 2).

**Data quality (Art. 3(3)–(4)):** accuracy, completeness, consistency, integrity, uniformity, validity; review regularly and correct errors promptly.

**Format rules (Annex I):**
- **Financial entities**: 20-character **LEI** (ISO 17442).
- **ICT providers** that are legal persons: valid **LEI or EUID** (both where available); providers **established outside the EU: LEI only**; individuals acting in a business capacity may use other codes (Art. 3(5), B_05.01.0020).
- Country ISO 3166-1 alpha-2; currency ISO 4217; dates ISO 8601 `yyyy-mm-dd`; open end date `9999-12-31`.
- Amounts **in units**.
- **ICT service type**: closed list **S01–S19** (Annex III) — e.g. S04 ICT security management, S14 ICT operations incl. MSPs, S17–S19 cloud IaaS / PaaS / SaaS.
- One value per data element; extra rows for extra values (Art. 4(2)).
- Technical CSV conventions (e.g. quoting strings that contain commas) come from the ESA reporting package, not the ITS.

## Official templates and filing format
- **Legal templates:** Annex I of Implementing Regulation (EU) 2024/2956 of **29 November 2024** (OJ **2.12.2024**): **15** linked templates: B_01.01–B_01.03, B_02.01–B_02.03, B_03.01–B_03.03, B_04.01, B_05.01–B_05.02, B_06.01, B_07.01, B_99.01 ✅. The ITS keeps them technology-neutral: open tables with fixed columns, unlimited rows, linked by keys ✅.
- **Filing format:** in practice an **xBRL-CSV package** under the ESA taxonomy, not a free-form spreadsheet. The working material (data model, DPM annotated table layout, validation rules, taxonomy, sample package, filing rules) is on the EBA DORA preparation page 🟡. The illustrative Excel from the EBA and the 2024 dry-run Excel are **not** the filing format 🟡.
- **Who you file with (Luxembourg):** decided by the CSSF *Register of information: guidance tables on submission to the CSSF* (7.4.2025, updated 24.4.2025) 🟡. The CSSF guide to submission error messages (11.2.2026, English only) is the reference for rejected files 🟡.

| Situation of the Luxembourg financial entity | Register | Recipient |
|---|---|---|
| Not part of a group | Individual | CSSF |
| EU parent of a group, supervised by the CSSF | Consolidated | CSSF |
| EU parent of a group, supervised by the **ECB** | Consolidated | **ECB*** |
| Subsidiary, parent outside the EU/EEA | Individual | CSSF |
| Subsidiary, EU parent in Luxembourg supervised by the CSSF | Parent's consolidated | CSSF |
| Subsidiary, EU parent in Luxembourg supervised by the **ECB** | Parent's consolidated | **ECB*** |
| Subsidiary, EU parent in Luxembourg supervised by neither | Individual | CSSF |
| Subsidiary, EU parent in another euro-area country supervised by the **ECB** | Parent's consolidated | **ECB*** |
| Subsidiary, EU parent in another euro-area country, same-sector NCA | Parent's consolidated | That NCA |
| Subsidiary, EU parent in another euro-area country, other-sector NCA | Individual | CSSF |
| Subsidiary, EU parent outside the euro area, same-sector NCA | Parent's consolidated | That NCA |
| Subsidiary, EU parent outside the euro area, other-sector NCA | Individual | CSSF |

\* The ECB wants the register at the **highest level of consolidation within the SSM**, on the prudential scope of consolidation. If that scope includes DORA entities from another (non-banking) sector, their information goes into the group register reported to the ECB (ESAs DORA FAQ No 5).

So a **significant institution's** register goes to the **ECB**, not through CSSF eDesk. The CSSF communiqué of 11.2.2026 limits the eDesk filing to the CSSF to entities **excluding those under direct ECB supervision**.

For a CSSF-supervised Luxembourg parent filing a consolidated register (Table 2): include same-sector subsidiaries in Luxembourg (CSSF-supervised) and in the EU/EEA; exclude same-sector subsidiaries outside the EU/EEA; include other-sector subsidiaries only if they are in Luxembourg and CSSF-supervised.
- Germany, for comparison: BaFin collects through its own macro-enabled Excel template and converts it 🟡.

## How a function is classified
- **Art. 3(22):** a function whose disruption would materially impair the entity's financial performance, the soundness or continuity of its services, or continuing compliance with its authorisation or financial-services law.
- **No official list** (Commission / EIOPA Q&A): the entity decides case by case, considering e.g. whether the function is essential to a key service or legal obligation, impact on financial stability or the real economy, and substitutability.
- The classification feeds the register: **B_06.01** names the function (identifier `F1`, `F2`… per LEI + licensed activity + function), records the **criticality assessment** (Yes / No / Assessment not performed), its date, the **RTO and RPO in hours** (`1` if under 1 h, `0` if undefined) and the impact of discontinuation. **B_02.02** links contract → service → function. **B_07.01** is filled **only** for services supporting a critical or important function: substitutability, reason if not substitutable, date of last audit (`9999-12-31` if none), **exit plan Yes/No**, reintegration possibility, impact of discontinuation, alternative providers identified. A non-critical contract is still in B_02 — just not in B_07.01.
- For services supporting critical functions, B_02.02 also requires notice periods, governing law, country of provision, data storage and **data locations**, data sensitivity and **level of reliance**.

## Practice (Luxembourg bank)
- Usual critical candidates: payments, licence-relevant customer onboarding, regulatory reporting, the core ledger. Usually not: email, marketing site hosting, tools that can be dropped without impairing authorisation. The test is **impact of disruption**, not contract value or vendor size.
- **2026 CSSF cycle:** entities that file with the CSSF (not those under direct ECB supervision) filed via **eDesk between 11 February and 31 March 2026**, as plain CSV files in a zip using ESA folder and file names. The submitting LEI must be known to the CSSF, and someone must hold the eDesk role "DORA Reporting". **Third-country branches** of DORA entity types supervised by the CSSF must now file too (ESA Q&A DORA102–3097, December 2025), within the same window (communiqué 11.2.2026). **Exception:** third-country branches of **credit institutions** with their head office in a third country got until **30 June 2026, on a best-effort basis**, to test the requirement before the next collection on **31 March 2027** (communiqué 17.2.2026, repeated 17.3.2026) 🟡.
- Zip naming: `LEI.IND_Country_Version_ReferenceDate_Timestamp.zip` (or `CON` for consolidated) — otherwise rejected.

## Common mistakes
- Filing only cloud, only outsourcing, or only critical contracts.
- Leaving out intra-group ICT (a parent data centre or group SOC counts).
- Stopping at the direct vendor instead of including underpinning subcontractors (B_05).
- Reusing the EBA outsourcing label or an ISO asset rating as the DORA flag — re-decide against Art. 3(22).
- Flagging a whole vendor critical instead of the function and supporting service.
- Missing identifiers, or trade names instead of legal names. (Providers: LEI or EUID; non-EU providers: LEI only.)
- Leaving RTO/RPO at `0` (undefined) for a critical function — it shows the BIA is missing.
- Free text in closed fields; amounts in thousands.
- Wrong zip naming.
- Relying on the 2024 dry-run tolerance for partial registers.
- Filing on the last day — file early to fix validation errors.

## What it does not replace
Art. 30 contract clauses, exit plans, or the yearly cost-and-loss report. The register is what the CSSF and ESAs use to see concentration and designate CTPPs.

## Open points
- CSSF filing details (window, eDesk role, zip naming, error guide) come from CSSF pages not stored in the repo.
- "No official list of critical functions" relies on an EIOPA/Commission Q&A not stored in the repo.

## Vocabulary
- **xBRL-CSV**: a reporting format that packs CSV tables with metadata linking each column to a taxonomy, so supervisors can validate them automatically.
- **DPM (Data Point Model)**: the EBA's dictionary that defines every reportable data point and its validation rules.
- **RoI**: register of information.
- **ITS**: implementing technical standard.
- **LEI**: Legal Entity Identifier, 20-character global company code (ISO 17442).
- **EUID**: European Unique Identifier of companies in EU business registers (Directive (EU) 2017/1132).
- **Rank**: position of a provider in the ICT service supply chain (1 = direct).
- **RTO / RPO**: recovery time / point objective, reported in hours in B_06.01.
- **Intra-group provider**: a group company providing ICT services to the entity.
- **Subcontractor**: a provider's own supplier in the supply chain.
- **Substitutability**: how easily a service or provider can be replaced.
- **eDesk**: the CSSF online portal.
- **CTPP**: critical ICT third-party provider.
