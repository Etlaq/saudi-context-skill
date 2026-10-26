# Data protection and residency

Classify data, choose lawful bases, plan transfers and hosting.

## Defaults

- The Saudi PDPL covers personal data about people in KSA, even when processed abroad. SDAIA regulates it.
- Consent is the default unless a statutory exception applies. It must be specific, clear, freely given and easy to withdraw. Store its time, version and text.
- Choose a lawful basis per purpose (Art. 5–6). Consent must be explicit for sensitive data, credit data and fully automated decisions (Implementing Regulation Art. 11); marketing needs opt-in. Other Art. 6 bases can cover sensitive data: the unreachable subject's actual interest, another law or prior agreement, public-entity security/judicial needs. **Legitimate interest cannot**. Keep sensitive data out of marketing.
- National ID/Iqama numbers, passport numbers, IBANs, phones, emails and addresses are personal, not sensitive, data under the PDPL. Minimize collection, mask UI and logs, and delete on schedule. Sector rules or contracts often require masking.
- Support access, export, correction and deletion requests. Record them and respond within 30 days, subject to the extension below. Self-service is recommended (**inferred**), not legally prescribed.
- Keep a breach runbook (Breach notification).
- **Every cross-border transfer needs a legal route:** adequacy or one of the five Art. 4(2) exemption cases, with its named safeguard: unmodified SDAIA SCCs, binding common rules or an accreditation certificate. Record the case with its safeguard; a safeguard alone is no route (**inferred** from Art. 4(1)). List every sub-processor and country.
- Default to in-Kingdom storage, backups and logs for government, critical-infrastructure, finance (SAMA-regulated) or health clients. Confirm classification with their compliance team.
- Write privacy notices and consent in the audience's language. Arabic and English are recommended for bilingual products (**inferred**). Cover purpose, legal basis, retention, recipients, transfers and rights.

## Decision guide

Before choosing processing or hosting:

- For public bodies, government-owned companies, critical-infrastructure operators and regulated financial or health organisations, confirm classification and hosting rules with client compliance.
- Identify sensitive data (health, biometric, religious, criminal), children's data and credit data.
- Map any foreign storage, logs, backups, analytics, AI APIs, support access and SaaS sub-processors.
- Check Implementing Regulation Art. 25 impact-assessment triggers. Being public-facing alone is no trigger.

Check organisation-specific duties:

- Commercial B2C apps may use foreign regions with a valid transfer route, subject to sector restrictions or approval. Check provider availability and CST registration or licensing separately.
- Register controllers that are public entities, process sensitive data, mainly process personal data, or are individuals processing beyond personal or family use. Appoint a DPO for large-scale public-entity processing, regular systematic monitoring or core sensitive-data processing. Check SDAIA's rules for both.
- For children and people lacking capacity, get the legal guardian's consent and verify their authority.

## Core knowledge

### PDPL concepts

| Concept | What to know |
|---|---|
| Law | Personal Data Protection Law (Royal Decree M/19 of 1443H (2021); amended by M/148 of 1444H (2023); decree numbers repeat across years, see `legal-system.md`). In force 14 Sep 2023; enforced since 14 Sep 2024. |
| Regulator | SDAIA, via the National Data Governance Platform. A proposed move of competence to NDMO is unconfirmed (unverified). |
| Scope | Processing in KSA, and processing abroad of data about people in KSA |
| Lawful bases | Assessed per purpose. Consent (default), explicit when it covers sensitive data, credit data or automated decisions; data subject's actual interest when unreachable; law or agreement; public-entity security/judicial needs; legitimate interest (excluded for sensitive data; documented assessment first) |
| Sensitive data (Art. 1) | Racial/ethnic origin; religious, intellectual or political belief; security and criminal data; biometric; genetic; health; data indicating unknown parentage. Credit and location data were removed in 2023, but credit data still needs explicit consent. |
| Rights | Be informed, access, copy in a readable format, correction, destruction. Respond within 30 days (extendable by 30 with advance notice and reasons; **verify**). |
| Records / DPIA | Keep records of processing. Art. 25 requires a documented impact assessment for sensitive-data processing; combining datasets from different sources; the specified large-scale or repeated processing involving limited capacity, monitoring, emerging technologies or automated decisions; and products or services likely to cause serious privacy harm. |
| Penalties | Administrative: warning or fine up to SAR 5M (can double for repeats). Criminal: up to 2 years and/or SAR 3M for disclosing sensitive data with intent to harm or for benefit (**verify**). |
- Citation trap: health data is sensitive through the Art. 1 definitions and Art. 23; Art. 5 has no paragraph 3, though "Art. 5(3)" is often cited. Quote the gazetted Arabic text.
- SDAIA's DPO rules give "health and fitness data through wearables" as an example of processing that needs a DPO (**verify** the current rule).

### Breach notification

Notify **SDAIA within 72 hours** (**verify**) of awareness if a breach may harm data subjects or their rights. Notify affected subjects without undue delay if it may harm their data or conflict with their rights or interests (Implementing Regulation Art. 24). Explain the risks and protective steps. Record every breach, notified or not.

### Cross-border transfers

- A transfer must not prejudice national security or vital interests, and protection must stay no lower than the PDPL's (Art. 29).
- Legal routes (Transfer Regulation, amended Sep 2024):
  1. Adequacy (Art. 3): the destination is on SDAIA's list (whether a list has been published is unverified).
  2. Art. 4(2) exemption cases: the controller is exempt from the conditions of PDPL Art. 29(2)(b)–(c) only in the listed cases, and only with that case's safeguard (Art. 4(1)): SDAIA Standard Contractual Clauses (four modules, governed by Saudi law, used unmodified), binding common rules for groups, or an accreditation certificate. Other transfer conditions still apply.
- Record each Art. 4 transfer as case plus safeguard: government-to-government (data-protection clauses in the agreement); occasional or limited transfers (SCCs or an accredited recipient; no sensitive data); central processing in a multinational group (binding common rules, SCCs or an accredited recipient); a service delivered to the data subject (accredited recipient; no sensitive data); scientific research (minimum data, SCCs or an accredited recipient; no sensitive data). Without the safeguard the exemption lapses and the transfer stops (Art. 6).
- PDPL Art. 29 lifts its conditions only in extreme necessity to protect a person's life or vital interests, or to prevent, test for or treat disease.
- Assess risk before every Art. 4 transfer and continuous or large-scale sensitive-data transfers (Art. 7).
- Personal data sent abroad through logs, backups, analytics, error tracking, AI/LLM APIs or support tools is a transfer. A CDN terminating TLS abroad sees cleartext; use DNS-only routing or a Saudi-pinned region where residency matters (**inferred** from PDPL Art. 29). Launch rules for ad pixels and analytics tags: `../localization/digital-product-launch.md`.

### Copies of identity documents

Copying or photographing an official identity document (ID, Iqama, passport, licence) is **prohibited** unless required by law or requested by a competent public entity (PDPL Art. 28; Implementing Regulation Art. 31). Consent, masking and secure storage do not permit a copy. Collect the number and verify through the issuer (`../localization/fields/identity.md`). For permitted copies, record the legal basis, protect them and destroy them when their purpose ends unless legally required to retain them.

An image used for identification, such as face matching, is biometric and sensitive data.

### Classifying form fields

| Field | PDPL class | Mask in UI | Keep out of |
|---|---|---|---|
| National ID, Iqama, border number, passport number | Personal (identifier) | `••••••7890` outside the owner's own entry and review | URLs, query strings, analytics, logs, error reports, browser storage |
| Passport or ID image (only where a copy is permitted: see above) | Personal; sensitive (biometric) once processed to identify someone, such as face matching | no thumbnails in lists | browser storage; retention past its purpose |
| Names, date of birth | Personal | show age or year where enough |  |
| Gender | Personal; ask only if needed |  |  |
| Nationality | Personal; sensitive if it reveals ethnic origin |  | ethnicity inference |
| Mobile, email | Personal | `+966 5• ••• 4567`, `s•••@example.sa` in admin lists | logs (OTP codes) |
| National Address | Personal | street and building in admin lists | analytics |
| IBAN | Personal (financial) | `SA•• •••• … 7519` | anywhere but the payout flow |
| Salary | Personal; credit data when used for financing | role-restricted | peer-visible lists |
| CR / UNN, VAT number | Business identifier (personal for sole proprietors) | no |  |
| MRN, insurance member id, sick-leave code, any health detail | Sensitive (health) | always, outside the clinical flow | browser storage, third-party scripts, analytics |
| Religion (including fasting mode and prayer-break preferences, **inferred**: see `../core/calendar-time.md`), criminal record, unknown parentage | Sensitive |  | forms, unless the law requires it |

Mask identifiers in lists and logs to the last four characters. Field formats: `../localization/forms-and-fields.md`.

### Frontend rules

- Keep identifiers and sensitive data in memory only, including drafts. Never put them in `localStorage`, `sessionStorage` or IndexedDB.
- Mask by default with a "show" toggle on the owner's own screen. `autoComplete="off"` for ID fields on shared-device flows.
- Error reporting and analytics get field names and message keys only, without values.
- Keep third-party scripts (chat widgets, heatmaps) away from sensitive fields or unloaded on those routes.
- For consent-based health processing, get separate, versioned consent outside the terms. Renew it when processing exceeds its scope, not for editorial changes alone. Example draft: «أوافق على معالجة بياناتي الصحية… لغرض تدريبي فقط، واطلاع مدربي عليها.» A minor's flow adds a guardian line: «(لمن هم دون 18 سنة) أنا وليّ أمر المتدرب، وأوافق… نيابةً عنه.» (draft wording from a Saudi app's terms).
- If age determines access or consent, check it before enabling the feature. Hide minors' names from public display by default. These safeguards are recommended (**inferred**); unknown age does not legally establish minority.
- Separate rights requests: access, export, correction, deletion, objection and consent withdrawal. Time-box staff health-data access grants and record reasons.
- Host privacy policies and terms in the product, with offline app copies, so consent screens work without external hosting.

### Sector residency

| Regime | What it means for hosting |
|---|---|
| NCA ECC-2:2024 | Government bodies, their companies and critical-infrastructure operators. The ECC-1 in-Kingdom hosting control was removed; localization now sits with the NDMO/SDAIA data-management rules (their text unverified). |
| NCA CCC-2:2024 | Cloud providers and tenants serving those entities. |
| Government Cloud First Policy (MCIT, October 2020; earlier text a February 2019 draft; approval status **unverified**) | Government entities (excluding SAMA and defence/security bodies). Level 1–2 (top secure, secure) data goes to the government cloud (NIC) if it meets the requirements, otherwise approved internal hosting; Level 3 (restricted) needs NDMO approval for commercial government cloud; Level 4 (open) may use commercial government cloud providers. **verify** against current DGA/NDMO rules. |
| CST cloud regulations | Providers are licensed by class; higher classes may host more sensitive government data. |
| SAMA | Cyber Security Framework 3.4.3; public and hybrid cloud use needs SAMA approval before contracting (private cloud is out of scope), and in principle only cloud services located in Saudi Arabia; services outside need explicit SAMA approval (SAMA Rulebook, Cloud Computing; **verify** the current version). |

As of October 2026, Google (Dammam), Oracle (Jeddah, Riyadh), Huawei (Riyadh) and an Alibaba partner region (Riyadh) were reported GA; Microsoft's 31 August announcement specifies November 2026 availability for Saudi Arabia East, and AWS retains a December 2026 launch target. Announcements do not prove current general availability. Check the provider's live region and service list before choosing (**verify**).

### Engineering checklist

- [ ] Map fields, sensitive and credit data, and lawful bases per purpose.
- [ ] Granular consent, stored receipts, one-click withdrawal; export, correction and deletion endpoints with a 30-day SLA timer.
- [ ] Incident runbook with a 72-hour SDAIA clock and subject notice templates.
- [ ] Sub-processors, countries, transfer routes and risk assessments recorded; regulated-sector residency confirmed with clients for backups, logs and support access too.
- [ ] Required controller registration and DPO; recorded Art. 25 applicability check; triggered DPIA completed before launch.
- [ ] IDs and phones minimized, expired and masked to the last four characters in logs.

## Check before delivering

- [ ] PDPL assessed separately from GDPR: consent default, own transfer rules and SCCs.
- [ ] Lawful bases recorded per purpose; legitimate interest assessed and documented, never used for sensitive data.
- [ ] ID copies required by law or a competent authority, destroyed after their purpose.
- [ ] Sensitive-data list uses the 2023 definition, excluding credit and location data despite old law-firm summaries.
- [ ] Each non-adequacy transfer records its Art. 4(2) case, safeguard and Art. 7 risk assessment; SCCs are SDAIA's, unmodified.
- [ ] Government, bank and hospital hosting defaults to in-Kingdom; region availability checked with the provider.

## Sources

Re-check PDPL guidance, the adequacy list, NDMO localization rules and cloud region status. Confirm compliance decisions with the official texts (SDAIA, NCA, SAMA Rulebook) and counsel.

- PDPL text (SDAIA): https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL
- Implementing Regulation: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2
- SAMA Rulebook, Cloud Computing: https://rulebook.sama.gov.sa/en/343-cloud-computing-0
- Transfer Regulation: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/RegulationonPersonalDataTransferOutsidetheKingdom ; English PDF: https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf ; update announcement (SPA): https://spa.gov.sa/en/w2163905
- SDAIA Standard Contractual Clauses: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/StandardContractualClauses
- Controller registration rules: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/Rulesandguidelinesp2
- NCA ECC-2:2024: https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf ; CCC: https://nca.gov.sa/en/regulatory-documents/controls-list/ccc/
- CST Cloud Computing Services Provisioning Regulations: https://www.cst.gov.sa/en/regulations-and-licenses/regulations/Document-1550 ; Cloud First Policy (October 2020): https://www.mcit.gov.sa/sites/default/files/cloud_policy_en.pdf ; February 2019 draft: https://www.mcit.gov.sa/sites/default/files/ksa_cloud_first_policy_en.pdf
- Second sources: DLA Piper https://www.dlapiperdataprotection.com/index.html?c=SA&t=law ; Mayer Brown (2023, 2024); Latham & Watkins (2023).
- Cloud regions: Google https://docs.cloud.google.com/docs/dammam-region-access ; Oracle https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm ; Microsoft https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/ ; AWS https://www.aboutamazon.com/news/aws/aws-cloud-region-saudi-arabia
- Unverified or secondary-only: SAMA Cyber Security Framework details beyond cloud (secondary-only); NDMO classification and localization text (unverified); whether SDAIA has published an adequacy list (none found in 2026 searches; no official statement fetched); a move of competence to NDMO (unverified); the AWS region code and the Alibaba partner operator (unverified).

- Microsoft target rechecked 26 Oct 2026: the 31 August provider announcement linked above still specifies November 2026 for Saudi Arabia East. No general-availability or delay notice was found in this pass; the announcement is provider evidence, not proof that a particular service is available or meets a regulator's hosting requirements.
