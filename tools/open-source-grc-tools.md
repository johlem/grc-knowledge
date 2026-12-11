---
title: Open-source and source-available GRC tools on GitHub — what fits a Luxembourg bank, and what they cannot do
domain: tooling
jurisdiction: n/a (tools); context: EU / Luxembourg banking
source: Project repositories on GitHub (licence files and READMEs read 2026-12-11 for six of them); research note
version: Repository state as of 2026-12-11
last_reviewed: 2026-12-11
verification: partial   # verified | partial | unverified — see VERIFICATION.md
tags: [tools, grc-platform, ciso-assistant, dora, register-of-information, xbrl-csv, licensing, agpl]
---

# Open-source GRC tools

## In one sentence
**CISO Assistant** is the closest open-source fit for a bank GRC stack (DORA, NIS2, GDPR, ISO 27001 libraries), but **no GitHub project replaces** the CSSF eDesk filing, the ECB channel for significant institutions, or the EBA xBRL-CSV package.

## Platforms

| Repo | What it is | Licence (checked) | Last commit |
|---|---|---|---|
| [intuitem/ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community) | Risk, compliance, audit, third-party risk, privacy, reporting. README lists a DORA register of information, DORA incident reporting and GDPR processings among features, and framework libraries for ISO 27001:2022, NIS2 (incl. Impl. Reg. 2024/2690), GDPR, DORA (Act, RTS, ITS on incident reporting) | **AGPLv3**, except the top-level `enterprise/` directory and `ghcr.io/intuitem/` binaries (intuitem Commercial Licence, needs a contract) and one MIT n8n directory ✅ | 2026-12-11 |
| [simplerisk/code](https://github.com/simplerisk/code) | Classic risk register, controls, reporting; policy templates in `simplerisk/templates` | Not stated in the repo root I read 🟠 (research: open core, paid extras) | 2026-11-13 |
| [frousselet/cairn](https://github.com/frousselet/cairn) | Self-hosted GRC for ISO 27001, GDPR, NIS2, ISO 27005, EBIOS RM. Small project | **AGPLv3** ✅ | 2026-12-07 |
| [LeeMangold/OpenGRC](https://github.com/LeeMangold/OpenGRC) | Self-hosted risk, controls, vendors, audits, incidents | **Elastic License 2.0**: source-available, not open source ✅ | 2026-10-07 |
| [eramba](https://github.com/eramba) | Free GRC application with a public Docker helper | Not checked 🟠 (research: eramba's FAQ says the code is accessible but not open source) | — |

## DORA-specific helpers (not GRC suites)

| Repo | What it does | Licence | Limits |
|---|---|---|---|
| [plusultra-tools/dora-roi-validator](https://github.com/plusultra-tools/dora-roi-validator) | Runs the ESA data-quality checks (README: 116) locally on an xBRL-CSV register and reports the EBA rule that fired | **MIT** ✅ | **Preflight only.** The CSSF / ECB and the ESAs still validate what you submit. README targets "DPM 1.6 / RoI 2026 cycle, reference date 31.12.2025": check it matches the taxonomy for your cycle |
| [himanshupokharkar/DORA-Audit-Mapper](https://github.com/himanshupokharkar/DORA-Audit-Mapper) | Maps DORA articles to audit tests | **MIT** ✅ | README says the ITS on the register of information is **not yet loaded** ✅ |

## Skip
- **Password-stripped copies of the official Excel** (e.g. `lesleyxyz/dora-register-of-information`): per the research, the 2024 dry-run file, not the filing format. Removing the password doesn't make it a filing tool 🟠.
- **Agent or prompt packs** (e.g. `better-isms/grcskills`, `grcmana/grc-os`): prompt libraries, not a register or an incident workflow 🟠.

## Practice
- Trial CISO Assistant with the community (AGPL) image only. Keep the evidence next to your ISO 27001 and DORA crosswalks.
- A tool's **framework library is not the CSSF or ECB control set**. Map it to the official texts in [`texts/`](../texts/) before relying on it.
- Export the register from the tool, then run it through the validator, then file through the right channel. See [DORA register of information](../regulations/eu/dora/dora-register-of-information.md) for who files where.
- **AGPL**: running it internally is fine. If you modify it and make it available to users over a network, you must offer them the modified source. Have legal check this before a bank-wide rollout (this is not legal advice).
- Treat any cloned code as untrusted: run it in an isolated environment, and don't load production data into a trial.

## Open points
- SimpleRisk, eramba and the "skip" repos weren't read directly.
- Check the DPM version (1.6 vs the EBA "4.0" layout mentioned in other research) against the EBA page for the 2027 cycle.

## Related
- [DORA register of information](../regulations/eu/dora/dora-register-of-information.md)
- [DORA ↔ ISO 27001 crosswalk](../mappings/dora-iso-27001-crosswalk.md)
- [GDPR records and templates](../regulations/eu/gdpr/gdpr-records-and-templates.md)

## Vocabulary
- **AGPLv3**: copyleft licence; if you offer modified software to users over a network, you must share the modified source with them.
- **Elastic License 2.0**: source-available licence; you can read and self-host the code, but you can't offer it as a managed service or remove licence protections.
- **Open core**: a free core with paid add-on modules.
- **Preflight**: a check you run yourself before submitting, to catch errors early.
- **Framework library**: the list of requirements a GRC tool loads (e.g. "DORA"), written by the vendor or community, not by the regulator.
