# Data protection and residency

Classify personal data, choose a lawful basis, plan transfers, confirm hosting.

## Defaults

- Apply the Saudi PDPL to any processing of personal data about people in KSA, including processing done abroad. The regulator is SDAIA.
- Consent is the default lawful basis unless a statutory exception applies. When relying on consent, make it specific, clear, freely given and easy to withdraw. Store its time, version and text.
- Pick the lawful basis per processing purpose (Art. 5–6). Where consent is the basis, make it explicit for sensitive data, credit data and fully automated decisions (Implementing Regulation Art. 11), and opt-in for marketing. The other Art. 6 bases (the subject's actual interest when unreachable, another law or prior agreement, public-entity security/judicial needs) can cover sensitive data; **legitimate interest cannot**. Keep sensitive data out of marketing.
- National ID/Iqama numbers, passport numbers, IBANs, phones, emails and addresses are personal data under the PDPL, not sensitive data. Minimize them, mask them in UI and logs, and delete on schedule; masking is often a sector or contractual requirement.
- Provide access, export, correction and deletion request flows. Record requests and meet the 30-day response deadline, subject to the permitted extension below. Self-service is a recommended interface (**inferred**), not a prescribed legal requirement.
- Keep a breach runbook (Breach notification).
- **Every cross-border transfer needs a legal route:** adequacy, or one of the five Art. 4(2) exemption cases with the safeguard that case names (unmodified SDAIA SCCs, binding common rules or an accreditation certificate). Record the case and its safeguard together; a safeguard with no case is not a route (**inferred** from Art. 4(1)). List every sub-processor and its country.
- Default to in-Kingdom hosting (storage, backups, logs) for government, critical-infrastructure, finance (SAMA-regulated) or health clients, and have their compliance team confirm data classification.
- Provide privacy notices and consent text in language the audience understands. Arabic and English are the recommended languages for bilingual products (**inferred**). Cover purpose, legal basis, retention, recipients, transfers and rights.

## Decision guide

Confirm these details before choosing the processing or hosting design:

- If the client is a public body, government-owned company, critical-infrastructure operator or regulated financial or health organisation, confirm the applicable classification and hosting rules with its compliance team.
- Identify sensitive data, such as health, biometric, religious or criminal data, as well as children's data and credit data.
- Map any foreign storage, logs, backups, analytics, AI APIs, support access and SaaS sub-processors.
- Check the impact-assessment triggers in Implementing Regulation Art. 25. A public-facing product alone does not establish that an assessment is required.

The following requirements depend on the organisation and processing:

- Commercial B2C apps may use foreign regions with a valid transfer route. Regulated-sector rules may restrict that choice or require approval. Check provider availability and the applicable CST registration or licensing requirements separately.
- Controller registration is required for public entities, controllers of sensitive data, controllers whose main activity is processing personal data, and individuals processing beyond personal or family use. A DPO is required for large-scale public-entity processing, regular systematic monitoring, or core sensitive-data processing. Confirm both against SDAIA's rules.
- For children and people lacking capacity, consent comes from the legal guardian; verify the guardian's authority.

## Core knowledge

### PDPL concepts

| Concept | What to know |
|---|---|
| Law | Personal Data Protection Law (Royal Decree M/19 of 1443H (2021); amended by M/148 of 1444H (2023); decree numbers repeat across years, see `legal-system.md`). In force 14 Sep 2023; enforced since 14 Sep 2024. |
| Regulator | SDAIA, via the National Data Governance Platform. A move of competence to NDMO was discussed; no evidence it has happened (unverified). |
| Scope | Processing in KSA, and processing abroad of data about people in KSA |
| Lawful bases | Assessed per purpose. Consent (default), explicit when it covers sensitive data, credit data or automated decisions; data subject's actual interest when unreachable; law or agreement; public-entity security/judicial needs; legitimate interest (excluded for sensitive data; documented assessment first) |
| Sensitive data (Art. 1) | Racial/ethnic origin; religious, intellectual or political belief; security and criminal data; biometric; genetic; health; data indicating unknown parentage. Credit and location data were removed in 2023, but credit data still needs explicit consent. |
| Rights | Be informed, access, copy in a readable format, correction, destruction. Respond within 30 days (extendable by 30 with advance notice and reasons; **verify**). |
| Records / DPIA | Keep records of processing. Art. 25 requires a documented impact assessment for sensitive-data processing; combining datasets from different sources; the specified large-scale or repeated processing involving limited capacity, monitoring, emerging technologies or automated decisions; and products or services likely to cause serious privacy harm. |
| Penalties | Administrative: warning or fine up to SAR 5M (can double for repeats). Criminal: up to 2 years and/or SAR 3M for disclosing sensitive data with intent to harm or for benefit (**verify**). |
- Citation trap: health data is sensitive through the Art. 1 definitions and Art. 23; Art. 5 has no paragraph 3, though "Art. 5(3)" is often cited. Quote the gazetted Arabic text.
- SDAIA's DPO rules give "health and fitness data through wearables" as an example of processing that needs a DPO (**verify** the current rule).

### Breach notification

Notify **SDAIA within 72 hours** (**verify**) of becoming aware, where the breach may harm data subjects or their rights. Notify affected data subjects without undue delay when the breach may harm their data or conflict with their rights or interests (Implementing Regulation Art. 24), and explain the risks and how they can protect themselves. Keep a breach record for every breach, notified or not.

### Cross-border transfers

- A transfer must not prejudice national security or vital interests, and protection must stay no lower than the PDPL's (Art. 29).
- Legal routes (Transfer Regulation, amended Sep 2024):
  1. Adequacy (Art. 3): the destination is on SDAIA's list (whether a list has been published is unverified).
  2. Art. 4(2) exemption cases: the controller is exempt from the conditions of PDPL Art. 29(2)(b)–(c) only in the listed cases, and only with that case's safeguard (Art. 4(1)): SDAIA Standard Contractual Clauses (four modules, governed by Saudi law, used unmodified), binding common rules for groups, or an accreditation certificate. The transfer's other conditions still apply.
- Record each Art. 4 transfer as case plus safeguard: government-to-government (data-protection clauses in the agreement); occasional or limited transfers (SCCs or an accredited recipient; no sensitive data); central processing in a multinational group (binding common rules, SCCs or an accredited recipient); a service delivered to the data subject (accredited recipient; no sensitive data); scientific research (minimum data, SCCs or an accredited recipient; no sensitive data). Without the safeguard the exemption lapses and the transfer stops (Art. 6).
- PDPL Art. 29 lifts its conditions only in extreme necessity to protect a person's life or vital interests, or to prevent, test for or treat disease.
- Keep a risk assessment before every Art. 4 transfer and before continuous or large-scale sensitive-data transfers (Art. 7).
- Logs, backups, analytics, error tracking, AI/LLM APIs and support tooling that copy personal data abroad are transfers. A CDN that terminates TLS outside the Kingdom sees the data in clear; use DNS-only routing or a Saudi-pinned region where residency matters (**inferred** from PDPL Art. 29). Ad pixels and analytics tags from a launch perspective: `../localization/digital-product-launch.md`.

### Copies of identity documents

Copying or photographing an official identifying document (ID, Iqama, passport, licence) is **prohibited** unless a law requires it or a competent public entity requests it (PDPL Art. 28; Implementing Regulation Art. 31). Consent, masking or secure storage does not make a copy permissible. Collect the number instead, and verify it through the issuer (`../localization/fields/identity.md`). Where a copy is permitted, protect it, record the legal basis, and destroy it as soon as its purpose ends, unless a law requires keeping it.

Separately, an image used to identify someone (face matching) is biometric, and so sensitive data.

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

- Keep identifiers and sensitive data in memory only; form drafts containing them stay out of `localStorage`, `sessionStorage` and IndexedDB.
- Mask by default with a "show" toggle on the owner's own screen. `autoComplete="off"` for ID fields on shared-device flows.
- Error reporting and analytics get field names and message keys only, without values.
- Exclude third-party scripts (chat widgets, heatmaps) from sensitive fields, or leave them unloaded on those routes.
- When health processing relies on consent, obtain separate, versioned consent rather than bundling it into the terms. Renew consent when the processing falls outside its existing scope. Editorial changes alone do not establish that need. Example draft: «أوافق على معالجة بياناتي الصحية… لغرض تدريبي فقط، واطلاع مدربي عليها.» A minor's flow adds a guardian line: «(لمن هم دون 18 سنة) أنا وليّ أمر المتدرب، وأوافق… نيابةً عنه.» (draft wording from a Saudi app's terms).
- If age determines access or consent, establish age before enabling the relevant feature. Withhold public display of a minor's name by default. These are recommended safeguards (**inferred**), not a rule that unknown age legally establishes minority.
- Rights requests: support access, export, correction, deletion, objection and consent withdrawal as distinct request types; staff access to health data uses a time-boxed grant with a recorded reason.
- Serve the privacy policy and terms from the product itself, with an offline copy in apps, so consent screens work without an external host.

### Sector residency

| Regime | What it means for hosting |
|---|---|
| NCA ECC-2:2024 | Government bodies, their companies and critical-infrastructure operators. The ECC-1 in-Kingdom hosting control was removed; localization now sits with the NDMO/SDAIA data-management rules (their text unverified). |
| NCA CCC-2:2024 | Cloud providers and tenants serving those entities. |
| Government Cloud First Policy (MCIT, October 2020; earlier text a February 2019 draft; approval status **unverified**) | Government entities (excluding SAMA and defence/security bodies). Level 1–2 (top secure, secure) data goes to the government cloud (NIC) if it meets the requirements, otherwise approved internal hosting; Level 3 (restricted) needs NDMO approval for commercial government cloud; Level 4 (open) may use commercial government cloud providers. **verify** against current DGA/NDMO rules. |
| CST cloud regulations | Providers are licensed by class; higher classes may host more sensitive government data. |
| SAMA | Cyber Security Framework 3.4.3; public and hybrid cloud use needs SAMA approval before contracting (private cloud is out of scope), and in principle only cloud services located in Saudi Arabia; services outside need explicit SAMA approval (SAMA Rulebook, Cloud Computing; **verify** the current version). |

As of October 2026, Google (Dammam), Oracle (Jeddah, Riyadh), Huawei (Riyadh) and an Alibaba partner region (Riyadh) were reported GA; Microsoft's 31 August announcement specifies November 2026 availability for Saudi Arabia East, and AWS retains a December 2026 launch target. These announcements do not establish current general availability. Check the provider's live region and service list before choosing a host (**verify**).

### Engineering checklist

- [ ] Data map: classify each field, flag sensitive and credit data, record the lawful basis per purpose.
- [ ] Granular consent with stored receipts and one-click withdrawal; export, correction and deletion endpoints with a 30-day SLA timer.
- [ ] Incident runbook with a 72-hour SDAIA clock and subject notice templates.
- [ ] Sub-processor list with countries and transfer route; risk assessment kept; for regulated sectors, residency confirmed with the client, including backups, logs and support access location.
- [ ] Controller registration and DPO where required; impact-assessment applicability checked against Art. 25 and recorded; DPIA done before launch where a trigger applies.
- [ ] IDs and phones minimized, expired and masked to the last four characters in logs.

## Check before delivering

- [ ] PDPL is assessed on its own terms; GDPR compliance is not taken as proof (consent default, own transfer rules and SCCs).
- [ ] The lawful basis is recorded per purpose; legitimate interest appears only with a documented assessment, and never for sensitive data.
- [ ] Exemption transfers carry their Art. 4 safeguard and an Art. 7 risk assessment.
- [ ] ID document copies are collected only where a law or a competent authority requires them, and destroyed after the purpose.
- [ ] The sensitive-data list is the 2023 one, without credit or location data (old law-firm summaries still list them).
- [ ] Each non-adequacy transfer records its Art. 4(2) case and safeguard; SCCs are SDAIA's, unmodified.
- [ ] Government, bank and hospital projects default to in-Kingdom hosting, and cloud region availability was checked on the provider's page.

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
