# Research notes: cloud, AI providers and developer services (13 Nov 2026)

Method: WebSearch plus WebFetch. WebFetch returns a model summary of the page, so text in quotation marks below is what the tool returned as a quote; anything else is a paraphrase of that summary. Search-snippet-only facts are marked "snippet".

## Claims and evidence

### CST cloud registration
- Decision 506/1445, decision date 08/10/2023. https://www.cst.gov.sa/en/regulations-and-licenses/regulations/Document-1550 . Paraphrase: page lists "Cloud Computing Services Provisioning Regulations", Decision Number 506/1445, Decision Date 08/10/2023; no version number or effective date on the page; PDF text not included.
- "Version (4)" in force 25/03/1445H = 10/10/2023, replaced CCRF v3: snippet only (search summary of CST pages). Not confirmed on a fetched page.
- Classes and documents. https://www.cst.gov.sa/en/business/services/Cloud-Computing-Registration . Class A: Tier 2+ facility certificate or ISO/IEC 27001; Class B and C: "Constructed Facility and Operational Sustainability Certificate Tier 3 or above"; fee "Not Applicable"; apply via Business Portal with Nafath. No data-hosting mapping on the page.
- Class scope. https://www.huaweicloud.com/intl/en-us/securecenter/compliance/compliance-center/ksa-classc.html . Class C "qualified to process public, confidential, secret, and top-secret data"; Class B "qualified to process public and confidential data"; Class A "qualified to process only public data"; Qualifying "qualified to deal with individuals and private sector, exclude the financial sector". Huawei "has registered and obtained the Class C license" (no date, no city). Vendor page: secondary-only.
- CST release 15/11/2023 (01/05/1445H). https://www.cst.gov.sa/en/media-center/news/CST-announces-an-increase-in-the-number-of-global-cloud-computing-service-providers-in-the-Kingdom-t . Global providers rose to six (Google Cloud, SAP, Oracle, Alibaba Cloud, Cloud4C, Huawei Cloud); total registered 30, 17 in Category "C"; Category C stated only for Google.
- Morgan Lewis, 27 Mar 2026. https://www.morganlewis.com/de/blogs/sourcingatmorganlewis/2026/03/saudi-arabia-cloud-compliance-part-1-data-residency-and-contractual-expectations . "CSPs must register with the Communications, Space and Technology Commission and obtain a class designation (A, B, or C)"; "Class determines the permitted data classifications and sectors a CSP may serve"; government agency data: "all data must remain within Saudi Arabia, subject only to narrow law-based exceptions"; "Offshore hosting of financial institution data requires prior approval from the Saudi Central Bank".

### SAMA
- https://rulebook.sama.gov.sa/en/343-cloud-computing-0 . "the Member Organization should obtain SAMA approval prior to using cloud services" / "signing the contract with the cloud provider" (4.a.2); "in principle only cloud services should be used that are located in Saudi Arabia"; outside KSA "the Member Organization should obtain explicit approval from SAMA" (4.b.1). Not applicable to private cloud.

### Regions
- Google Dammam access. https://docs.cloud.google.com/docs/dammam-region-access . CNTXT "our exclusive reseller in the region"; region `me-central2`; KSA billing addresses must buy `me-central2` or any other region through CNTXT; KSA customers "can't directly purchase Google Customer Care offerings"; Class C covers Dammam based on NCA assessment against ECC and CCC.
- Google opening date: press release URL dated 2023-11-15 (googlecloudpresscorner); blog https://cloud.google.com/blog/products/identity-security/google-cloud-expands-services-in-saudi-arabia-delivering-enhanced-data-sovereignty-and-ai-capabilities (post date "August 20, 2024"): "Building on the launch of the Google Cloud region in the Kingdom of Saudi Arabia (KSA) in November 2023"; "core offerings that went live in the Dammam cloud region in May 2024" (Vertex AI); "Sovereign Controls by CNTXT which is now generally available"; "CNTXT ensures that support personnel for Google Cloud are Saudi-based". No Gemini-in-Dammam statement.
- Vertex generative-AI locations. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations . Dammam column present, cells blank in the fetched text; "Endpoints don't guarantee data residency or in-region ML processing." Search snippets of older/other-language versions suggested Gemini 2.0/2.5 Flash rows for Dammam: not confirmed.
- Oracle Riyadh. https://docs.oracle.com/iaas/releasenotes/changes/45cb2bf5-290f-40fb-af89-b7b9455f35fe/index.htm . "Saudi Arabia Central (Riyadh)", "me-riyadh-1", "July 31, 2024". Press launch 22 Oct 2024 (Arab News, snippet). Jeddah "operational since 2020" (snippet, secondary).
- Oracle Class C: blog https://blogs.oracle.com/cloud-infrastructure/post/oci-achieves-cst-class-c-in-saudi-arabia returned 403; snippet: "first major cloud provider in Saudi Arabia to achieve Class C", Tier 3+ data centre. Secondary-only.
- Microsoft. https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/ . "31 August 2026"; "available to customers in November 2026"; "Located in the Eastern Province"; "comprising three Azure Availability Zones"; "supported Microsoft cloud and AI services"; "eligible workloads and data locally in the Kingdom". No Azure OpenAI/Foundry named.
- Azure region list. https://learn.microsoft.com/en-us/azure/reliability/regions-list (updated_at 2026-11-10). Middle East tab lists Israel Central, Qatar Central, UAE Central, UAE North; no Saudi region, not even as preview.
- AWS. https://www.aboutamazon.com/news/aws/aws-cloud-region-saudi-arabia ("Published: August 31, 2026"). "on track to launch in December 2026"; ALLaM "will soon be available through Amazon Bedrock"; region will offer "access to leading AI services like Amazon Bedrock"; "up to 50 megawatts (MW) of capacity available in Saudi Arabia's first AI Zone by 2028". Three AZs and the $5.3bn figure: snippet only.
- Huawei Riyadh: launch Sept 2023 at Huawei Cloud Summit; Gulf Business 05 Sep 2023; hosted in center3; Class C within three months (snippets, secondary). https://datacenterdynamics.com/en/news/huawei-launches-saudi-cloud-region-in-riyadh
- Alibaba/SCCC: two Riyadh data centres, early June 2022; JV of Alibaba Cloud, stc, eWTP Arabia, SCAI, SITE (snippets, secondary). https://www.theregister.com/2022/06/08/alibaba_business_continues_international_expansion/
- center3: 25+ data centres, hosts Oracle Riyadh and expanded Jeddah, hosts Huawei; colocation deal with Sahara Net (snippets, secondary).
- stc Alloy (Oracle Alloy), 23 Apr 2024: Oracle page 403; snippet only.
- CNTXT: Aramco–Cognite JV founded 2022, Aramco majority; named Google's exclusive KSA reseller (snippets, secondary); Google's docs confirm "exclusive reseller".
- HUMAIN data centres: Riyadh and Dammam, up to 100 MW each, targeted Q1/Q2 2026 (Bloomberg 25 Aug 2025, snippet); HUMAIN–stc JV Feb 2026, Together AI 250 MW at LEAP 2026, MIS SAR 1.88bn contract (snippets, secondary). No go-live confirmation found.
- HUMAIN Node. https://node.humain.com/ . "One API, one key, one bill"; HUMAIN M3 "the first model open to preview users on HUMAIN Node"; "call `humain-m3` through an OpenAI-compatible API"; base URL `https://api.node.humain.com/v1`; "Global, in-Kingdom, or sovereign hosting"; "Choose where each workload runs"; broader access "opening soon"; ALLaM not mentioned; no pricing.

### SDAIA AI documents
- Draft Responsible AI Policy. AS&H Clifford Chance briefing, 4 Nov 2026 (PDF extracted locally with pdftotext). Quotes: "The draft Responsible AI Policy (the "RAI Policy"), published for public consultation by the Saudi Data & AI Authority"; "The RAI Policy will apply to all entities in the public, private and non-profit sectors, and individuals involved in any aspect of AI within the Kingdom"; "mandatory compliance in the first stage applying to entities in high-risk sectors and large companies, as determined by SDAIA"; four tiers "Critical Risk, High Risk, Limited Risk, and Minimal or No Risk"; "the deployment of any AI system classified as Critical Risk is prohibited outright"; "all AI service providers must register their products on the AI Governance Platform"; "high-risk AI systems are required to hold at minimum the "Assured" badge, while limited-risk systems must hold at least the "Confirmative" badge"; "Deployment is prohibited unless safety reports and technical testing results are submitted to and reviewed by SDAIA. High-risk systems must also undergo annual audits by an accredited third party"; "certificate of successful Sandbox participation before they can offer their services in the market"; "The RAI Policy remains in draft form and may evolve". AI-First Policy: "will apply to public sector entities and recommends that state-owned companies and private sector entities benefit from its principles where appropriate".
- Consultation dates. https://digitalpolicyalert.org/event/39048-... : opened 3 April 2026, closed 3 May 2026, source "Public Consultation Platform Istitlaa (Official)". Istitlaa itself not fetched.
- Deepfakes. https://www.arabnews.com/node/2642878 (9 May 2026, updated 11 May): based on SDAIA-P119 published May 2025; "explicit consent before using any individual's likeness"; "non-intrusive digital watermarks"; "visible, tamper-resistant watermarks to all synthetic content". Binding status not stated. Regulations.ai dates version 1.0 to Sep 2024 (snippet). The repo's content-production citations record SDAIA's own index date as 15 May 2025.
- GenAI guidelines: government 10 Jan 2024, public 11 Jan 2024, not legally binding (DataGuidance snippet, secondary).
- AI Ethics Principles 2.0: 14 Sep 2023 (DataGuidance snippet); Tsaaro says Oct 2023; voluntary registration and "motivational badges" (Baker McKenzie/Lexis snippets, secondary).

### Developer services
- Aramex hub (403 to fetch): snippet lists Shipping Services, Rate Calculator, Shipments Tracking, Location Services APIs, each with manual and sample code. AfterShip guide: request via Aramex sales rep; separate sandbox and production credentials (secondary).
- SPL: e-commerce page snippet "Competitive pricing, easy and fast API integrations, customs clearance"; partner wiki getting-started page 404; Unicommerce: "The API username and password can be obtained from Saudi Post team." (secondary).
- SMSA: no official developer docs found; Salla help article on direct integration with an SMSA API key (snippet); Parse listing says SMSA does not publicly document a general API (secondary).
- J&T: no official developer portal found (apis.io profile, secondary); OTO and Anchanto integrations; Salla cooperation agreement (Gulf Today, 15 Mar 2024, secondary).
- Torod. https://api.torod.co/en/about-us . Developers link "API docs and webhooks" → https://help.torod.co/ ; "Compare 240+ carriers in one place". help.torod.co showed only shipping-guide categories.
- OTO: help-centre API article redirected to a login on 13 Nov 2026; snippet "width of the package, it is needed to use Aggregator shipping options".
- Salla. https://docs.salla.dev/llms.txt : pages "Authorization", "Salla Webhooks" (Signature or Token strategies), Shipping Companies, Shipments, shipment and shipping-zone webhook models, Twilight, Embedded SDK. Index read only to 100k of 197k characters.
- Zid. https://docs.zid.sa/zid-apps-overview : "all shipping and fulfillment apps must be public"; private app install needs Professional or Enterprise plan or API Access activated; partnership agreement required for public apps; Zid reviews submissions. Authorization-code grant per help-partner.zid.sa (snippet).
- ZATCA directory. https://zatca.gov.sa/en/E-Invoicing/SolutionProviders/Pages/SolutionProvidersDirectory.aspx : "Below is an indicative list of Solution Providers (SPs) on ZATCA's website who have passed ZATCA's qualification process"; "This list is a guiding list (non-legally binding to taxpayers)"; "This list is not considered as an approval by ZATCA of the e-solutions provided by the solution providers"; entries did not load.
- Qoyod. https://www.qoyod.com/en/api-integrations/ : v2.0 "Stable release"; key in "API-KEY" header; docs https://apidoc.qoyod.com/ ; "Available at no extra cost to Qoyod subscribers" vs "API integrations are available on the Pro plan and above"; "Official ZATCA Phase 2 compliance" claim.
- Wafeq. https://wafeq.readme.io/llms.txt (from developer.wafeq.com): "a private API-key integration and a multi-customer OAuth app"; tax-authority report endpoints; "Wafeq Public API vs ZATCA API" guide; no sandbox seen.
- Zoho Books KSA: vendor pages claim "ZATCA approved Phase 2" and data in Saudi data centres (snippet).

## Could not verify

- CST registered-provider list (page did not render); the class of Oracle (blog 403), Alibaba/SCCC, stc cloud, center3, CNTXT, HUMAIN; the CST regulation PDF text (404) and the class-to-data mapping on an official page; whether "version 4" wording and the 10 Oct 2023 in-force date are CST's.
- Whether Azure Saudi Arabia East is live (absent from the 10 Nov 2026 list); any Azure OpenAI/Foundry model there.
- AWS region code, launch-day services, Bedrock availability.
- Gemini or partner models in `me-central2`, and any in-region ML processing commitment.
- HUMAIN data-centre go-live; where HUMAIN Node requests are processed; any public ALLaM API.
- Huawei, Alibaba, Oracle Jeddah, stc Alloy and center3 facts beyond press coverage.
- Any MOH or NHIC rule requiring in-Kingdom hosting of health data (only vendor blogs; Tamimi health article redirected).
- SDAIA primary PDFs for AI Ethics 2.0, GenAI guidelines and Deepfakes (sdaia.gov.sa publications page returned "Request Rejected"); the Istitlaa draft text; whether the Responsible AI Policy has been issued after 4 Nov 2026.
- SPL shipping API docs (wiki 404), SMSA and J&T official APIs, Torod API reference, OTO API (login-gated), Aramex hub (403).
- Which accounting products are on ZATCA's directory (entries did not load).
- Salla app-publication requirements (not in the half of the index read).

## Pointer changes for existing files

- `references/compliance/data-protection.md:107` (CST cloud regulations row): shorten to "Providers register by class (A, B, C); class decides the data and sectors served: `references/localization/cloud-and-ai-providers.md`."
- `references/compliance/data-protection.md:110` (region status paragraph): replace with "Region status, CST classes and in-Kingdom AI options: `references/localization/cloud-and-ai-providers.md`." Update its fact too: Azure Saudi Arabia East not yet in Microsoft's region list on 10 Nov 2026.
- `references/compliance/data-protection.md:28` ("Check provider availability and CST registration or licensing separately"): add the pointer.
- `references/citations/compliance/data-protection.md:14,16` (CST and cloud-region source lines): move to the new file's citations.
- `references/localization/developer-resources.md:90` ("No closed frontier endpoint…"): keep one sentence, then point to the new file for hosting and residency.
- `references/localization/developer-resources.md:87`: keep the model-quality facts; add "HUMAIN Node access and hosting: `references/localization/cloud-and-ai-providers.md`".
- `references/localization/digital-product-launch.md:10,56`: point "cloud-region status" at the new file.
- `references/business/content-production.md:104` (deepfakes): add a pointer to the SDAIA table in the new file; keep the consent rule there.
- Layout note: the repo now moves each file's sources to `references/citations/<path>.md` with a one-line `## Sources` pointer (uncommitted working-tree change seen 13 Nov 2026). The drafts keep full URL lists; split them when merging.
