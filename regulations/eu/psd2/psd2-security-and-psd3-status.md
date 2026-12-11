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

## PSD3 / PSR status (11 Dec 2026)
- Commission package of **28 June 2023**.
- Council first-reading positions adopted **29 October 2026**.
- Parliament plenary adoption **not** found in the sources read; an indicative plenary date of 14 Dec 2026 is not adoption, publication or application.
- **Don't rebuild SCA, fraud liability or open banking on the compromise text.** When published, re-read: verification of payee, fraud-liability shift, any change to what counts as two factors. Until then, 2018/389 is the specification.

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
