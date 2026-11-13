# Cloud and AI providers

Hosting and AI-provider choice for Saudi clients: CST cloud registration, in-Kingdom regions, AI services with local processing, and SDAIA's AI rules. PDPL transfers and the sector residency table: `references/compliance/data-protection.md`; Arabic model quality: `references/localization/developer-resources.md` (Arabic models).

**How current is this.** Checked 13 Nov 2026. Slower to change: the CST class structure and the SAMA cloud rule (both still **verify** on the current text). Live: region status, service and model lists per region, CST registrations, SDAIA's draft AI policy. Re-check a provider's region and service page before every recommendation.

## Defaults

1. **Classify the data and the client before choosing a region.** Client sector (government, CNI, SAMA-regulated, health, private) and data class (public, confidential, secret, top secret) decide the hosting; provider marketing does not.
2. **Government, government-owned and CNI clients: in-Kingdom, on a CST-registered provider whose class covers the data** (in-Kingdom rule **secondary-only**, below), with NCA ECC and CCC applied. Top-secure and secure (Level 1–2) government data first follows the Cloud First Policy route to the government cloud or approved hosting (`references/compliance/data-protection.md`). Ask the client which classification and control set it applies.
3. **SAMA-regulated clients: in-Kingdom public or hybrid cloud, after SAMA approval.** SAMA approval comes before the contract; cloud outside the Kingdom needs explicit SAMA approval (SAMA Rulebook 3.4.3). Private (internal) cloud is out of that rule's scope.
4. **Health clients: default in-Kingdom** (**inferred**). Health data is sensitive under PDPL; a health-specific in-Kingdom hosting rule from MOH or NHIC was not confirmed (**unverified**). Ask the client's compliance team.
5. **Unregulated commercial B2C and B2B: a foreign region is allowed with a PDPL transfer route.** Local hosting is an option, not a PDPL requirement (`references/compliance/data-protection.md`).
6. **Region exists ≠ service available ≠ model processed in-region.** Check three things separately: the region is live, the exact service or model is offered there, and the provider commits contractually to in-region processing, logs and support access.
7. **Never promise "in-Kingdom AI" from a provider name or a region announcement.** Get the model, region, abuse-monitoring and log locations, and support access in writing.
8. **Treat SDAIA's AI documents as guidance today, and design for the draft Responsible AI Policy:** inventory, risk class, human oversight and records cost little now and may become mandatory.

## Decision guide

| Client / data | Hosting default | Check |
|---|---|---|
| Ministry, authority, government-owned company, CNI | In-Kingdom; Cloud First Policy level first; on commercial cloud, CST Class C for secret or top-secret data (class scope **secondary-only**) | Client's data classification; NCA ECC-2:2024 and CCC-2:2024; Cloud First Policy level (`references/compliance/data-protection.md`) |
| Bank, finance company, payments (SAMA) | In-Kingdom public or hybrid cloud | SAMA approval before contract; outsourcing rules; ask SAMA or the client where backups and DR may sit (**unverified**) |
| Insurer (Insurance Authority, ia.gov.sa) | In-Kingdom (**inferred**) | The Insurance Authority now handles insurance approvals, and earlier SAMA-issued insurance rules stay in force until replaced (IA FAQ). Cloud and outsourcing requirements **unverified**: check IA before contracting |
| Hospital, clinic, health app | In-Kingdom (**inferred**) | Client's MOH/NHIC obligations (**unverified**); PDPL sensitive-data rules |
| Private B2C/B2B, no sector regulator | Any region with a PDPL transfer route; in-Kingdom if the buyer asks | Transfer record; sub-processors; AI API locations |
| Vendor selling to any of the above | The buyer's rule, flowed down by contract | Tender cyber annex; questionnaire asks for CST class and NCA compliance |

**Ask the user when:** the client is government, CNI, SAMA-regulated or health; the data classification is unknown; an AI feature will send personal or classified data to a model API.

## Core knowledge

### CST cloud registration

- **Instrument:** Cloud Computing Services Provisioning Regulations, CST Decision 506/1445, decision date 08/10/2023 (CST regulation page). A CST statement that "version (4)" is in force from 25/03/1445H (10 Oct 2023) and replaced CCRF v3 was seen in search snippets only (**verify**). The PDF text was not fetched (404).
- **Who registers:** providers that directly or effectively control a cloud system's data centre or critical infrastructure (search snippet of the regulation, **verify**). A reseller or tenant does not get the provider's class by reselling it (**inferred**).
- **Classes on CST's service page:** A, B and C. Documents: Class A, a Tier 2+ constructed-facility certificate or ISO/IEC 27001 for the data centres; Classes B and C, a Tier 3+ "Constructed Facility and Operational Sustainability" certificate. Fee "Not Applicable"; apply through CST's Business Portal with Nafath.
- **What each class may host (Huawei's FAQ, **secondary-only**):** Class C: public, confidential, secret and top-secret data, including government; Class B: public and confidential; Class A: public only; Qualifying category: individuals and private sector, excluding the financial sector. Huawei's FAQ also says "four categories"; CST's page lists three classes plus a Qualifying registration guide.
- **Count:** CST's 15 Nov 2023 release: 30 registered providers, 17 in Category C; Google Cloud newly registered in Category C; six global providers (Google Cloud, SAP, Oracle, Alibaba Cloud, Cloud4C, Huawei Cloud). It gives no class for the other five.
- CST's registered-provider list page did not render on 13 Nov 2026. Ask the provider for its CST certificate (class, legal entity, data centres covered, expiry) rather than relying on a press release.

### Sector rules that drive hosting

- **SAMA (Rulebook, Cloud Computing 3.4.3):** "the Member Organization should obtain SAMA approval prior to using cloud services" or "signing the contract with the cloud provider"; "in principle only cloud services should be used that are located in Saudi Arabia"; outside the Kingdom needs "explicit approval from SAMA". Not applicable to private cloud.
- **Government data:** a law-firm summary (Morgan Lewis, 27 Mar 2026) says government agency data "must remain within Saudi Arabia, subject only to narrow law-based exceptions" (**secondary-only**). The existing ECC-2:2024 note (in-Kingdom control moved to NDMO/SDAIA rules, text **unverified**) still stands: cite the client's own classification policy, not this summary.
- **NCA:** ECC for government and CNI, CCC for cloud providers and tenants serving them; Google states its Class C covers Dammam "based on NCA assessment against the ECC and CCC frameworks" (provider claim).
- **Health:** no primary MOH or NHIC hosting text found. Vendor blogs claim NHIC requires in-Kingdom EHR hosting (**unverified**).

### In-Kingdom cloud options (13 Nov 2026)

| Provider | Location / region ID | Date | Status | CST class | Notes |
|---|---|---|---|---|---|
| Google Cloud, sold through CNTXT | Dammam, `me-central2` | Opened 15 Nov 2023 (Google press release) | Live | C (CST release, 15 Nov 2023) | KSA billing addresses must buy all Google Cloud regions through CNTXT, its "exclusive reseller"; support through CNTXT. Sovereign Controls by CNTXT (EKM with Key Access Justifications, Saudi-based support) GA by 20 Aug 2024 |
| Oracle OCI | Jeddah `me-jeddah-1`; Riyadh `me-riyadh-1` | Jeddah 2020 (**secondary-only**); Riyadh 31 Jul 2024 (Oracle release note; press launch Oct 2024) | Live | C (Oracle blog, **secondary-only**: page returned 403) | Both hosted in center3 data centres (**secondary-only**) |
| Huawei Cloud | Riyadh | Launched Sep 2023 (**secondary-only**) | Live (**secondary-only**) | C (Huawei FAQ; no date) | Hosted in a center3 facility (**secondary-only**) |
| Alibaba Cloud via SCCC (stc-led JV) | Riyadh, two data centres | Jun 2022 (**secondary-only**) | Reported live | Registered (CST Nov 2023 release); class **unverified** | Buy through SCCC |
| Microsoft Azure | Saudi Arabia East, Eastern Province, 3 AZs | Announced 31 Aug 2026 for November 2026 | Announced; **not listed** in Azure's region list (page updated 10 Nov 2026) | **unverified** | Microsoft: "supported Microsoft cloud and AI services"; no service list |
| AWS | Saudi Arabia region | Announced Mar 2024; "on track to launch in December 2026" (31 Aug 2026) | Announced | **unverified** | Region code not published (**unverified**) |
| stc: stc cloud, stc Alloy | In-Kingdom (sites **unverified**) | stc Alloy (Oracle Alloy) announced 23 Apr 2024 (**secondary-only**) | **unverified** | **unverified** | stc's own cloud brand; class not found on any page read |
| center3 (stc) | 25+ data centres incl. Riyadh, Jeddah, Dammam (**secondary-only**) | – | Live (colocation) | Data-centre operator; cloud class **unverified** | Hosts Oracle and Huawei regions; colocation, not a public cloud |
| HUMAIN | Riyadh and Dammam AI data centres, up to 100 MW each (**secondary-only**) | Targeted for H1 2026 (Bloomberg, Aug 2025, **secondary-only**); not confirmed by 13 Nov 2026 | Go-live **unverified** | **unverified** | AWS: up to 50 MW in an "AI Zone" by 2028; HUMAIN–stc data-centre JV (Feb 2026, **secondary-only**) |

"Live" for secondary-only rows means reported launched; confirm on the provider's region page. Data-centre capacity is not a cloud service you can buy.

### AI services with in-Kingdom processing

- **No closed frontier model was confirmed to process inside KSA on 13 Nov 2026.** Every route below is either unconfirmed per model or future.
- **Google Vertex AI (Dammam):** "core offerings" went live in Dammam in May 2024 (Google blog, 20 Aug 2024). Google's generative-AI locations page has a Dammam column, but no model availability was readable there on 13 Nov 2026, and it states "Endpoints don't guarantee data residency or in-region ML processing." Gemini or partner models in `me-central2`: **unverified**. Check the locations and data-residency pages for the exact model version.
- **Azure OpenAI / Foundry in Saudi Arabia East:** **unverified**; the region was not yet listed. Global deployment types are not in-region processing.
- **Amazon Bedrock in the Saudi region:** future. AWS says the region will provide "access to leading AI services like Amazon Bedrock" and that HUMAIN's ALLaM "will soon be available through Amazon Bedrock"; neither is a launch-day commitment.
- **HUMAIN Node:** OpenAI-compatible API (`https://api.node.humain.com/v1`), `humain-m3` in limited preview (access and feature limits per press coverage, **secondary-only**); broader access "opening soon"; no pricing shown. It advertises "Global, in-Kingdom, or sovereign hosting" per workload, but does not say where a given request runs: get it in writing. ALLaM is not named there; ALLaM 34B powers HUMAIN Chat (`references/localization/developer-resources.md`).
- **Self-hosting open weights on in-Kingdom compute** is the only route where you control the processing location yourself (**inferred**). Check the licence first.
- Sending personal data to any model API outside KSA is a transfer (`references/compliance/data-protection.md`).

### SDAIA AI rules

| Instrument | Date | Status | What it asks of businesses |
|---|---|---|---|
| AI Ethics Principles 2.0 | Sep 2023 (14 Sep per DataGuidance, **secondary-only**) | Guidance | Seven principles; voluntary registration with SDAIA; "motivational" compliance badges (**secondary-only**) |
| Generative AI Guidelines: Government; Public | 10 Jan and 11 Jan 2024 (**secondary-only**) | Non-binding guidance | Responsible use by public servants, and by developers and users in the Kingdom |
| Deepfakes Guidelines (SDAIA-P119) | SDAIA's index: 15 May 2025; regulations.ai: Sep 2024; Arab News coverage 9 May 2026: **dates disagree** | Guidance (binding status not stated) | Reported: explicit consent and auditable records before using a person's likeness; visible, tamper-resistant watermarks; removal requests (**secondary-only**). Consent rules for content: `references/business/content-production.md` |
| Draft Responsible AI Policy | Istitlaa consultation 3 Apr–3 May 2026 (**secondary-only**); still draft on 4 Nov 2026 | **Draft, not in force** | See below |
| Draft AI-First Policy | Consultation 2026 (**secondary-only**) | Draft | Public-sector AI adoption; private sector only "where appropriate" |

Draft Responsible AI Policy as summarised by AS&H Clifford Chance (4 Nov 2026, **secondary-only**): applies to public, private and non-profit entities and individuals developing, operating, deploying or using AI in the Kingdom; phased, first for high-risk sectors and large companies "as determined by SDAIA". Four risk tiers; Critical Risk is prohibited. High-risk systems: safety report and test results reviewed by SDAIA before deployment, annual accredited third-party audit, sandbox certificate before market. AI service providers register products on an AI Governance Platform. Badges: high-risk systems at least "Assured", limited-risk at least "Confirmative". Responsible AI assessors, documentation and human oversight throughout. Final text may change: describe it as a draft and date it.

## Check before delivering

- [ ] Client sector and data classification recorded; hosting default taken from the table, with the question asked where unknown.
- [ ] Provider's CST certificate (class, entity, expiry) seen, not inferred from a press release.
- [ ] Region confirmed live on the provider's own region page on the delivery date; each needed service and model version listed there.
- [ ] AI processing, logs, abuse monitoring and support access locations confirmed in the contract or DPA; "in-Kingdom" not claimed otherwise.
- [ ] SAMA approval planned before contract signature for regulated finance; backup and DR locations agreed with the client.
- [ ] SDAIA guidance described as guidance; Responsible AI Policy described as a draft with its date.

## Sources

Citations: `references/citations/localization/cloud-and-ai-providers.md`. Open only to verify or cite a claim.
