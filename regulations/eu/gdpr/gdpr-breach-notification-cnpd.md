---
title: GDPR personal data breach notification — Art. 33–34 and the CNPD procedure (Luxembourg)
domain: regulation
jurisdiction: EU, Luxembourg
source: GDPR Art. 33–34 (texts/eu/gdpr/) ; CNPD page "Violation de données" — https://cnpd.public.lu/fr/professionnels/obligations/obligations-rgpd/violation-de-donnees/violation-donnees-rgpd.html ; CNPD form V2
version: GDPR Art. 33–34 checked word-for-word 2026-12-11; CNPD procedure from research (CNPD pages, not stored)
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [gdpr, data-breach, article-33, article-34, cnpd, luxembourg, incident-reporting]
---

# GDPR breach notification and the CNPD

## In one sentence
A personal data breach likely to result in a risk to individuals must be notified to the **CNPD** without undue delay and, where feasible, within **72 hours of becoming aware** — in Luxembourg by **emailing the CNPD Word form to databreach@cnpd.lu**; there is no special regime for banks.

## Who it applies to
Every controller (and processors, towards their controller). Financial institutions follow the same rules and form.

## Key requirements (GDPR, checked)
- **Art. 33(1)**: notify the competent supervisory authority **without undue delay and, where feasible, ≤ 72 h after becoming aware**, unless the breach is **unlikely to result in a risk**. Late notification must give **reasons for the delay**.
- **Art. 33(2)**: the **processor** notifies the controller **without undue delay**.
- **Art. 33(3)** minimum content: nature of the breach (categories and approximate numbers of data subjects and records, where possible); DPO or contact point; likely consequences; measures taken or proposed, including mitigation.
- **Art. 33(4)**: information may be provided **in phases** without undue further delay.
- **Art. 33(5)**: **document every breach** (facts, effects, remedial action), notified or not.
- **Art. 34(1)–(2)**: if **high risk**, inform the data subjects without undue delay, in clear and plain language, with the Art. 33(3)(b)–(d) information.
- **Art. 34(3)** — no communication needed if: data rendered unintelligible (e.g. **encryption**); later measures make the high risk unlikely; or disproportionate effort → **public communication** instead. **Art. 34(4)**: the authority may require it.

## CNPD procedure (per research — CNPD pages, not stored)
- **No web portal**: email the official **Word form (V2, EN or FR)** to **databreach@cnpd.lu**. Don't attach the breached personal data. Optional encryption with the CNPD's **GPG** public key.
- The form supports **preliminary, complete or complementary/amended** notifications; follow-ups quote the **CNPD notification number**. Sections: stakeholders, chronology (`JJ/MM/YY HH:MM`), detection and cause, data categories (incl. economic and financial), data subjects, CIA impact and risk level, measures before and after, information to data subjects, cross-border and other notifications; a field for **reasons if > 72 h**.
- The CNPD acknowledges receipt electronically, may verify authenticity, and may ask whether data subjects must be informed.
- The online form on cnpd.public.lu is for **complaints**, not breach notification.
- No financial-sector circular, deadline or channel. The CNPD's 2018 experience note gives financial examples: financial data sent by mistake to a regulated recipient who confirms deletion → **notify the CNPD**, informing individuals may not be needed; same data obtained by **hacking** for possible fraud → **notify the CNPD and the individuals**.
- Risk assessment: CNPD points to **WP29 Guidelines WP 250** on breach notification.
- The 24-hour regime of Regulation (EU) No 611/2013 applies only to public electronic communications providers, not to banks.

## What an auditor / regulator expects
- A breach register covering **all** breaches (Art. 33(5)).
- A documented risk assessment per breach (notify / don't notify / inform individuals) with the time of **awareness** recorded.
- Copies of CNPD notifications and acknowledgements, follow-ups with the notification number.
- Processor contracts and procedures ensuring the processor informs the bank in time.

## Practice (Luxembourg bank)
- One incident can need **three files**: CSSF (DORA), **CNPD (GDPR, 72 h, weekends included)**, and possibly the AI Act authority — see `mappings/incident-reporting-dora-nis2-gdpr-ai-act.md`. CSSF reporting does **not** replace the CNPD notification.
- Customer data exfiltrated in a cyber attack → expect CNPD notification **and** customer communication unless the data was encrypted and keys not compromised.

## Pitfalls
- Waiting for the full picture before notifying: use a **preliminary** notification and complete it in phases.
- Starting the 72 h at detection by a third party instead of when the controller **became aware** — and not recording that time.
- Using the CNPD complaints form.
- Recording only notified breaches.

## Open points
- CNPD pages and form not stored: channel, form version and examples are from research.

## Vocabulary
- **Personal data breach**: breach of security leading to accidental or unlawful destruction, loss, alteration, unauthorised disclosure of or access to personal data.
- **Becoming aware**: the moment the controller has reasonable certainty a breach occurred (WP 250).
- **CNPD**: Commission nationale pour la protection des données.
- **WP 250**: Article 29 Working Party guidelines on breach notification, endorsed by the EDPB.
- **GPG**: GNU Privacy Guard, used to encrypt the email.
