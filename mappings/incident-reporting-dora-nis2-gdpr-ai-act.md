---
title: Incident reporting cheat sheet — DORA, NIS2, GDPR, AI Act (Luxembourg bank)
domain: mapping
jurisdiction: EU, Luxembourg
source: Delegated Regulation (EU) 2025/301 Art. 5; DORA Art. 18–19, 23; Circular CSSF 25/893; NIS2 Art. 4, 23; GDPR Art. 33–34; AI Act Art. 3(49), 73, 113 (consolidated 02024R1689-20260727)
version: Texts in texts/eu/ checked on 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [incident-reporting, dora, nis2, gdpr, ai-act, cssf, cnpd, deadlines, cheat-sheet]
---

# Incident reporting cheat sheet

## In one sentence
One outage at a Luxembourg bank can start up to four separate reporting clocks; they do not cancel each other, except that NIS2 reporting usually falls away under NIS2 Art. 4 because DORA covers it.

## The four clocks

| | DORA | NIS2 | GDPR | AI Act |
|---|---|---|---|---|
| **Who reports** | The financial entity (the bank) | Essential or important entity, if still in NIS2 scope | Controller. A processor tells the controller without undue delay (Art. 33(2)) | Provider of a high-risk AI system. The deployer informs the provider |
| **To whom** | **CSSF**, via eDesk "DORA Major ICT-related Incident Notification" or the S3 API. Fallback: ictrisksupervision@cssf.lu, with reasons, still within the deadline (Circular 25/893) | CSIRT or competent authority. For a Luxembourg bank the NIS2 authority is the **CSSF**, not the ILR | Supervisory authority (Art. 55) — in Luxembourg the **CNPD**: email the CNPD Word form to **databreach@cnpd.lu** (no portal). If high risk: also the data subjects (Art. 34) | **Market-surveillance authority** of the Member State where the incident occurred — in Luxembourg, the **CSSF** for supervised entities under **bill 8476** (not yet law) |
| **Trigger** | ICT-related incident classified as **major** (Art. 18 + RTS 2024/1772): critical services affected **and** either a successful malicious unauthorised access or ≥ 2 other thresholds (e.g. > 10 % / > 100 000 clients, > 24 h duration or > 2 h downtime on critical ICT, 2+ Member States, > €100 000). Significant cyber threats: voluntary. Clients told without undue delay if their financial interests are affected | **Significant incident** (Art. 23(1), (3)) | **Personal data breach**, unless unlikely to result in a risk to rights and freedoms. Data subjects only if high risk and no Art. 34(3) exception | **Serious incident** (Art. 3(49)) involving a high-risk AI system placed on the EU market (Art. 73) |
| **Deadlines** | **Initial:** as early as possible, within **4 h of classification as major** and no later than **24 h from awareness**; if classified major later than 24 h after awareness: 4 h from classification. **Intermediate:** within **72 h of the initial notification**, even if nothing changed; updated without undue delay and when regular activities are recovered. **Final:** **one month** after the (latest) intermediate report. Can't meet a deadline? Tell the CSSF before it expires, with reasons (Art. 5(3)) | **Early warning:** within **24 h of awareness**. **Notification:** within **72 h of awareness**. Intermediate: on request. **Final:** **one month after the 72 h notification**; if still ongoing, a progress report then and a final report within one month of handling the incident | **Authority:** without undue delay and, where feasible, within **72 h of awareness**; late notice must explain the delay; information may come in phases. **Data subjects:** without undue delay, no hour figure | Immediately once a causal link (or its reasonable likelihood) is established, and at the latest **15 days** from awareness. **2 days** for a widespread infringement or an Art. 3(49)(b) incident. **10 days** if a person died (Art. 73(4)). An incomplete initial report is allowed |

## ⚠️ Weekend / bank-holiday rule (DORA)
2025/301 Art. 5(4) allows filing **by noon of the next working day** when a deadline falls on a weekend or bank holiday. But **Art. 5(5) excludes credit institutions** (and CCPs, trading-venue operators and NIS2 essential/important entities) **for the initial notification and the intermediate report**. **For a bank, only the final report benefits from the noon rule.** GDPR's 72 h also runs through weekends.

## How a bank should run the clocks
- **DORA is the operating clock.** 2025/301 Art. 5 sets the 4 h / 24 h / 72 h / one-month cascade; Circular CSSF 25/893 points banks to it and to eDesk. The 72 h run from **submission of the initial notification**, not from awareness. The month runs from the **intermediate report**, not from the incident.
- **NIS2 is a different cascade**: 24 h and 72 h both from awareness; final report one month after the 72 h notification. For a bank, **do not file a second ICT report to the ILR**: NIS2 Art. 4 disapplies NIS2 reporting where DORA is equivalent, and the Law of 5 May 2026 makes the CSSF the authority for banking. The national equivalence rule is **Art. 1(8) of the Law of 5 May 2026** (it doesn't name DORA; DORA is the sectoral act that triggers it). Record that analysis in the scope memo.
- **GDPR is independent** (RTS 2024/1772 recital 15 confirms it): if personal data is exposed or lost, the CNPD file is due within 72 h of awareness unless risk to individuals is unlikely.
- **AI Act**: only if a **high-risk AI system** is involved and a **serious incident** is in play. A core-banking outage with no AI system is not an Art. 73 report. Art. 73 is in Chapter IX and applies from the general date, **2 August 2026** (consolidated Art. 113).

## Worked example: one incident, three files
Ransomware takes down online banking, exposes customer data, and hits an in-house credit-scoring model:
1. **CSSF** — DORA Art. 19 + 2025/301 (initial ≤ 4 h from classification / ≤ 24 h from awareness, weekend included).
2. **CNPD** — GDPR Art. 33 within 72 h; customers under Art. 34 if high risk.
3. **Market-surveillance authority** — AI Act Art. 73, if the model is high-risk (Annex III 5(b)) and the incident is serious.
4. NIS2 — likely displaced by Art. 4.
Separately: the DORA **client notice** where clients' financial interests are affected (no hour count in the text: without undue delay).

## Who is on which CSSF track
- **DORA entities and non-DORA PSPs** → Circular 25/893 (this sheet).
- **Other CSSF-supervised entities** → Circular 24/847 (different clocks: classify ≤ 24 h from detection, initial ≤ 4 h, intermediate ≤ 3 working days, final ≤ 20 working days) — status after the NIS2 law to re-check.
- **Luxembourg branch of an EU-headquartered entity** → home-country authority.
- See `regulations/luxembourg/cssf/cssf-dora-circulars.md`; step-by-step filing: `checklists/cssf-edesk-incident-filing.md`.

## Pitfalls
- Applying the DORA weekend-to-noon rule to a bank's initial or intermediate report.
- Counting the DORA 72 h from awareness (it runs from the initial notification).
- One ticket used as the CSSF, CNPD and AI Act file.
- Filing to the ILR as a bank.
- Forgetting that an incident not classified as **major** does not start the DORA clock — see `regulations/eu/dora/dora-major-incident-classification.md` (RTS 2024/1772).

## Open points
- Luxembourg AI Act authority depends on **bill 8476** (not yet law). Its commentary says an AI incident that is also a cyber incident goes to **both** the AI authority and the NIS2 authority.
- CNPD channel and form from CNPD pages (not stored) — see `regulations/eu/gdpr/gdpr-breach-notification-cnpd.md`.

## See also
- [DORA intermediate and final reports: content and fields 3.x / 4.x](../regulations/eu/dora/dora-intermediate-and-final-reports.md)

## Vocabulary
- **Major ICT-related incident**: DORA legal class, determined with the criteria of Delegated Regulation 2024/1772.
- **Initial / intermediate / final report**: the three DORA submissions (Art. 19(4)).
- **eDesk**: the CSSF's online reporting portal.
- **Significant incident**: NIS2 class triggering Art. 23 reporting.
- **Personal data breach**: GDPR — breach of security leading to destruction, loss, alteration, unauthorised disclosure of or access to personal data.
- **Controller / processor**: GDPR roles — who decides purposes and means vs who processes on its behalf.
- **CNPD**: Commission nationale pour la protection des données, Luxembourg data-protection authority.
- **Serious incident (AI Act)**: death or serious harm to health, serious and irreversible disruption of critical infrastructure, breach of fundamental-rights obligations, or serious harm to property or the environment (Art. 3(49)).
- **Market-surveillance authority**: national body enforcing product rules, including the AI Act.
