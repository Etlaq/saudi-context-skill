# Codex Review — Revenue systems by Saudi province and channel

Review date: 22 November 2026. Scope: the 13 cards in `province-deep-research-2026-11-22.md`, their shared §4 revenue checklist, the seven requested business references, both localization references, and the business citation directory. This is a review with proposed edits; reference files have not been changed.

## Overall verdict and evidence standard

**Needs revision in all 13 provinces before describing these as proven revenue-growth systems.** The cards contain economic context, not province-specific acquisition, fulfilment, retention and measurement systems. The shared checklist is useful but supplies no merchant cohorts, experiments, margins, CAC, LTV, delivery distributions or collected B2B revenue. No province receives a measured-growth pass.

“Supported” below means documented operating guidance or economic context in the repository, with its original evidence limits. It does not mean causal revenue proof. “Inferred system” means a proposed workflow requiring validation. The economic engines are candidate priorities; the pack does not establish comparable province-level revenue shares sufficient to rank them as dominant. Population and national platform use cannot close that gap.

### Material findings

| Priority | Finding and location | Required correction |
|---|---|---|
| High | Base §4 combines funnels, national adoption and loyalty scale without an operating loop | Every card needs a buyer, trigger, offer, conversion event, fulfilment boundary, repeat trigger, owner and outcome metric. Keep recommendations labelled inferred. |
| High | The requested “POS mada SAR 325bn (+65%)” mixes series | `sales-ecommerce.md:42` correctly calls it **mada e-commerce**. Preserve that wording. It is a measured payment-channel subtotal, usable as a floor for a consistently defined broader e-commerce payment total, never province/category TAM or incremental merchant sales. |
| High | Base §4 dates ChatGPT Ads/self-service to late 2025 | Remove that chronology. OpenAI announced intended US tests in January 2026; current documentation lists Saudi advertiser self-service availability. Access, Saudi audience inventory/targeting and profitable Saudi conversions are separate claims. |
| High | Marketplace shorthand groups Noon/Amazon with Salla/Zid | Retain the distinction already present in `consumer-apps.md:32`: the former are marketplaces; the latter are merchant storefront platforms. A Salla/Zid store does not confer marketplace demand. |
| High | BNPL four-payment example can become a universal rule | Four payments only when that provider actually offers that plan for that basket and customer. Regulatory maximum and merchant offer are different. No automatic BNPL eligibility for foreign pilgrims. |
| Medium | Qitaf membership and point price can imply reachable buyers and subsidized retention | Keep 19m+ secondary-only and dated; active members, province distribution, merchant eligibility and redemption economics are unknown. SAR 0.30 excludes VAT and is a customer point purchase price. |
| Medium | “30–60 day B2B terms” is absent from the current owner file | `sales-ecommerce.md:80` says large buyers may seek extended terms, without a numeric norm. Add 30/60 days only as explicit cash-flow scenarios or actual contract terms. |
| Medium | “Sensors” is not a named section/tool in `marketing.md` | The file has Performance marketing and Measurement principles. Describe the event instrumentation actually needed; do not invent a Sensors product, integration or source. |

### Primary-source spot checks and retrieval limits

- **Qitaf:** stc states SAR 0.30 per purchased point, excluding VAT. This establishes neither redemption value nor merchant settlement cost. [stc point purchase FAQ](https://www.stc.com.sa/en/personal/loyalty/qitaf/buy-qitaf-points.html).
- **BNPL:** the accessible Rulebook defines the licensed activity, gives up to 12 instalments, and records the December 2025 amendment to the SAR 10,000 outstanding limit. Four payments remains an offer-specific example. Article 20 restricts transactions with foreign non-residents absent SAMA non-objection, material for pilgrimage retail. An older Arabic PDF search extract still showed SAR 5,000; do not resolve this by copying the older PDF. [SAMA current BNPL Rulebook, Articles 1, 20, 22–23](https://rulebook.sama.gov.sa/en/entiresection/6523). Verify each named provider's current licence and offer before publication.
- **ChatGPT Ads:** the January announcement described planned US testing; the current Help Center lists Saudi Arabia for advertiser self-service. Neither source establishes Saudi merchant conversion uplift. [January announcement](https://openai.com/index/our-approach-to-advertising-and-expanding-access/), [current advertiser availability](https://help.openai.com/en/articles/20001245-ads-manager-availability). Do not retain “KSA unavailable” as a blanket conclusion either.
- **Mokafaa ownership:** Al Rajhi's own programme page resolves the owner that `consumer-apps.md:134` marks unverified. This does not establish access for the reviewed merchant. [Al Rajhi Mokafaa](https://alrajhibank.com/en/personal/programs/mokafaa).
- **Observed vs stated:** Worldpanel confirms 73% of CRPs **among the top FMCG brands** for local and regional brands. CRPs combine household population, penetration and purchase frequency; this is not 73% of all retail revenue, all FMCG spending, or “Saudi-made” certification. Keep Edelman boycott responses, YouGov persuasive-brand evidence and PwC local-preference responses separate from observed purchasing. [Worldpanel Saudi 2026 findings](https://worldpanelbynumerator.com/insights/saudi-arabia-brand-footprint-2026-local-fmcg-brands-kinza-growth), [CRP methodology](https://go.numerator.com/Brand-Footprint-Methodology.html).
- **PDPL:** direct marketing consent, sender identity and withdrawal controls are supported by Article 29. The proposed CRM must retain consent evidence and honor withdrawal. [SDAIA Implementing Regulation](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2).
- **Not fully reverified:** CST web report timed out; the cited Riyadh Daily membership page was inaccessible; Okaz's mada article returned 403; the SAMA BNPL PDF returned an error page, so the accessible Rulebook was used. SAMA's September 2026 bulletin search extract separates POS sales from mada e-commerce and shows 2025 mada e-commerce at 325,195,895 in the sales series, but the PDF timed out and its unit header was not inspected. Keep the repository's SAR 325bn/+65% as secondary-only pending full table/unit/year comparison. [SAMA bulletin retrieval target](https://sama.gov.sa/ar-sa/Statistics/MonthlyStatistics/Monthly_Statistical_Bulletin_For_Sep_2026.pdf).

Province economics below are reviewed against the base cards and `vision-2030.md`, not independently certified current project procurement or market shares. Exact farm, mining, project-budget and visitor-target figures in the cards are unnecessary to these recommendations and remain unverified context.

## Shared systems and required owner-file edits

These controls apply to every province, with local changes specified below.

**Marketing — `marketing.md:99`, `:106`, `:111`, `:153`.** Add an explicit lifecycle: acquisition source → consented lead → qualified inquiry/cart → backend-confirmed purchase → delivered/completed service → replenishment or renewal → lapsed-customer test. Record source, creator/link code, campaign, language, city, buyer type, consent purpose/version/time and opt-out. Join WhatsApp referral to the CRM and closed order; deduplicate browser/server events by event ID and reconcile refunds. Avoid raw chat/customer data in analytics. Keep measurement loss from non-consent visible; server-side tracking is not a consent or transfer exemption.

Unique creator codes measure attributed transactions, with leakage and existing-customer use recorded; they do not prove incrementality. Add a holdout or defensible comparison where feasible. Report language, city/province, resident/visitor where relevant, Ramadan/non-Ramadan and Hijri-aligned periods. Do not rank province channel performance from national CST use or ad reach.

**Calendar — `marketing.md:71` and `:103`.** Retain pre-Ramadan stock-up separately from early Ramadan and the last-ten-days Eid phase; national POS patterns are contextual observations, not a merchant forecast. Test White Friday/11.11/Cyber campaigns, Founding Day, National Day and back-to-school where category-relevant. Add Cyber Monday as an optional test, not a measured universal Saudi peak. Verify current Riyadh/Jeddah seasons, Abha summer dates and school calendars. Salary-week 25th–1st is a practitioner hypothesis: replace unconditional “raise budgets and bids” with “test against the audience's payroll and contribution margin.” Respect messaging hours even when purchasing runs late at night.

**Commerce — `sales-ecommerce.md:40`, `:54`, `:65`, `:73–74`, `:80–98`.** Retain mada/Apple Pay and eligible Tabby/Tamara offers, full VAT-inclusive consumer totals and real payment methods only. Show the actual instalment amount/provider on product page and checkout; use approved instalment wording, never “interest-free loan.” Subscription offers need VAT-inclusive SAR price using the riyal sign in the UI, billing interval, renewal/charge date, truthful annual saving and cancellation terms. Do not force a subscription onto seasonal gifting or one-time tourism.

Add a delivery evidence table: warehouse/origin, city/postcode zone, SKU class, stock availability, carrier, cutoff, promised range and calendar, observed on-time rate, failed delivery/return cost and holiday exclusions. **No delivery-day range can be supplied from this evidence pack:** Logistics currently prescribes a method, not region-specific transit times. Same-day requires local stock and measured capacity for each advertised zone. Track out-of-stock requests by city/SKU, approved substitutes and a named range owner; distinguish customer residence from delivery location.

**Platforms and loyalty — `consumer-apps.md:32`, `:49`, `:132`.** Compare Noon/Amazon.sa fees, fulfilment, returns and seller eligibility against a direct Salla/Zid storefront. Treat Haraj asking prices as asking prices and use it only for category-appropriate negotiation/lead tests. For HungerStation/Jahez/Keeta/Mrsool, verify each branch/address/service and commercial terms; national brand presence does not establish local service. No implicit API, listing or loyalty partnership. Add Mokafaa's verified Al Rajhi ownership and its primary citation. For Qitaf/Neqaty/Mokafaa pilots, require a partner agreement, merchant-funded reward cost, redemption settlement, fees, reversals, cohort retention and a holdout. Never add overlapping programme memberships into unique reach.

**Research and economics — `product-research.md:49–79`.** Add a city/category/channel evidence grid and Saudi-first comparisons with inspected journeys, dates and access limits. National WhatsApp use, AI adoption, payments penetration, project budgets and programme members are proxies for context, not product TAM or willingness to pay. Use placeholders `[observed CAC]`, `[contribution LTV]`, `[repeat rate]`, `[delivery cost]`, `[BNPL fee]`, `[commission]` until supplied. Never fill CPM/CPC from intuition.

Define the calculations before filling them: CAC uses the chosen acquisition-cost scope and acquired paying customers in that cohort; contribution LTV uses observed net-of-VAT revenue less product, variable fulfilment, payment/BNPL, return, reward and service costs over a stated horizon. Keep forecasts separately labelled. Incremental ROI requires a counterfactual, all incremental costs and net contribution, rather than platform ROAS alone. B2B reports qualified opportunity → proposal → signed contract → invoice → cash; award value is not collected revenue. Model 30/60-day collection scenarios without calling them national norms.

**AI/chat commerce — additions to `marketing.md` and `product-research.md`.** A bounded experiment can answer stock/delivery questions, qualify leads or create a reviewed cart from real inventory. Require Arabic evaluation, human handoff, logged failures, price/stock freshness and backend-confirmed payment; do not let generated text establish a sale or fulfilment promise. Compare completed orders and contribution net of model, integration and human-support costs against control. ChatGPT Ads is a separate exploratory acquisition channel: confirm account eligibility, audience geography/language, bidding, attribution and allowed data flows in the actual account. Advertiser access does not establish province targeting or local profitable demand. No AI-agent uplift or ChatGPT Ads conversion assumption is admissible for any province.

Keep the localization owners authoritative: `digital-product-launch.md` for optional tracking consent and messaging controls; `cloud-and-ai-providers.md` for the actual processing/log/support locations and sector conditions. A Saudi cloud-region name does not establish that an AI service processes there. Current legal/procurement details must be checked for the specific activity/tender; the repository itself marks the 2026–27 procurement transition partly unverified.

## SA-01 — Riyadh

**Verdict: plausible acquisition and procurement design; measured-growth claim fails.**

**Supported context vs proven outcomes:** the base identifies the administrative/finance hub and entertainment developments; `marketing.md:106` supports bilingual LinkedIn account lists, events and direct follow-up. `sales-ecommerce.md:86` distinguishes government Etimad from PIF/project supplier portals. None establishes finance/HQ sector shares, winning LinkedIn economics or accessible PIF budgets.

**Inferred systems:** named HQ/finance accounts → decision-maker and procurement/security mapping → consented lead → discovery/pilot → proposal → signed milestones → collected cash → renewal/expansion. Government and PIF opportunities need separate eligibility and qualification stages. For consumer/F&B, test creator/Search/Maps → local inventory/booking → completed purchase → opted-in repeat messaging. Riyadh Season and gaming are category/event hypotheses; verify the current venue and dates.

**Required edits:** `marketing.md`: add the two funnels, Arabic/English closed-sale attribution and conditional salary-week test. `sales-ecommerce.md`: add buyer-specific RHQ/exception checks, receivables scenarios and separate Riyadh city from Al-Kharj/outlying delivery zones; no same-day province coverage. `consumer-apps.md`: compare marketplace/direct and branch-level delivery, with contracted loyalty only. `product-research.md`: size reachable named accounts and consumer categories separately; Ceer/HQ/project announcements do not constitute booked sales.

**Unresolved ROI:** opportunity qualification/win rate, cycle duration, collection delay, implementation cost, channel CAC, repeat contribution and event incrementality. No AI-agent or ChatGPT Ads uplift proven.

## SA-02 — Makkah

**Verdict: must split Jeddah commerce, holy-city pilgrimage and Taif; one province funnel is inadequate.**

**Supported context vs proven outcomes:** the base records Jeddah port/commerce, pilgrimage retail/hospitality, Rabigh/KAEC industry and Taif agriculture/tourism. The 25–30% pilgrimage-income assertion is explicitly weak secondary context, not a validated revenue share. No local campaign conversion is supplied.

**Inferred systems:** Jeddah distributor/merchant accounts → samples/quote → fulfilment → reorder; pilgrim hotel/retail partnerships → arrival-language landing page → real stock/reservation → completed sale; Taif rose/gift/tour products → seasonal preorder/booking → fulfilment → opt-in follow-up. Hajj, Umrah and Jeddah Season need different calendars. Do not treat visitors as resident BNPL customers or subscription cohorts.

**Required edits:** `marketing.md`: separate resident/visitor and Jeddah/Makkah/Taif attribution; use neutral/local-reviewed language and permitted trust imagery. `sales-ecommerce.md`: record Hajj-zone access, delivery restrictions, recipient contact and returns feasibility; validate non-resident BNPL eligibility. Distinguish actual Lucid supplier requirements from planned KAEC capacity. `consumer-apps.md`: verify marketplace seller access, each food-delivery branch and relevant visitor payment acceptance. `product-research.md`: resolve population conflict before sizing; never use pilgrim totals as unique reachable retail buyers.

**Unresolved ROI:** visitor acquisition cost by language, hotel/referral commission, trip completion/cancellation, customer return probability, access-related delivery failures and distributor collection. No AI or Ads ROI established.

## SA-03 — Madinah

**Verdict: three different economic systems are needed; no proven revenue loop.**

**Supported context vs proven outcomes:** Madinah pilgrimage/date retail, AlUla tourism and Yanbu industrial business are distinct in the base. Development-room and pilgrim targets are plans, not current occupied nights, purchases or supplier orders.

**Inferred systems:** date samples/graded packs → visitor purchase or hotel wholesale → delivered order → consented reorder; AlUla operator partnerships/Search → available dated booking → completed visit → referral; Yanbu named plant accounts → technical qualification → pilot/quote → collected contract. Visitor gifting and industrial receivables require separate CRM pipelines.

**Required edits:** `marketing.md`: split Madinah/AlUla/Yanbu and visitor languages; Hijri pilgrimage comparisons and actual AlUla event dates. `sales-ecommerce.md`: add date-grade/lot traceability, heat-sensitive shipping, booking cancellation and city-specific delivery evidence; target hotel capacity cannot support a same-day promise. `consumer-apps.md`: separate physical goods marketplaces from direct reservation/storefront and verify local delivery providers. `product-research.md`: recruit actual visitors, date buyers and industrial procurement teams separately; compare price/pack size against inspected Saudi sellers.

**Unresolved ROI:** hotel/booking commissions, repeat date demand after departure, spoilage/returns, booking contribution and industrial win/collection time. Chat assistance and ChatGPT Ads remain experiments, with no revenue uplift supplied.

## SA-04 — Eastern Province

**Verdict: strong industrial context; acquisition, service and cash performance remain unproven.**

**Supported context vs proven outcomes:** Dhahran oil/energy and Jubail industrial activity support an industrial-account research priority. Al-Ahsa dates/rice/crafts and metropolitan retail are different consumer propositions. Neither “Eastern” nor national LinkedIn adoption proves procurement access or one speech/audience profile.

**Inferred systems:** plant/account list → vendor qualification → technical/site assessment → quote and milestone contract → service acceptance → cash → maintenance reorder. Consumer gifts/F&B can test Search/creators → availability → fulfilled purchase → repeat/loyalty, separately from industrial lead generation.

**Required edits:** `marketing.md`: add technical-proof content and bilingual account-to-cash reporting; do not invent LinkedIn CPL or a single Eastern dialect. `sales-ecommerce.md`: distinguish buyer supplier portals from Etimad, site-entry/service capacity and actual payment terms; split Dammam/Khobar/Dhahran, Jubail, Al-Ahsa and Hafar Al-Batin delivery zones. `consumer-apps.md`: validate marketplace/direct margins and local delivery/loyalty access. `product-research.md`: use approved-vendor requirements, purchase history and service need; oil capacity is not accessible supplier TAM.

**Unresolved ROI:** prequalification cost, technical sales effort, maintenance renewal, warranty liability, buyer concentration, days to cash and city-level retail repeat contribution. No AI/Ads uplift proven.

## SA-05 — Al-Qassim

**Verdict: credible date/agro trading hypothesis; production and festival value do not prove seller returns.**

**Supported context vs proven outcomes:** dates, Buraydah food culture and merchant history support product/category research. The base's palm/tonnage/carnival figures have no traceable merchant margin bridge and must not be reused as accessible market value.

**Inferred systems:** grower/wholesaler lots → grade/sample and price agreement → confirmed wholesale order → accepted delivery → settlement → recurring buyer; direct date/klija packs → preorder/gifting → traceable fulfilment → replenishment test. Pre-Ramadan stock-up and Eid corporate gifts should be separated from harvest procurement.

**Required edits:** `marketing.md`: split wholesale lead generation from consumer creator codes and Hijri gifting cohorts. `sales-ecommerce.md`: add grade/pack/SKU, harvest lot, storage, spoilage and return economics; track Buraydah/Unaizah availability and destination-city out-of-stock requests. `consumer-apps.md`: distinguish direct Salla/Zid repeat ordering from Noon/Amazon fees; Haraj is only a verified category/lead test, never evidence of completed prices. `product-research.md`: inspect Saudi pack/grade prices and buyers' accepted terms; test subscriptions only for demonstrated repeat consumption.

**Unresolved ROI:** realised lot price vs asking price, storage/working capital, rejected grades, gifting acquisition, reorder interval, shipping and reward funding. No AI/Ads revenue proof.

## SA-06 — Hail

**Verdict: agriculture plus event/heritage tourism are plausible; scalable systems are missing.**

**Supported context vs proven outcomes:** the base records agriculture, rock-art heritage and rally/festival activity. These establish candidate research themes, without current event attendance, merchant spend or conversion evidence.

**Inferred systems:** agricultural buyer referrals → sample/quote → accepted delivery → repeat wholesale; verified event visitors → Maps/Search/local creator → dated food/experience booking → completed service → referral or later-season reactivation. Separate event visitors from resident F&B buyers.

**Required edits:** `marketing.md`: add verified event dates, creator-specific links/codes and an off-event comparison; no Hail-only invented voice. `sales-ecommerce.md`: add Hail city vs villages/site service zones, pickup options, stock cutoffs and harvest/event capacity; regional SLA remains a placeholder. `consumer-apps.md`: confirm each marketplace category and food/courier branch rather than infer coverage from national listings. `product-research.md`: interview growers, buyers, operators and residents; test wholesale contribution and visitor booking economics separately.

**Unresolved ROI:** event-attributable demand, ordinary-week repeat orders, route density, spoilage, cancellations and wholesale cash cycle. National adoption and heritage listing do not establish TAM; AI/Ads uplift unknown.

## SA-07 — Tabuk

**Verdict: high risk of overstating project-led demand; release only conditional systems.**

**Supported context vs proven outcomes:** the base points to NEOM/Red Sea/AMAALA, farming and coastal tourism, while `vision-2030.md` requires current phase checks. Targets, announced spend and regional AI-use figures establish neither active tenders nor agent-commerce demand.

**Inferred systems:** verified operator/contractor account → current work-package and supplier qualification → tender/quote → signed scope → accepted milestones → cash. For an operating destination: dated available inventory → booking → completed stay/activity → referral; local produce needs a separate wholesale order/reorder loop.

**Required edits:** `marketing.md`: require dated operating-event and account evidence before campaigns; do not weight AI channels from the Tabuk adoption figure. `sales-ecommerce.md`: separate project supplier portals from Etimad; establish actual resort/site access and Tabuk/Umluj/Duba/Tayma routes before delivery copy. `consumer-apps.md`: verify hotel/branch delivery access and goods-channel seller eligibility, without phantom integrations. `product-research.md`: record open/constructing/planned status, reachable buyer and purchase authority; exclude unawarded giga budgets from TAM.

**Unresolved ROI:** procurement probability, qualification expense, contractor payment risk, destination occupancy/booking margin, costly remote fulfilment and seasonal demand. AI/ChatGPT Ads require controlled pilots; no conversion assumption.

## SA-08 — Northern Borders

**Verdict: mining supply/contractor research is justified; mass-consumer growth is unproven.**

**Supported context vs proven outcomes:** phosphate/Waad al-Shamal, logistics and livestock appear in the base. Mineral/production headlines and livestock counts cannot establish contracts or profitable delivery density.

**Inferred systems:** named mining/contractor needs → qualification → technical offer → service acceptance → invoice/cash → replenishment. For regional trading, validate buyers, product handling and compliant transport before repeating orders. Resident retail can test a small serviceable catchment rather than province-wide paid reach.

**Required edits:** `marketing.md`: add account-based discovery and Arar/Turaif/Rafha catchment tests; national social adoption is only context. `sales-ecommerce.md`: add site permits/entry, parts/service availability, mileage and contract collection scenarios; publish pickup/carrier options only after confirmation. `consumer-apps.md`: verify branch/address delivery and Haraj's category suitability; asking bids are not settled livestock/used-goods revenue. `product-research.md`: validate purchasing authority, route economics and customer concentration, without allocating national e-commerce totals by population.

**Unresolved ROI:** customer concentration, cost to qualify, urgent-parts inventory, failed trips, low route density and time to cash. Loyalty scale, AI use and Ads access supply no province ROI.

## SA-09 — Jazan

**Verdict: coffee/mango and coastal tourism systems need separate seasonality and fulfilment gates.**

**Supported context vs proven outcomes:** the base records Khawlani coffee, mango/agriculture, Farasan tourism and port/SEZ activity. Heritage recognition, crop tonnage and planned port capacity do not establish merchant premium pricing, visitor demand or industrial purchase orders.

**Inferred systems:** traceable coffee/mango lots → café/hotel/wholesale sample → confirmed order → quality-accepted delivery → seasonal reorder. Coffee consumer replenishment is testable; mango subscription suitability is unproven. Tourism: available ferry-linked/operator inventory → booking → completed trip → referral. Port/SEZ B2B requires independently qualified accounts.

**Required edits:** `marketing.md`: separate crop harvest, highland coffee and coastal/island visitor calendars; do not copy Abha summer seasonality to Jazan coast or infer low AI conversion from the reported adoption percentage. `sales-ecommerce.md`: add cold-chain/shelf-life, mountain routes, ferry/weather exclusions and city/SKU shortages before acquisition promises. `consumer-apps.md`: verify Jazan city/highland/Farasan branch coverage separately. `product-research.md`: inspect provenance, actual paid price, losses and local channels; no heritage-based willingness-to-pay assumption.

**Unresolved ROI:** grower procurement, grade/yield, spoilage and cold-chain cost, ferry cancellations, operator commissions and repeat coffee contribution. No agent or Ads uplift proven.

## SA-10 — Najran

**Verdict: mining/agricultural and heritage opportunities remain hypotheses; economic figures need restraint.**

**Supported context vs proven outcomes:** the base records agriculture, mining/materials and Hima heritage. Its mineral-value estimate and population/area conflicts cannot be turned into supplier revenue or a precise consumer TAM.

**Inferred systems:** identified mine/materials/agricultural buyer → specification/sample → quote → documented delivery/acceptance → cash → reorder. A small heritage booking/local F&B test may be feasible where an operator can actually serve visitors. Keep this separate from extractive-industry prospecting.

**Required edits:** `marketing.md`: use neutral Arabic or local-reviewed copy and consented account follow-up; exclude sect/tribe targeting and “conservative South” assumptions. `sales-ecommerce.md`: require named service zones, carrier evidence, weight-sensitive materials transport and real acceptance/payment terms. `consumer-apps.md`: check local restaurant/courier availability and category-appropriate marketplace/Haraj use before recommending them. `product-research.md`: resolve buyer counts and price/grade benchmarks locally, and separate reserves/resource value from annual buying budgets.

**Unresolved ROI:** qualified accounts, freight by weight/distance, returns/rejection, collections, paid visitor bookings and city repeat rate. Neither a mine-value headline nor an AI pilot implies revenue uplift.

## SA-11 — Al-Bahah

**Verdict: seasonal domestic tourism/F&B is plausible; annual retention and delivery economics unknown.**

**Supported context vs proven outcomes:** the base identifies highland tourism, honey, pomegranates and local food. National domestic-trip growth does not establish Al-Bahah occupancy or merchant spend; Thee Ain is not an inscribed World Heritage Site in this pack.

**Inferred systems:** verified summer/local-event availability → Maps/Search/creator → dated booking or restaurant order → completed visit → review/referral; honey/pomegranate sampling → traceable direct sale → replenishment if observed. Treat returning residents and occasional visitors as separate retention cohorts.

**Required edits:** `marketing.md`: add summer vs off-season tests, visitor-origin attribution and unique codes; salary-week is conditional on the resident segment. `sales-ecommerce.md`: add mountain/Tihama route boundaries, weather capacity, fresh-product handling and cancellation rules; no blanket same-day or perishable-return promise. `consumer-apps.md`: verify each destination/branch and direct-store vs marketplace margin before a loyalty partnership. `product-research.md`: measure season-specific willingness to pay and capacity; no subscription default for seasonal visitors or inferred honey premium.

**Unresolved ROI:** off-season demand, weather cancellations, staffing, travel/referral commission, delivery density and authenticated-product repeat contribution. AI/Ads tests have no supplied uplift.

## SA-12 — Al-Jawf

**Verdict: olive/date wholesale and direct sales are plausible; production dominance does not prove distribution profit.**

**Supported context vs proven outcomes:** the base describes olives/oil, dates and an olive festival, but date-output and demographic figures conflict. Production counts, awards or national output share are not reachable purchasing accounts.

**Inferred systems:** traceable oil/date grades → retailer/hotel samples → confirmed wholesale order → accepted shipment → settlement → reorder. Consumer provenance-led packs can test direct purchase/replenishment and festival acquisition, with quality claims substantiated.

**Required edits:** `marketing.md`: separate harvest/festival acquisition from recurring household consumption; measure Sakaka/Dumat Al-Jandal and destination-city cohorts. `sales-ecommerce.md`: add batch/provenance, packaging leakage/breakage, heat/storage and long-distance shipping; track oil size/date variety shortages by city and named substitutes. `consumer-apps.md`: compare Salla/Zid direct repeat ordering with Noon/Amazon fees and verified shipping reach; do not promise a Qitaf/Neqaty integration. `product-research.md`: compare actual Saudi grade/volume prices, landed contribution and wholesale accounts; resolve conflicting statistics only if used for sizing.

**Unresolved ROI:** inventory cash cycle, leakage/returns, realised prices, reorder intervals, direct-vs-marketplace acquisition and reward funding. No AI or Ads conversion evidence.

## SA-14 — Asir

**Verdict: strong seasonal-tourism hypothesis; Abha, Khamis Mushait and the lowlands need separate systems.**

**Supported context vs proven outcomes:** Abha/highland summer tourism, F&B, honey/coffee and Soudah development are recorded in the base. PIF resort spending is not operating occupancy or local merchant demand. Rijal Alma'a remains Tentative in the supplied pack, not a proven UNESCO-inscription conversion lever.

**Inferred systems:** verified summer operator/hospitality inventory → Search/Maps/local creator → completed booking/meal → review and referral; resident Khamis Mushait retail → fulfilled order → opt-in repeat; coffee/honey wholesale samples → accepted delivery → reorder. Summer origin markets and weather must be explicit rather than inferred from one province-wide persona.

**Required edits:** `marketing.md`: split Abha summer visitors, resident retail and off-season/highland/coastal cohorts; compare Hijri and school-holiday effects. `sales-ecommerce.md`: add traffic/rain/mountain route capacity, booking cancellation and perishable handling; same-day only within demonstrated local zones. `consumer-apps.md`: validate branch-level delivery and direct booking access; marketplaces and loyalty require actual merchant contracts. `product-research.md`: measure occupancy, trip completion, capacity and repeat demand, keeping Soudah future plans out of base-case TAM.

**Unresolved ROI:** seasonal CAC, booking/channel commissions, no-shows, peak staffing, weather loss, off-season utilisation and coffee/honey replenishment margin. No AI-agent or ChatGPT Ads uplift proven.

## Release criteria and remaining evidence requests

A province card may be published as an **inferred system to test** once it states its operational boundaries and unresolved evidence. Promotion to a measured revenue claim requires the named merchant/operator, evidence period, serviceable geography, actual customer cohort and a defensible comparison. No province currently meets that standard.

Before filling ROI placeholders, obtain: settled orders/refunds and net revenue by city/channel; media and creator costs; SKU availability and delivery timestamps/costs; actual platform/BNPL/loyalty contracts and fees; CRM consent and closed-won linkage; repeat/renewal cohorts; and B2B acceptance, invoice and cash dates. Use anonymized aggregates for reporting and apply the actual data-flow rules.

Preserve the good existing safeguards rather than rewriting them as proven findings: regional delivery evidence, no invented integrations, Qitaf sell-price distinction, stated-vs-measured separation, Saudi-first benchmarking, named procurement routes and no national-adoption TAM. The missing work is province-specific operational evidence and incremental economics.
