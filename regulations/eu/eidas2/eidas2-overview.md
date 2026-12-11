---
title: eIDAS 2 — European Digital Identity Wallet and what it means for a bank
domain: regulation
jurisdiction: EU
source: Regulation (EU) 2024/1183 — https://eur-lex.europa.eu/eli/reg/2024/1183/oj ; Implementing Regulation (EU) 2024/2979 ; Implementing Regulation (EU) 2025/848
version: Regulation 2024/1183 Art. 5a(1), 5b(9), 5f(2) checked against texts/eu/eidas2/ on 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [eidas2, eudi-wallet, digital-identity, relying-party, sca, psd2]
---

# eIDAS 2

## In one sentence
Regulation (EU) 2024/1183 amends eIDAS (910/2014) to create the **European Digital Identity Wallet**; a bank is concerned as a **relying party** that must accept the wallet when a customer chooses it — not as a wallet issuer, and without dropping PSD2 authentication.

## Who it applies to
- Member States: provide at least one wallet.
- Private relying parties required by Union or national law (or contract) to use **strong user authentication** — banking and financial services named — must accept the wallet **at the user's request** (Art. 5f(2)). Micro and small enterprises are excluded.

## Key points
- **Regulation (EU) 2024/1183** of 11 April 2024 (OJ 30 Apr 2024), in force **20 May 2024** (checked); inserts Art. 5a–5f into 910/2014; security, privacy and certification rules for wallets and trust services.
- **Implementing Regulation (EU) 2024/2979** (28 Nov 2024): integrity and core wallet functionalities.
- **Implementing Regulation (EU) 2025/848** (6 May 2025): relying-party registration.
- **Dates are calculated**, not printed (checked: Art. 5a(1) says *within 24 months of the entry into force of the implementing acts in Art. 5a(23) and 5c(6)*; Art. 5f(2) says *no later than 36 months* from the same acts, *only upon the voluntary request of the user*, banking and financial services named, micro and small enterprises excluded): 24 and 36 months from entry into force of the core implementing acts (published 4 Dec 2024, in force 20 days later) → wallets by **≈ 24 Dec 2026**; private relying-party acceptance by **≈ 24 Dec 2027**. Confirm the start date before putting either in a plan.

## What an auditor / regulator expects
Relying-party registration; a documented authentication flow that accepts the wallet and still produces a PSD2-compliant authentication code (two independent elements, dynamic linking for remote payments); a selective-disclosure record; a decision on which customer journeys are in scope.

## Practice (Luxembourg bank)
- The bank registers as a relying party, requests only the attributes the use needs, validates the presentation itself.
- **Does not drop PSD2 SCA** until the wallet flow itself meets PSD2 Art. 97 and Delegated Regulation 2018/389.
- Details: `regulations/eu/eidas2/eidas2-relying-party-integration.md`.

## Pitfalls
- Treating the wallet as a replacement for SCA.
- Putting "24 December 2027" in a contract as if printed in the regulation.
- Over-collecting attributes because KYC is easier that way.

## Open points
- Exact calendar end of the 24/36-month periods.
- Luxembourg's national wallet and relying-party registrar not confirmed on an official page.

## Vocabulary
- **EUDI Wallet**: European Digital Identity Wallet.
- **Relying party**: a service that relies on the wallet for identification or attributes.
- **Trust service**: e-signatures, e-seals, timestamps, etc. under eIDAS.
- **Attestation of attributes**: an electronic proof of a property (age, address, licence…).
- **Selective disclosure**: sharing only some attributes of an attestation.
- **SCA**: strong customer authentication (PSD2).
