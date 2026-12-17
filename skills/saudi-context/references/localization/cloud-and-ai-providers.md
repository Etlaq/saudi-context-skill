# Cloud and AI providers

Hosting and AI-provider choice for Saudi clients: CST cloud registration, in-Kingdom regions, AI
services with local processing, and SDAIA's AI rules. PDPL transfers and sector residency table:
`references/compliance/data-protection.md`; Arabic model quality:
`references/localization/arabic-nlp-and-test-data.md`.

Checked 13 Nov 2026. Confirm live region status, per-region service/model availability, CST
registrations and SDAIA's draft AI policy on the authority/provider page before recommending; CST
class structure and SAMA cloud rules stay **verify** against current text.

## Defaults

1. **Classify data and client before choosing a region.** Sector (government, CNI, SAMA, health,
   private) and data class (public, confidential, secret, top secret) decide hosting.
2. **Government, government-owned and CNI clients: in-Kingdom, on a CST-registered provider whose
   class covers the data** (in-Kingdom rule **secondary-only**), with NCA ECC and CCC. Level 1–2
   data first follows Cloud First Policy to government cloud/approved hosting
   (`references/compliance/data-protection.md`). Ask which classification and control set apply.
3. **SAMA-regulated clients: in-Kingdom public/hybrid cloud after SAMA approval** (Rulebook 3.4.3).
   Approval comes before contract; foreign cloud needs explicit SAMA approval. Private cloud is
   out of scope. Agree backup/DR locations with the client; SAMA restrictions **unverified**.
4. **Health clients: default in-Kingdom** (**inferred**). Health data is sensitive under PDPL; a
   MOH/NHIC hosting rule was not confirmed (**unverified**). Ask client compliance.
5. **Unregulated B2C/B2B: foreign regions allowed with a PDPL transfer route**
   (`references/compliance/data-protection.md`).
6. **Check the region, service and processing location separately.** Verify live region, model
   availability, and contractual commitment on processing, logs and support access.
7. **Never promise "in-Kingdom AI" from a provider name or announcement.** Get model, region,
   abuse-monitoring, logs and support access in writing.
8. **Design for SDAIA's draft Responsible AI Policy now** (**verify** any final instrument before treating a draft measure as mandatory).

## Decision guide

| Client / data | Hosting default | Check |
|---|---|---|
| Ministry, authority, gov-owned, CNI | In-Kingdom; Cloud First level first; CST Class C for secret/top-secret (scope **secondary-only**) | Data class; NCA ECC-2:2024 & CCC-2:2024; Cloud First (`references/compliance/data-protection.md`) |
| Bank, finance, payments (SAMA) | In-Kingdom public or hybrid cloud | SAMA approval before contract; outsourcing rules; backup/DR locations (**unverified**) |
| Insurer (Insurance Authority, `ia.gov.sa`) | In-Kingdom (**inferred**) | IA handles approvals; prior SAMA insurance rules stay in force until replaced (IA FAQ). Cloud/outsourcing **unverified** |
| Hospital, clinic, health app | In-Kingdom (**inferred**) | MOH/NHIC obligations (**unverified**); PDPL sensitive-data rules |
| Private B2C/B2B, no sector regulator | Any region with PDPL transfer route; in-Kingdom if buyer asks | Transfer record; sub-processors; AI API locations |
| Vendor selling to above | Buyer's rule, flowed down by contract | Tender cyber annex; CST class and NCA compliance |

**Ask the user when:** client is government, CNI, SAMA or health; data class is unknown; an AI
feature sends personal or classified data to a model API.

## Core knowledge

### CST cloud registration

- **Instrument:** Cloud Computing Services Provisioning Regulations, CST Decision 506/1445
  (08/10/2023). CST approved version 4 of the regulations, version 5 of the provider guide and version 2 of the qualifying registration guide. **Verify** the current version before applying.
- **Who registers:** providers directly/effectively controlling cloud data centres or critical
  infrastructure (**verify**). Resellers/tenants do not inherit the provider's class (**inferred**).
- **Classes:** A (Tier 2+ facility or ISO/IEC 27001), B and C (Tier 3+ Constructed Facility and
  Operational Sustainability); fee N/A; apply via CST Business Portal with Nafath.
- **Class scope (Huawei FAQ):** (**secondary-only**) C = public, confidential, secret, top-secret
  (incl. government); B = public, confidential; A = public only; Qualifying = individuals and
  private sector (excl. finance). CST's page lists 3 classes + Qualifying guide.
- **Count:** CST 15 Nov 2023 release listed 30 providers, 17 in Class C (incl. Google Cloud, SAP,
  Oracle, Alibaba, Cloud4C, Huawei; classes of the other 5 not stated). Provider list failed to
  render on 13 Nov 2026. Request the provider’s CST certificate and check its class, entity, data centres and expiry.

### Sector rules that drive hosting

- **SAMA (Rulebook 3.4.3):** prior SAMA approval before using cloud or signing contract; in
  principle in-Kingdom only; foreign cloud needs explicit approval; private cloud excluded.
- **Government data:** Morgan Lewis (27 Mar 2026) says agency data must remain in KSA subject to
  narrow law-based exceptions (**secondary-only**). Existing ECC-2:2024 note (in-Kingdom control
  moved to NDMO/SDAIA, text **unverified**) stands: cite client's classification policy.
- **NCA:** ECC for government/CNI, CCC for cloud providers/tenants; Google claims Class C covers
  Dammam against ECC/CCC. **Health:** no primary MOH/NHIC rule found; vendor EHR claims **unverified**.

### In-Kingdom cloud options

| Provider | Location / region ID | Date | Status | CST class | Notes |
|---|---|---|---|---|---|
| Google Cloud (CNTXT) | Dammam `me-central2` | 15 Nov 2023 (Google PR) | Live | C (CST Nov 2023) | KSA billing buys all GCP regions via exclusive reseller CNTXT; Sovereign Controls GA by 20 Aug 2024 |
| Oracle OCI | Jeddah `me-jeddah-1`; Riyadh `me-riyadh-1` | Jeddah 1 Feb 2020 (Oracle release); Riyadh 31 Jul 2024 (Oracle RN) | Live | Oracle announced Class C; **verify** current certificate | Hosted in center3 DCs (**secondary-only**) |
| Huawei Cloud | Riyadh | 4 Sep 2023 (Huawei launch) | Live (3 AZs) | C (Huawei FAQ) | Hosted in center3 (**secondary-only**) |
| Alibaba Cloud (SCCC) | Riyadh `me-central-1` (2 zones) | Jun 2022 (**secondary-only**) | Listed partner region | Registered (Nov 2023); class **unverified** | Buy through stc-led SCCC |
| Microsoft Azure | Dammam `saudiarabiaeast` (3 AZs) | Checked 14 Dec 2026 | Preview (**verify** access/service) | **unverified** | Aug PR targeted Nov |
| AWS | Saudi Arabia region | 14 Dec 2026 directory check | Announced | **unverified** | Confirm region code and service availability before deployment |
| stc cloud / stc Alloy | In-Kingdom (**unverified**) | stc Alloy announced 23 Apr 2024 (**secondary-only**) | **unverified** | **unverified** | Class not found |
| center3 (stc) | 25+ DCs: Riyadh, Jeddah, Dammam (**secondary-only**) | – | Live (colocation) | DC operator; class **unverified** | Hosts Oracle/Huawei; not a public cloud |
| HUMAIN | Riyadh & Dammam AI DCs, <=100 MW (**secondary-only**) | Target H1 2026 (Bloomberg, **secondary-only**); unconfirmed 13 Nov 2026 | **unverified** | **unverified** | AWS <=50 MW "AI Zone" by 2028; HUMAIN–stc JV Feb 2026 (**secondary-only**) |

### AI services with in-Kingdom processing

- **No closed frontier model was confirmed to process inside KSA on 13 Nov 2026.**
- **Vertex AI (Dammam):** "core offerings" live May 2024 (Google blog, 20 Aug 2024). GenAI locations
  page lists Dammam column without readable model availability and states endpoints do not
  guarantee residency/in-region ML processing. Gemini/partner models in `me-central2`: **unverified**.
- **Azure OpenAI / Foundry (`saudiarabiaeast`):** availability and in-region processing **unverified**.
- **Amazon Bedrock (Saudi region):** future ("will provide access", HUMAIN ALLaM "soon").
- **HUMAIN Node:** OpenAI-compatible API (`api.node.humain.com/v1`), `humain-m3` limited preview
  (HUMAIN), with broader access pending. HUMAIN describes usage-based pricing. **Verify** the current rate for the model. Advertises global/in-Kingdom/
  sovereign hosting per workload without specifying where a request runs: get it in writing.
- **Self-hosting open weights on in-Kingdom compute** is the only route you control (**inferred**;
  check licence). Sending personal data to any foreign API is a transfer (`references/compliance/data-protection.md`).

### SDAIA AI rules

| Instrument | Date | Status | What it asks |
|---|---|---|---|
| AI Ethics Principles 2.0 | Sep 2023 (14 Sep DataGuidance, **secondary-only**) | Guidance | 7 principles; voluntary registration; "motivational" badges (**secondary-only**) |
| GenAI Guidelines (Gov; Public) | 10 & 11 Jan 2024 (**secondary-only**) | Non-binding | Responsible use by public servants, developers and users |
| Deepfakes Guidelines (SDAIA-P119) | Index 15 May 2025; regulations.ai Sep 2024; Arab News 9 May 2026 (**dates disagree**) | Guidance | Explicit consent & audit logs for likeness; tamper-resistant watermarks; takedowns (**secondary-only**). Consent: `references/business/content-production.md` |
| Draft Responsible AI Policy | Istitlaa 3 Apr–3 May 2026 (**secondary-only**); draft 4 Nov 2026 | Consultation text; **verify** adoption and commencement | AS&H summary (4 Nov 2026, **secondary-only**): all entities/individuals; 4 risk tiers (Critical banned); high-risk needs SDAIA safety/test review, annual audit, sandbox cert, AI Governance Platform registration, "Assured"/"Confirmative" badges, assessors & human oversight |
| Draft AI-First Policy | Istitlaa consultation, 2026 | Draft | Public-sector AI; private sector "where appropriate" |

## Sources

[Sources for this guide](../citations/localization/cloud-and-ai-providers.md)
