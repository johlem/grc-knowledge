---
title: PSD2 security (Art. 95, 97, RTS 2018/389) and the status of PSD3 / PSR
domain: regulation
jurisdiction: EU, Luxembourg
source: Directive (EU) 2015/2366 ; Delegated Regulation (EU) 2018/389 — https://eur-lex.europa.eu/eli/reg_del/2018/389/oj/eng ; CSSF page on the SCA RTS
version: PSD2 Art. 95, 97 (original OJ text) and RTS 2018/389 Art. 4, 5, 9, 21 checked against texts/eu/ on 2026-12-11; PSD3/PSR status as of that date (secondary)
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [psd2, sca, rts-2018-389, psd3, psr, payments, dynamic-linking, eidas2, dora]
---

# PSD2 security, and PSD3 / PSR status

## In one sentence
PSD2 (Directive (EU) 2015/2366) is still the payment-security rulebook; PSD3 and the Payment Services Regulation are **not yet law** (as of 11 Dec 2026).

## Who it applies to
Payment service providers: credit institutions, payment and e-money institutions, AISPs, PISPs.

## Key requirements
- **Art. 95**: manage operational and security risks of payment services; report them to the competent authority.
- **Art. 97**: **SCA** for online account access, electronic payment initiation, and any remote action implying a fraud risk.
- **Delegated Regulation (EU) 2018/389** (27 Nov 2017): two or more **independent** elements (knowledge, possession, inherence) producing an **authentication code**; for remote payments, **dynamic linking** to amount and payee. Each element's breach must not compromise the others (**independence**, Art. 9). Exemptions exist (Art. 10–18) — to use them, record and monitor fraud data **at least quarterly**, split remote / non-remote (Art. 21), and be able to show it to the CSSF and EBA. Third-party providers access accounts via a **dedicated interface** using the same authentication offered to the customer.
- The remaining EBA ICT guideline (3.8, via Circular CSSF 25/880) covers payment-user relationship management — see `regulations/eu/eba-ict-guidelines/eba-ict-guidelines-after-dora.md`.

## PSD3 / PSR status (as of 11 Dec 2026 — volatile, re-check after 15 Dec 2026)
> ⚠️ **Not adopted, not published.** Agreed texts awaiting Parliament's second-reading vote. Application dates are **relative** until OJ publication. Sources: Parliament pages (official, not stored) and secondary trackers.

| Step | Date | Status |
|---|---|---|
| Commission proposals — PSD3 COM(2023)366, PSR COM(2023)367 | 28 June 2023 | Done |
| Parliament first reading | 23 April 2024 | Done |
| Provisional political agreement | 27 Nov 2025 | Done |
| ECON approval of agreed text | 5 May 2026 | Done |
| Council first-reading position | 29 Oct 2026 | Done |
| ECON second-reading recommendation | 1 Dec 2026 | Done |
| **Parliament plenary, second reading** | **15 Dec 2026** | **Scheduled** (early second-reading agreement: Council text expected to pass unamended) |
| Signature and OJ publication | — | Not done; market expects early 2027 |

Procedures: [2023/0209(COD)](https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2023/0209(COD)) (PSD3), [2023/0210(COD)](https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2023/0210(COD)) (PSR); [Parliament agenda item](https://www.europarl.europa.eu/news/en/agenda/plenary-news/2026-12-14/12/new-eu-payment-services-rules-to-protect-customers-from-fraud-and-hidden-fees).

**Application (per the Council text, secondary sources — confirm in the OJ text):**
- Entry into force 20 days after OJ publication.
- **PSR** generally applies **21 months** after entry into force; **verification of payee for all credit transfers and related liability (Art. 51, 58)** after **27 months**; SCA exemption for certain payee-initiated recurring credit transfers (Art. 92) and e-money-token transitional rules (Art. 118) from entry into force.
- **PSD3**: transposition and application within **21 months**; existing e-money institutions may continue without a new licence until **27 months**.
- If published Jan–Mar 2027: general application ≈ Nov 2028–Jan 2029; full name check ≈ May–Jul 2029.
- Euro **verification of payee** already applies under the **Instant Payments Regulation (EU) 2024/886**: euro-area PSPs since 9 Oct 2025, non-euro Member States by 9 July 2027.

**Security changes in the agreed text (to confirm in the OJ text):**
- **Verification of payee** before credit transfers, free for consumers, warning before authorisation; payer's PSP refunds if it failed to warn.
- **Unauthorised payments** refunded by end of next business day unless justified fraud / gross-negligence suspicion.
- **Bank-impersonation fraud**: if a consumer is tricked by someone posing as their own PSP using channels attributed to it, the PSP refunds in full when the consumer promptly notifies it and reports to the police; the PSP must prove fraud or gross negligence to refuse (one reading: 15 business days).
- **Online platforms** failing to remove notified fraudulent content may be liable to reimbursing PSPs.
- **SCA**: still mandatory for payer-initiated electronic payments, online account access and risky remote actions; at least two **independent** elements; AISP access can continue **180 days** after initial SCA; SCA delegation = **outsourcing** (EBA outsourcing guidelines, DORA), PSP keeps audit rights and liability; scheme operators and technical providers failing to support SCA can be liable.
**PSR fraud liability in more detail (agreed text, per Parliament press release of the 27 Nov 2025 deal and secondary analyses — confirm in the OJ text):**
- **Bank impersonation (Art. 60)**: covers a third party posing as the consumer's **own** PSP using channels attributed to it (email, phone number, website, app, including fake copies — "spoofing"). **Not** impersonation of police, tax authorities or other companies (Parliament's wider wording was dropped). Consumer must notify the PSP and report to the police without undue delay; PSP has **15 business days** to refund in full or justify refusal; only defences: consumer fraud or gross negligence, **proved by the PSP**.
- **Unauthorised payments**: a transaction initiated or altered by a fraudster is unauthorised **even if SCA was completed**; refund by end of next business day. The PSP may pause only with objectively justified suspicion of payer fraud or gross negligence, told in writing, then **15 business days** to refund or refuse with reasons and redress bodies. **Recorded authentication alone does not prove** authorisation or gross negligence; the user must be invited to explain first.
- **Failed controls**: a PSP without appropriate fraud-prevention (transaction monitoring, name-and-identifier check) is liable for the losses. On a VoP mismatch the PSP must refuse and inform; executing without warning → refund, with recourse against the payee's PSP or intermediary at fault.
- **Platforms**: liable to the reimbursing PSP if they were told about fraudulent content and didn't remove it (EU providers); the bank still refunds the customer first.
- Applies **21 months** after entry into force (VoP liability **27 months**).

- **Until publication, PSD2 and RTS 2018/389 remain the specification.** Don't rebuild SCA, fraud liability or open banking on the agreed text yet.

## Practice — one payment, four checks
A customer pays from a phone using a wallet:
- **eIDAS 2**: must the bank accept that wallet? Is the attribute request minimal?
- **PSD2**: two independent factors, dynamically linked?
- **DORA**: is the authentication service in the register of information and the recovery plan?
- **Data Act**: can the bank leave the cloud provider hosting it without a security gap?

## Pitfalls
- Treating PSD3/PSR compromise text as applicable law.
- Using SCA exemptions without fraud-rate monitoring.
- Assuming wallet acceptance satisfies SCA.

## Open points
- PSD3/PSR adoption and publication: re-check (volatile).
- `texts/eu/psd2/` is the original 2015 OJ text: check EUR-Lex for later amendments (consolidated version) before quoting Art. 95.

## Vocabulary
- **PSD2 / PSD3**: second / third Payment Services Directive.
- **PSR**: Payment Services Regulation (proposed).
- **SCA**: strong customer authentication.
- **Authentication code**: the result of an SCA procedure.
- **Dynamic linking**: code tied to the specific amount and payee.
- **PISP / AISP**: payment initiation / account information service provider.
- **Verification of payee**: check that the payee name matches the IBAN before payment.
