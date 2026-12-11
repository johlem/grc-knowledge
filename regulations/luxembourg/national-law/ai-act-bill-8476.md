---
title: Luxembourg AI Act implementation bill no. 8476 — who supervises AI in Luxembourg (bill, not law)
domain: regulation
jurisdiction: Luxembourg
source: Projet de loi n° 8476, deposited 23.12.2024 — texts/lu/projet-de-loi-8476-ia/ ; dossier https://www.chd.lu/fr/dossier/8476
version: Bill as deposited on 23 December 2024 — checked word-for-word 2026-12-11; later amendments not reflected
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [ai-act, luxembourg, bill-8476, market-surveillance, cssf, cnpd, ilr, ilnas, notifying-authority, fines]
---

# Luxembourg AI Act bill no. 8476

> ⚠️ **Bill, not law.** Deposited 23 December 2024; reported still in committee after the Conseil d'État opinion of 10 July 2026 (parliamentary dossier, not stored). This note reflects the **deposited text**. Check the dossier for amendments before relying on it.

## In one sentence
The bill designates Luxembourg's AI Act authorities: the **CNPD** as default market-surveillance authority and single point of contact, and sectoral authorities — notably the **CSSF** for any AI system placed on the market, put into service or used by an entity it supervises.

## Who it applies to
All operators under the AI Act (providers, deployers, importers, distributors) in Luxembourg; the CSSF route covers CSSF-supervised entities such as banks.

## Key points (deposited text)

### Notifying authorities (Art. 2)
- **ILNAS**, through its department **OLAS**, and the **Commissariat du gouvernement à la protection des données auprès de l'État (CGPD)** — AI Act Art. 28(1) and 70(1).
- **ALMPS** by derogation, for Art. 6(1) systems under Annex I points 11 and 12 (medical devices).

### Notified body (Art. 6)
- The **CNPD** acts as notified body when a high-risk AI system is to be put into service by law-enforcement, immigration or asylum authorities (AI Act Art. 43(1)).

### Market-surveillance authorities (Art. 7)

| Para. | Authority | Scope |
|---|---|---|
| 7(1) | **CNPD** | Default market-surveillance authority (AI Act Art. 70(1)) |
| 7(2) | Autorité de contrôle judiciaire | AI used by courts and the public prosecutor in their judicial functions |
| 7(3) | **CSSF** | AI systems **placed on the market, put into service or used by an entity under its supervision**. For banks in the SSM, the CSSF passes relevant findings to the **ECB** without delay |
| 7(4) | CAA | Same, for entities supervised by the Commissariat aux assurances |
| 7(5) | **ILNAS** | Annex I points 1–10 (where Art. 6(1) applies) and Annex III point 2 (critical infrastructure) |
| 7(6) | **ILR** | By derogation from 7(5): **deployers** of Annex III point 2 systems that are essential or important entities under the NIS2 law, without prejudice to the CSSF's competences under that law and 7(3) |
| 7(7) | ALMPS | Annex I points 11–12 (where Art. 6(1) applies) |
| 7(8) | **ALIA** | Art. 50(2) and (4): marking of AI-generated content and deepfakes |

- **Single point of contact (Art. 13):** the **CNPD**, which also coordinates the authorities (Art. 14).
- **Regulatory sandbox (Art. 12):** the CNPD sets up at least one by **2 August 2026**.

### Fines (Art. 16)
| Breach | Maximum |
|---|---|
| Prohibited practices (AI Act Art. 5) | **€35 000 000 or 7 %** of worldwide turnover |
| Obligations of providers (Art. 16), representatives, importers, distributors, **deployers (Art. 26)**, notified bodies, **transparency (Art. 50)** | **€15 000 000 or 3 %** |
| Incorrect, incomplete or misleading information | **€7 500 000 or 1 %** |
- Higher amount applies; for SMEs and start-ups, the **lower** one. Warnings and reprimands are also possible. Decisions are published. The **CSSF and CAA collect their own fines**.

## What an auditor / regulator expects (bank)
- An AI-system inventory with role and risk class (see `templates/ai-system-classification-worksheet.md`).
- Readiness for **CSSF** market surveillance of AI used by the bank — not the CNPD — once the law is adopted.
- An incident procedure that, per the **commentary on Art. 7**, reports an AI incident that is also a cyber incident to **both** the AI market-surveillance authority and the NIS2 competent authority.

## Practice (Luxembourg bank)
- For a bank, the bill makes the **CSSF** the AI Act market-surveillance authority for AI it places on the market, puts into service **or uses** — broader wording than AI Act Art. 74(6), which targets high-risk systems directly linked to financial services (reading of the texts; confirm the final wording).
- The CNPD remains the GDPR authority: a credit-scoring model can involve the CSSF (AI Act), the CNPD (GDPR) and the CSSF again (DORA).
- Deployer breaches (Art. 26) carry up to €15m or 3 %.

## Pitfalls
- Citing the bill as law.
- Assuming the CNPD supervises a bank's AI use under the AI Act (it is the default, but the CSSF takes over for supervised entities).
- Forgetting ALIA for AI-generated content labelling.
- Relying on the deposited text when amendments may have followed.

## Open points
- Current status and amended text after committee work and the Conseil d'État opinion (10 July 2026).
- The deposited bill predates the 2026 Digital Omnibus; check whether references were updated.

## Vocabulary
- **Notifying authority**: designates and monitors conformity-assessment bodies (AI Act Art. 28).
- **Notified body**: conformity-assessment body allowed to assess high-risk AI systems.
- **Market-surveillance authority**: enforces the AI Act on products and systems on the market (Regulation (EU) 2019/1020).
- **ILNAS / OLAS**: Luxembourg institute for standardisation, accreditation, product safety and quality / its accreditation department.
- **CGPD**: Government commissioner for data protection to the State.
- **ALMPS**: Luxembourg agency for medicines and health products.
- **ALIA**: Luxembourg independent audiovisual authority.
- **CAA**: Commissariat aux assurances (insurance supervisor).
- **SSM**: Single Supervisory Mechanism (ECB supervision of significant banks).
- **Regulatory sandbox**: controlled environment to develop and test AI under supervision (AI Act Chapter VI).
