# Texts

Full official texts that may legally be redistributed, kept next to the notes for offline reading and diffs.

Each PDF has a plain-text copy (`.txt`, same name) made by `python3 scripts/grc.py extract`, for searching and for the tools; it is the same text, under the same terms as the PDF. Fingerprints are kept in `data/texts-manifest.csv`, and a weekly job compares each text with its official source (`grc.py watch`).

## What goes here
| Source | Allowed? | Why |
|---|---|---|
| EU law from EUR-Lex (DORA, NIS2, GDPR, AI Act, CRA, RTS/ITS…) | **Yes** | Reuse authorised with acknowledgement of the source (Commission Decision 2011/833/EU) |
| US federal publications (e.g. NIST) | **Yes** | US government works are generally public domain; credit the source |
| Luxembourg laws (Legilux) | **Yes, with source** | Official acts, stored unchanged with ELI and source — see `lu/LICENSE.md` |
| CSSF circulars, ILR règlements, ENISA documents | **Check first** | Read each site's reuse terms before committing; otherwise keep only the link in `sources/` |
| ISO / IEC standards | **No** | Copyrighted and sold by ISO: notes in your own words only |

## Texts in the repo (EU, English, downloaded 2026-12-11) — 19 texts
| Text | Folder |
|---|---|
| DORA — Regulation (EU) 2022/2554 | [`eu/dora/`](eu/dora/) |
| DORA RTS on ICT risk — Delegated Reg. (EU) 2024/1774 | [`eu/dora-rts-ict-risk-2024-1774/`](eu/dora-rts-ict-risk-2024-1774/) |
| DORA RTS on incident reports — Delegated Reg. (EU) 2025/301 | [`eu/dora-rts-incident-reporting-2025-301/`](eu/dora-rts-incident-reporting-2025-301/) |
| DORA RTS on incident classification — Delegated Reg. (EU) 2024/1772 | [`eu/dora-rts-incident-classification-2024-1772/`](eu/dora-rts-incident-classification-2024-1772/) |
| DORA RTS on TLPT — Delegated Reg. (EU) 2025/1190 | [`eu/dora-rts-tlpt-2025-1190/`](eu/dora-rts-tlpt-2025-1190/) |
| DORA ITS on register of information — Implementing Reg. (EU) 2024/2956 | [`eu/dora-its-register-of-information-2024-2956/`](eu/dora-its-register-of-information-2024-2956/) |
| NIS2 — Directive (EU) 2022/2555 | [`eu/nis2/`](eu/nis2/) |
| NIS2 Implementing Reg. (EU) 2024/2690 | [`eu/nis2-implementing-regulation-2024-2690/`](eu/nis2-implementing-regulation-2024-2690/) |
| GDPR — Regulation (EU) 2016/679 | [`eu/gdpr/`](eu/gdpr/) |
| AI Act — original Regulation (EU) 2024/1689 | [`eu/ai-act-original/`](eu/ai-act-original/) |
| AI Act — consolidated 27 July 2026 | [`eu/ai-act-consolidated-2026-07-27/`](eu/ai-act-consolidated-2026-07-27/) |
| Digital Omnibus on AI — Regulation (EU) 2026/1744 | [`eu/ai-act-digital-omnibus-2026-1744/`](eu/ai-act-digital-omnibus-2026-1744/) |
| Cyber Resilience Act — Regulation (EU) 2024/2847 | [`eu/cyber-resilience-act/`](eu/cyber-resilience-act/) |
| Harmonised standard EN 18286 citation — Implementing Decision (EU) 2026/2274 | [`eu/ai-act-harmonised-standards-decision-2026-2274/`](eu/ai-act-harmonised-standards-decision-2026-2274/) |
| Data Act — Regulation (EU) 2023/2854 | [`eu/data-act/`](eu/data-act/) |
| eIDAS 2 — Regulation (EU) 2024/1183 | [`eu/eidas2/`](eu/eidas2/) |
| eIDAS 2 relying-party registration — Implementing Reg. (EU) 2025/848 | [`eu/eidas2-relying-party-registration-2025-848/`](eu/eidas2-relying-party-registration-2025-848/) |
| PSD2 — Directive (EU) 2015/2366 | [`eu/psd2/`](eu/psd2/) |
| PSD2 SCA RTS — Delegated Reg. (EU) 2018/389 | [`eu/psd2-rts-sca-2018-389/`](eu/psd2-rts-sca-2018-389/) |
| SME definition — Recommendation 2003/361/EC | [`eu/sme-definition-recommendation-2003-361/`](eu/sme-definition-recommendation-2003-361/) |
| Draft Commission guidelines on high-risk AI classification (Art. 6) — **draft**, May 2026 | [`eu/ai-act-draft-guidelines-high-risk-classification-2026/`](eu/ai-act-draft-guidelines-high-risk-classification-2026/) |

## Luxembourg texts
| Text | Folder |
|---|---|
| Loi du 5 mai 2026 (NIS2), Mémorial A n° 225 — French | [`lu/loi-5-mai-2026-nis2/`](lu/loi-5-mai-2026-nis2/) |
| Projet de loi n° 8476 (AI Act implementation) — **bill**, as deposited 23.12.2024 | [`lu/projet-de-loi-8476-ia/`](lu/projet-de-loi-8476-ia/) |

Licence notice: [`lu/LICENSE.md`](lu/LICENSE.md).

## How to add more EU texts
Either download the PDF from EUR-Lex and send it to Claude in the chat, or run the script on your machine, from the repo root:

```bash
./scripts/fetch-eu-texts.sh
git add texts/ && git commit -m "Add official EU texts from EUR-Lex" && git push
```

It downloads the PDF and HTML of each text into `texts/eu/<name>/`, with a `SOURCE.md` (CELEX number, link, download date, attribution).
To add a text, append a `name|CELEX` line to the list in the script.

## Rules
- Keep each text in its own folder with its `SOURCE.md`.
- When a consolidated version changes, add it as a new file and keep the date in the name.
- The Official Journal is the only authentic version; these copies are for reference.

## ECB
`texts/ecb/` holds ECB supervisory documents whose printed terms allow educational, non-commercial reproduction. See [`ecb/LICENSE.md`](ecb/LICENSE.md).
