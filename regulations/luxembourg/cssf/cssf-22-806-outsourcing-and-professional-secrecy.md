---
title: Luxembourg outsourcing — Circular CSSF 22/806 after DORA, Circular CSSF 25/882, and professional secrecy (Art. 41 LFS)
domain: guidance
jurisdiction: Luxembourg
source: Circular CSSF 22/806 as amended by 25/883 and 26/915 — https://www.cssf.lu/wp-content/uploads/cssf22_806eng.pdf ; Circular CSSF 25/883 — https://www.cssf.lu/wp-content/uploads/cssf25_883eng.pdf ; Circular CSSF 25/882 — https://www.cssf.lu/wp-content/uploads/cssf25_882eng.pdf ; Law of 5 April 1993 on the financial sector (LFS), Art. 41, CSSF consolidated version (page updated 11 July 2026) — https://www.cssf.lu/fr/Document/loi-du-5-avril-1993/
version: CSSF PDFs and consolidated LFS read on cssf.lu 2026-12-17 (not stored in texts/)
last_reviewed: 2026-12-17
verification: partial   # official sources read, not stored — see VERIFICATION.md
tags: [cssf, outsourcing, circular-22-806, circular-25-883, circular-25-882, professional-secrecy, banking-secrecy, article-41-lfs, cloud, dora, luxembourg]
---

# Luxembourg outsourcing and professional secrecy

## In one sentence
Since DORA, a Luxembourg bank follows **DORA and Circular CSSF 25/882** for ICT outsourcing and **Part I of Circular CSSF 22/806** for non-ICT outsourcing — and for every arrangement that touches client data it must respect **professional secrecy under Art. 41 LFS**, which is a **criminal** obligation.

## Who it applies to

| Entity | ICT outsourcing | Non-ICT outsourcing |
|---|---|---|
| DORA financial entities fully covered by 22/806 (credit institutions, investment firms, payment and e-money institutions…) | **DORA + 25/882**; Part II of 22/806 "does not apply to them anymore" (25/883 point 3(a)(ii)) | **22/806 Part I** still applies (25/883 point 3(a)(i)) |
| DORA entities for which 22/806 applied only to ICT outsourcing | Removed from the scope of 22/806 (25/883 point 3(c)) | — |
| Entities under 22/806 but **not** under DORA (e.g. support PFS, POST Luxembourg) | **22/806 Parts I and II in full** (25/883 point 3(b)) | 22/806 Part I |
| Management companies authorised only under Art. 125-1 of the UCITS Law (outside DORA) | 22/806 continues to apply in full (25/883 point 3(d)) | 22/806 |

- Circular 25/883 (9 April 2025) applied "with immediate effect"; it also repealed the cloud-specific contractual clauses that duplicated DORA (point 4).
- Circular **26/915** (27 August 2026) amended 22/806, 25/882 and 25/883 again, on the application of DORA to **third-country branches** in Luxembourg (see `cssf-dora-circulars.md`).

## Key requirements

### Circular CSSF 22/806 (non-ICT outsourcing for DORA entities; everything for the others)
- **Critical or important function** (point 18): always so where a defect or failure would materially impair compliance with authorisation conditions, financial performance, or soundness or continuity of services; also when internal control functions or financial and accounting operational tasks are outsourced, and when banking or payment activities requiring authorisation are outsourced.
- **Prior notification** (point 59): plans to outsource a critical or important function are notified to the CSSF, with the CSSF forms, **at least three months** before the outsourcing takes effect (**one month** when the provider is a Luxembourg **support PFS**, Art. 29-1 to 29-6 LFS); a late or non-conforming notification counts as **not notified**; material changes are notified too (footnote 24). Notification does not limit supervisory measures (point 60).
- **Outsourcing register** (points 53–56): at individual and, where relevant, (sub-)consolidated level; ended arrangements kept; fields for all arrangements (point 54) and extra fields for critical or important ones (point 55); available to the authority on request.
- **Confidentiality** (point 8): appropriate confidentiality arrangements and compliance with **Art. 41(2a) LFS** (Art. 30(2a) of the Law on payment services, where applicable). Need-to-know and least privilege (point 83).
- **Contract** (points 76–77): written outsourcing agreement with the listed clauses (description, dates and notice periods, governing law, sub-outsourcing, locations, data access on insolvency, service levels, reporting, BCP testing, cooperation with authorities, access and audit rights, termination).
- **Exit** (points 38(f), 40(f), 111–113): for critical or important functions, ability to transfer, bring back in-house or stop the activity in an appropriate time frame; a **documented exit plan** with objectives, a business impact analysis, roles, success criteria and exit triggers.
- **Cloud** (Part II, Chapter 2 — for entities still under Part II): the **resource operator** keeps the necessary expertise (point 138) and designates a **cloud officer** (point 140a).

### Circular CSSF 25/882 (DORA entities — ICT third-party services)
- **Notification** of planned contractual arrangements on ICT services supporting critical or important functions, and of a function **becoming** critical or important, as required by DORA Art. 28(3) (point 11): with the CSSF forms (point 12), **at least three months** before the arrangement takes effect (**one month** for a Luxembourg support PFS under Art. 29-3, 29-5 or 29-6 LFS); late or non-conforming = not notified (point 13).
- **Register of information** (points 16–20): maintained at entity, sub-consolidated and consolidated level and **submitted yearly**; the circular sets the submission window for year *n* in year *n+1* (point 18) — for the 2026 campaign see claim LU-08 and `../../eu/dora/dora-register-of-information.md`.
- **Professional secrecy** (point 5): for **all** ICT arrangements, access to data covered by secrecy must comply with Art. 41(2a) LFS (or Art. 30(2a) LPS). Where a provider may not have such access, it may access the data only under the **supervision of a person in charge of ICT at the entity** throughout its mission (point 7).

### Professional secrecy — Art. 41 LFS (consolidated text on cssf.lu)
- **Art. 41(1)**: persons under CSSF (or ECB) prudential supervision, and their staff, must keep secret the information entrusted to them; disclosure is punished under **Art. 458 of the Criminal Code**.
- **Art. 41(2)**: the obligation ends where disclosure is authorised or required by or under a legislative provision.
- **Art. 41(2bis), first subparagraph** (English version: "2a"): no secrecy toward persons **established in Luxembourg**, under **CSSF, ECB or Commissariat aux Assurances** prudential supervision and bound by **criminally sanctioned** secrecy, to whom information is provided under a service contract (typically a Luxembourg support PFS).
- **Art. 41(2bis), second subparagraph**: in other cases, no secrecy toward service providers (and their staff) **if the client has accepted** — in accordance with the law or the terms agreed between the parties — the **outsourcing**, the **type of information** transmitted and the **country of establishment** of the provider; the persons who access the information must be **subject by law to professional secrecy or bound by a confidentiality agreement**.
- **Art. 41(6)**: disclosed information may be used only for the purposes for which the law allowed its disclosure.

## What an auditor / regulator expects
- A classification of each arrangement: ICT (DORA + 25/882) or non-ICT (22/806 Part I).
- **CSSF notification** filed at least three months before go-live for each critical or important arrangement, with proof of the CSSF form used.
- A secrecy analysis per arrangement: Luxembourg supervised provider (2bis first subparagraph) or **client acceptance** of outsourcing, information type and country (second subparagraph) — with evidence in the client terms and conditions, and confidentiality agreements for provider staff.
- Need-to-know access and, where the provider may not see secret data, **supervised access** by internal ICT staff (25/882 point 7).

## Practice
A Luxembourg bank moves its email and document platform to a cloud provider whose administrators sit in another Member State: DORA Art. 28–30 apply, plus 25/882 notification three months ahead. Because client data will be accessible, the bank either encrypts so that the provider cannot read secret data, or relies on Art. 41(2bis) second subparagraph: its general terms and conditions tell clients that this service is outsourced, which information is concerned and the country of the provider, and provider staff are bound by confidentiality. Where neither is in place, provider access to secret data is only allowed under the continuous supervision of the bank's ICT staff.

## Pitfalls
- Still applying **22/806 Part II** to a bank's ICT outsourcing after April 2025 (25/883 point 3(a)(ii)).
- Notifying too late: under both 22/806 and 25/882 a notification less than three months ahead (one month for a support PFS) **counts as not notified**.
- Treating client acceptance as a blanket clause: Art. 41(2bis) names three elements — the outsourcing, the **type of information** and the **country**.
- Forgetting that secrecy breaches are **criminal** (Art. 458 Criminal Code), on top of regulatory sanctions.

## Open points
- The CSSF PDFs and the consolidated LFS are not stored in `texts/`; Circular 26/915's exact changes to 22/806 were not read in full.

## Related
- `cssf-dora-circulars.md` · `../../eu/dora/dora-ict-third-party-risk.md` · `../../eu/dora/dora-register-of-information.md` · `../../eu/ecb-ssm/ecb-guide-cloud-outsourcing.md`

## Vocabulary
- **LFS / LSF**: Law of 5 April 1993 on the financial sector (*loi relative au secteur financier*).
- **LPS**: Law of 10 November 2009 on payment services.
- **Support PFS**: professional of the financial sector providing support services (IT, administration) under Art. 29-1 to 29-6 LFS, itself supervised by the CSSF and bound by secrecy.
- **Professional secrecy (*secret professionnel*)**: legal duty not to disclose client information, criminally sanctioned.
- **Outsourcing**: arrangement under which a service provider performs a process, service or activity that the entity would otherwise perform itself (definition of the EBA Guidelines on outsourcing, EBA/GL/2019/02, which 22/806 implements; see 22/806 point 13a).
- **Resource operator / cloud officer**: in 22/806 Part II, the party operating cloud resources and the person it designates as responsible for cloud use.
- **Register of information**: DORA register of all ICT third-party contractual arrangements.
