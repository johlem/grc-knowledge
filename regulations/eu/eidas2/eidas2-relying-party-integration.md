---
title: eIDAS 2 — integrating the EUDI Wallet as a relying party (bank)
domain: guidance
jurisdiction: EU
source: Regulation (EU) 2024/1183 Art. 5a, 5b, 5f — https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401183 ; Implementing Regulation (EU) 2025/848 — https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj/eng ; Delegated Regulation (EU) 2018/389
version: Art. 5b(9), 5f(2) and Impl. Reg. 2025/848 certificate concepts checked against texts/eu/ on 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [eidas2, eudi-wallet, relying-party, registration, access-certificate, selective-disclosure, sca]
---

# EUDI Wallet — relying-party integration

## In one sentence
To accept the wallet, a bank must **register**, **identify itself** to the wallet with an access certificate, request **only registered attributes**, and **validate** what comes back — while still meeting PSD2 SCA.

## Who it applies to
Private relying parties that must use strong user authentication (banking named), from ≈ 24 Dec 2027 (36 months after the core implementing acts; calculated, not printed). Customer use is voluntary.

## Integration sequence
1. **Register** in the Member State of establishment before any production request (Art. 5b): authentication info, contact details, intended use incl. data requested. The national register is public, signed/sealed, machine-readable.
2. **Access certificate** (Implementing Reg. 2025/848): presented every time the bank identifies itself to a wallet; common requirements so foreign wallets can authenticate a Luxembourg bank. A **registration certificate** (where issued) states intended uses and allowed attributes. Access certificate = *who is asking*; registration certificate = *what they registered to ask*.
3. **Each transaction**: identify the bank to the user, request only registered attributes, **validate** the presentation yourself — issuer trust, signature, revocation, binding to wallet and person (Art. 5b(9) puts validation on the relying party). A successful scan is not validation.
4. **For payments**: apply Delegated Regulation 2018/389 — two independent elements, dynamic linking for remote payments. If the wallet is one element, add the second; if the wallet flow produces a compliant code, **document the mapping**.

## What to build

| Piece | Why | Done when |
|---|---|---|
| Registrar record | Art. 5b(1)–(2) | Intended uses and attributes match live requests |
| Access certificate | Impl. Reg. 2025/848 | Presented on every request; revocation monitored |
| Request builder | Selective disclosure (Art. 5a, recital 59) | Each journey asks only its registered attributes |
| Validator | Art. 5b(9) | Issuer, signature, revocation, holder binding checked before the session opens |
| Cross-border wallet list | Art. 5f | All wallets provided under the Regulation accepted, not only Luxembourg's |
| SCA mapping | PSD2 Art. 97, Reg. 2018/389 | Payment and account-access journeys still produce a compliant code |
| User refusal path | Art. 5f(2) "upon voluntary request" | Existing login stays available |

**Logging:** registration identifier, attribute set requested, validation result, SCA decision. **Don't log attributes the user declined to disclose.** Show the relying-party name before the request — "verify your identity" with no name fails Art. 5b.

## What not to do
- Embed a wallet (Member States provide them).
- Request a full identity document for convenience — the registered use is the ceiling.
- Use one registration for onboarding, login and payment — three different uses.
- Outsource validation to a vendor with no evidence kept — the bank stays responsible.

## Open points
- Luxembourg registrar, access-certificate issuer, and whether registration certificates are mandatory: not confirmed. Confirm before go-live.

## Vocabulary
- **Access certificate**: certificate a relying party uses to authenticate to wallets.
- **Registration certificate**: certificate listing a relying party's registered uses and attributes.
- **Holder binding**: proof that the presentation belongs to the wallet and person presenting it.
- **Revocation**: withdrawal of a credential or certificate before expiry.
- **Dynamic linking**: SCA code tied to the specific amount and payee.
