# Data protection and residency

Classify the data and choose a lawful basis for each use before deciding where to host it and how to handle transfers.

## Defaults

- The PDPL covers personal data about people in KSA, even when processed abroad. SDAIA regulates it.
- Consent is the default unless a statutory exception applies. Make consent specific, clear, freely given and easy to withdraw. Record the time, version and text.
- Choose a lawful basis per purpose (Art. 5–6). Consent must be explicit for sensitive data, credit data and fully automated decisions (Implementing Reg. Art. 11); marketing needs opt-in. Other Art. 6 bases cover sensitive data (unreachable subject's actual interest, another law/prior agreement, public-entity security/judicial needs); **legitimate interest cannot**. Keep sensitive data out of marketing.
- National ID/Iqama, passport numbers, IBANs, phones, emails and addresses are personal, not sensitive, under the PDPL. Minimize collection, mask UI and logs, and delete on schedule; sector rules or contracts often require masking.
- Support access, export, correction and deletion requests; log them and respond within 30 days. Self-service is recommended (**inferred**), not legally prescribed.
- Keep a breach runbook. Where Art. 24 requires notice, notify SDAIA within 72 hours of awareness and affected subjects without undue delay.
- **Every cross-border transfer needs a legal route:** adequacy or one of the five Art. 4(2) exemption cases plus its named safeguard (unmodified SDAIA SCCs, binding common rules or accreditation certificate). Record case and safeguard together; a safeguard alone is not a route (**inferred** from Art. 4(1)). List every sub-processor and country.
- Default to in-Kingdom storage, backups and logs for government, critical-infrastructure, finance (SAMA-regulated) or health clients; confirm classification with their compliance team.
- Write privacy notices and consent text in the audience's language; Arabic and English are recommended for bilingual products (**inferred**). State purpose, legal basis, retention, recipients, transfers and rights.

## Decision guide

- Confirm classification and hosting rules with client compliance for public bodies, government-owned firms, critical infrastructure and regulated finance or health entities.
- Identify sensitive data (health, biometric, religious, criminal), children's data and credit data.
- Map foreign storage, logs, backups, analytics, AI APIs, support access and SaaS sub-processors.
- Check whether Implementing Reg. Art. 25 requires a DPIA and complete it before launch if required. Public access alone does not trigger this duty.
- Commercial B2C apps may use foreign regions with a valid transfer route, subject to sector limits/approval; check CST registration or licensing (`references/localization/cloud-and-ai-providers.md`).
- PDPL Arabic terms: controller «جهة التحكم» (Art. 1(18)), processor «جهة المعالجة» (Art. 1(19)); use these, not «المسؤول عن البيانات».
- Register controllers that are public entities, process sensitive data, mainly process personal data, or are individuals processing beyond personal/family use. Appoint a DPO for large-scale public-entity processing, regular systematic monitoring or core sensitive-data processing (check SDAIA rules).
- For children and people lacking capacity, get and verify the legal guardian's consent.

## Core knowledge

### PDPL concepts

Assess PDPL separately from GDPR.

| Concept | What to know |
|---|---|
| Law | Personal Data Protection Law (Royal Decree M/19 of 1443H (2021); amended by M/148 of 1444H (2023); Hijri years **verify**, not the 1445H Whistleblower Law M/148: `references/compliance/legal-system.md`). In force 14 Sep 2023; enforced since 14 Sep 2024. |
| Regulator | SDAIA via National Data Governance Platform. Proposed move to NDMO is **unverified**. |
| Scope | Processing in KSA, and abroad of data about people in KSA |
| Lawful bases | Per purpose; legitimate interest needs a documented assessment first and is barred for sensitive data |
| Sensitive data (Art. 1) | Racial/ethnic origin; religious, intellectual or political belief; security/criminal data; biometric; genetic; health; unknown-parentage data. Credit and location were removed in 2023 (despite older law-firm summaries), though credit data still needs explicit consent. |
| Rights | Information, access, readable copy, correction, destruction. Respond within 30 days (extendable by 30 with advance notice and reasons; **verify**). |
| Records / DPIA | Keep processing records. Implementing Reg. Art. 25 requires a DPIA for sensitive data, combining multi-source datasets, large-scale/repeated processing (limited capacity, monitoring, emerging tech, automated decisions) and high-risk products. |
| Penalties | Administrative: warning or fine up to SAR 5M (doubled for repeats). Criminal: up to 2 years and/or SAR 3M for disclosing sensitive data for harm or benefit (**verify**). |

- Citation trap: health data is sensitive via Art. 1 definitions and Art. 23; Art. 5 has no paragraph 3 despite frequent "Art. 5(3)" citations. Quote the gazetted Arabic text.
- SDAIA's DPO rules cite "health and fitness data through wearables" as an example needing a DPO (**verify**).

### Breach notification

Notify **SDAIA within 72 hours** (**verify**) of awareness if a breach may harm data subjects or their rights. Notify subjects without undue delay if it may harm their data or conflict with their rights/interests (Implementing Reg. Art. 24), stating risks and protective steps. Record every breach, notified or not.

### Cross-border transfers

- Transfers must not prejudice national security or vital interests, keeping protection >= PDPL level (Art. 29).
- Legal routes (Transfer Regulation, amended Sep 2024):
  1. Adequacy (Art. 3): destination on SDAIA's list (whether published is **unverified**).
  2. Art. 4(2) exemptions: exempt from PDPL Art. 29(2)(b)–(c) only in listed cases, and only with that case's safeguard (Art. 4(1)): unmodified SDAIA Standard Contractual Clauses (4 modules, Saudi law), binding common rules, or accreditation certificate.
- Record each Art. 4 transfer as case + safeguard: G2G (agreement clauses); occasional/limited (SCCs or accredited recipient; no sensitive data); multinational central processing (binding common rules, SCCs or accredited recipient); service to data subject (accredited recipient; no sensitive data); scientific research (minimum data, SCCs or accredited recipient; no sensitive data). Without the safeguard the exemption lapses (Art. 6).
- PDPL Art. 29 lifts conditions only in extreme necessity to protect life/vital interests or prevent, test for or treat disease. Assess risk before every Art. 4 transfer and continuous/large-scale sensitive transfers (Art. 7).
- Foreign logs, backups, analytics, error tracking, AI/LLM APIs or support tools are transfers. A CDN terminating TLS abroad sees cleartext; use DNS-only routing or a Saudi-pinned region where residency matters (**inferred** from Art. 29). Ad pixels/tags: `references/localization/digital-product-launch.md`.

### Copies of identity documents

Copying or photographing an official ID (National ID, Iqama, passport, licence) is **prohibited** unless required by law or requested by a competent public entity (PDPL Art. 28; Implementing Reg. Art. 31). Consent, masking and encryption do not permit a copy. Collect the number and verify via the issuer (`references/localization/fields/identity.md`). For permitted copies, record the legal basis, protect them and destroy when no longer required. An image used for identification (e.g. face matching) is biometric and sensitive.

### Classifying form fields

Mask identifiers in lists and logs to the last four characters. Formats: `references/localization/forms-validation-and-ux.md` and `references/localization/forms-and-fields.md`.

| Field | PDPL class | Mask in UI | Keep out of |
|---|---|---|---|
| National ID, Iqama, border no., passport no. | Personal (identifier) | `••••••7890` outside owner entry/review | URLs, query strings, analytics, logs, error reports, browser storage |
| Permitted ID/passport image | Personal; sensitive (biometric) if used to identify | No thumbnails in lists | Browser storage; retention past purpose |
| Names, date of birth | Personal | Show age or year where enough | |
| Gender | Personal; ask only if needed | | |
| Nationality | Personal; sensitive if revealing ethnic origin | | Ethnicity inference |
| Mobile, email | Personal | `+966 5• ••• 4567`, `s•••@example.sa` in admin lists | Logs (OTP codes) |
| National Address | Personal | Street and building in admin lists | Analytics |
| IBAN | Personal (financial) | `SA•• •••• … 7519` | Anywhere outside payout flow |
| Salary | Personal; credit data if used for financing | Role-restricted | Peer-visible lists |
| CR / UNN, VAT number | Business identifier (personal for sole proprietors) | No | |
| MRN, insurance member ID, sick-leave code, health detail | Sensitive (health) | Always, outside clinical flow | Browser storage, third-party scripts, analytics |
| Religion (incl. fasting/prayer preferences, **inferred**: `references/core/prayer-and-ramadan.md`), criminal record, unknown parentage | Sensitive | | Forms, unless required by law |

### Frontend rules

- Keep identifiers and sensitive data in memory only (incl. drafts); never in `localStorage`, `sessionStorage` or IndexedDB.
- Mask by default with a "show" toggle on the owner's screen; `autoComplete="off"` on shared devices.
- Send error reporting and analytics field names/keys, never values; keep third-party scripts (chat, heatmaps) off sensitive routes.
- Health consent: separate, versioned outside terms; renew when scope expands, not for editorial edits. Draft example: «أوافق على معالجة بياناتي الصحية… لغرض تدريبي فقط، واطلاع مدربي عليها.» Minor's flow: «(لمن هم دون 18 سنة) أنا وليّ أمر المتدرب، وأوافق… نيابةً عنه.» (Saudi app draft).
- Gate age-restricted features before enabling; hide minors' names from public display by default (**inferred**; unknown age does not establish minority).
- Separate rights requests (access, export, correction, deletion, objection, withdrawal); time-box staff health-data access and log reasons.
- Host privacy policies and terms in the product with offline copies.

### Sector residency

| Regime | Hosting requirement |
|---|---|
| NCA ECC-2:2024 | Government bodies, their companies and critical infrastructure. ECC-1 in-Kingdom control removed; localization sits with NDMO/SDAIA rules (**unverified** text). |
| NCA CCC-2:2024 | Cloud providers and tenants serving those entities. |
| Government Cloud First Policy (MCIT, Oct 2020; Feb 2019 draft; approval **unverified**) | Government entities (excl. SAMA and defence/security). Level 1–2 data -> government cloud (NIC) if compliant, else approved internal hosting; Level 3 -> NDMO approval for commercial government cloud; Level 4 -> commercial government cloud (**verify** against current DGA/NDMO rules). |
| CST cloud regulations | Providers register by class (A, B, C), setting permitted data/sectors (**secondary-only**): `references/localization/cloud-and-ai-providers.md`. |
| SAMA | Cyber Security Framework 3.4.3: public/hybrid cloud needs prior SAMA approval (private cloud out of scope); in principle only KSA-located cloud services, external needs explicit SAMA approval (SAMA Rulebook, Cloud Computing; **verify**). |

Region availability, CST classes and AI processing locations: `references/localization/cloud-and-ai-providers.md`. Confirm exact service/deployment before claiming local processing.

## Sources

[Sources for this guide](../citations/compliance/data-protection.md)