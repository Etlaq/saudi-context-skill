# Sales & E-Commerce

Online stores, payments, logistics, retail and F&B, B2B and government (B2G) sales.

## Defaults

1. Arabic-first, bilingual, mobile-first. Storefronts, checkout, terms, invoices and proposals ship in Arabic with English alongside.
2. **Show VAT-inclusive prices and the full total before payment,** including shipping and any cash-on-delivery fee, above the pay button.
3. Offer the local payment stack: mada, Apple Pay, cards, and buy-now-pay-later (e.g. Tabby, Tamara). Cash on delivery is optional and secondary.
4. Write a clear return/exchange policy that meets the statutory consumer right. Publish delivery times by region and honour them.
5. Assume registration is needed: a Commercial Registration (or freelance licence), e-store registration on the Saudi Business Center's Business Platform (business.sa, MoC), and a VAT number over the threshold. Ask the user's entity type before writing compliance text.
6. Relationship before transaction in B2B and B2G: several meetings, a senior sponsor, a longer cycle than in Western markets.
7. Government bids need Saudi presence: a Saudi entity, Etimad registration and local content documents. For foreign groups, assess RHQ status or an approved exception for the entity, tender and date. Flag it early.
8. Support customers on WhatsApp, with a fast human option. Send order updates in Arabic by SMS or WhatsApp.

## Decision guide

| Situation | Default approach | Ask the user when… |
|---|---|---|
| Own online store | Use the store launch checklist below. Use a local SaaS (Salla, Zid) for speed, or Shopify/custom for brand control | It's unclear whether they have a Saudi entity or sell cross-border from abroad |
| Marketplace (Noon, Amazon.sa) | Focus on Arabic listings, pricing and fulfilment | Whether they also want a brand store |
| Imported physical goods | Check product conformity (SASO/SABER) and SFDA scope (food, cosmetics, health) before launch | The product category is unknown |
| Retail / F&B | Plan for evening peaks, Ramadan hours, delivery apps as a channel, and franchise rules | Franchisor, franchisee, or owner-operated? |
| B2B deal | Identify decision-makers, prepare the required language versions and obtain legal review of any local agent/distributor | Who decides, and whether the buyer is government-linked |
| Government tender | Use the B2G bid checklist below. Check which procurement rules apply on the tender date | Tender date and entity; Saudi entity or foreign group? |
| Sales copy, offers | Use `references/language/copywriting.md`; a discount needs a licence (`references/business/marketing.md`) | Sale dates and licence status |

Register: storefront copy can be warm neutral Saudi spoken Arabic; terms, policies, proposals and anything for government use formal MSA (`references/language/dialects.md`).

## Core knowledge

### Online store rules (**verify** current text)
- The E-Commerce Law applies to stores serving consumers in KSA, including foreign sellers.
- Required disclosures: identity and contact details, CR, product details, full price with taxes and fees, payment and delivery terms, warranty.
- Consumer rights: **a 7-day withdrawal window from receipt for unused goods** (**verify**), excluding standard cases such as custom-made items, opened media and perishables. Defective goods stay returnable.
- Late delivery (Art. 14): unless the parties agreed another period, the customer can rescind and recover what they paid, plus costs caused by the delay, when delivery runs more than 15 days from contracting (no agreed date) or more than 15 days past the agreed date. Force majeure is excepted; the seller must also notify any expected delay. The Arabic text controls; the English translation reads "agree to extend" where the Arabic says "another period" (**verify**).
- Complaints reach MoC fast. The «بلاغ تجاري» app and the 1900 hotline handled ~210,900 reports in Q3 2026 at ~36 hours on average, with online stores the largest category (~101,700) (**secondary-only**). Resolve delivery and refund issues within a day (**inferred**).
- Publish terms, returns and privacy information in Arabic. Have counsel confirm any bilingual document's governing-language clause and translation requirements.

### Payments and checkout
- Card and wallet payments dominate; mada (debit) is essential, usually through Apple Pay. stc pay is now STC Bank, a bank rather than a wallet: check PSP support (**verify**). BNPL is mainstream for mid- and high-ticket items; show installments on the product page.
- Electronic payments were 85% of retail payments in 2025 (SAMA, **verify**); 94% of in-store card transactions were contactless (Apr 2025) and mada e-commerce reached SAR 325bn in 2025, +65% (both **secondary-only**). Give no Apple Pay share: vendor figures conflict.
- Cash on delivery has declined but still helps first-time and lower-trust buyers. If offered, show any fee up front and confirm COD orders on WhatsApp.
- Checkout norms: phone number + SMS OTP login, National Address or short address with a map pin (`references/localization/forms-and-fields.md`), Arabic RTL, mobile layout.
- Gateways: local PSPs such as Moyasar, Tap, HyperPay, PayTabs and Checkout.com support mada and Apple Pay on mada; check merchant-of-record options and whether a seller without a CR can onboard. Confirm that a foreign PSP serves Saudi-registered businesses before designing around it (**verify**). Developer docs per provider: `references/localization/developer-resources.md`.
- Labels: «بطاقة مدى أو ائتمانية»، «ادفع بـ Apple Pay»، «البطاقة المنتهية بـ 1234». Show VAT-inclusive totals with the VAT: «منها 112.50 ضريبة».
- Refunds: to the original payment method by default; a credit only when the customer accepts it separately. Make refunds idempotent and issue a credit note against the original invoice (`references/compliance/tax-einvoicing.md`).
- Marketplaces: record each seller's own ZATCA wave and snapshot their VAT status at the time of sale.

### Payment states
- Keep states distinct: created, pending, authorized, captured, failed, cancelled, expired, refunded, disputed, settled. Fulfil only after the backend confirms payment with the provider; a redirect, a `status=paid` query parameter or a client success screen does not count.
- Name the merchant of record, payer, payee, funds holder, PSP, refund and chargeback owner and settlement account before integrating. Using a licensed PSP is different from acting as a payment facilitator, wallet issuer or BNPL lender, which SAMA regulates.

### Logistics and imports
- Set delivery promises from carrier coverage and measured fulfilment times. Publish them by region; use a free-shipping threshold only when the economics support it.
- Cross-border buying is common: 55.4% of online shoppers (a share of shoppers, not spend) bought from international sites, against 95.3% from local ones (CST *Saudi Internet 2025*, **verify**). Compete on delivery time, Arabic support and local returns (**inferred**). Don't state customs de minimis rules without a current ZATCA source.
- Offer carrier pickup for returns and refund quickly; slow refunds become complaints.
- Imports: clearance through ZATCA customs (VAT applies even on small consignments), conformity certificates via SABER for most consumer products, and SFDA registration for food, cosmetics, supplements and medical goods.

### Retail and F&B
- Malls are family social destinations. Traffic peaks in the evening and at weekends, and shopping runs late after iftar in Ramadan. One large operator's footfall is flat to slightly up (Cenomi Q1 2026: +2.5% like-for-like, **verify**) while delivery grows at double digits: malls win on F&B, entertainment and events (**inferred**).
- Shops may stay open during prayer under a 2021 chambers circular (**secondary-only**, not a law; `references/core/calendar-time.md`), but many still pause briefly. Plan staffing around prayer times.
- Delivery apps (HungerStation, Jahez, Keeta and others) take substantial commissions. Price per channel and encourage direct ordering. Delivery orders reached 124m in Q4 2025 (+60% YoY, Transport General Authority); Keeta took ~10% of volume within months of its Sept 2024 launch. Busiest windows are evenings and, in Ramadan, after taraweeh to suhoor (all **secondary-only**).
- Franchising requires a disclosure document before signing and registration with MoC. Master franchises to Saudi family groups are a common entry route.
- Regional assortment. Shoppers move between regions (Makkah and Jeddah to Riyadh, the Eastern Province to Riyadh) and expect the brands and pack sizes they buy at home; a missing staple reads as a gap in the store, not a regional quirk. Stock region-specific SKUs where the customer base is mixed, track out-of-stock requests by city, offer a named substitute, and route repeated requests to whoever owns the range. A Makkah shopper who couldn't find his usual tomato paste in another city became a leadership discussion on handling shortages ([Mukhtalif, Batroli podcast clip, 24 Oct 2026](https://x.com/MukhtalifCareer/status/2114001786206114284); practice **inferred**).

### Customer experience and pricing
- Customers expect fast WhatsApp replies, a named human, polite address, Ramadan night coverage, proactive delay notices. Publish Ramadan support hours in Riyadh time, e.g. «ساعات الرد في رمضان من 21:00 إلى 01:00 بتوقيت الرياض.»
- Ramadan and Eid commerce (`references/core/calendar-time.md`): billing and subscriptions stay unchanged; purchase and delivery windows are stated separately in Riyadh time; accepted orders survive a moon-date correction; overnight slots are dated by their start.
- Reviews matter (Google Maps, marketplace ratings, X). Fake reviews and undisclosed paid endorsements carry legal risk. No representative breakdown of review channels or response-time expectations was found. Show reviewers as first name and initial, or anonymous; never name a customer in a public reply (**inferred**). What makes a negative review unlawful: `references/business/business-culture.md` (online content).
- State warranty terms on the product page; customers expect a locally honoured warranty.
- B2B price lists and SaaS pricing pages for business buyers may show prices before VAT if each one is clearly labelled «غير شامل ضريبة القيمة المضافة» and the VAT is added before payment; consumer-facing prices always include VAT (**product default**; **verify** with MoC for mixed audiences).
- Subscriptions: show the monthly price VAT-inclusive with the billing period («49 ر.س شهريًا شامل الضريبة»; on the page, the riyal sign per `references/localization/arabic-ui.md`). Show the annual saving only when it is real, the renewal date, and cancel-anytime terms at the point of purchase. Free trials state the charge date and amount before card entry.
- BNPL placement: show the instalment split on the product page and at checkout («أو 4 دفعات بقيمة …») with the provider's name. The instalments describe timing, not a discount (`references/language/copywriting.md`). BNPL providers are SAMA-licensed, and their own display rules apply (**verify**). SAMA's rules define BNPL as having no term cost to the consumer, and ~85% of Saudi financing is Sharia-compliant (Fitch; **secondary-only**). Don't write «قرض بدون فوائد» or "interest-free loan"; use the provider's approved wording, e.g. «قسّمها على 4 دفعات» (**inferred**).
- Charm prices (99, 149, 199) and round premium prices are both common. Shoppers wait for White Friday, National Day, Ramadan/Eid and official sales seasons; discount rules in `references/business/marketing.md`.
- Fixed, transparent pricing is the norm online; keep "make an offer" for used-goods marketplaces (cars, Haraj-style; Haraj culture: `references/business/consumer-apps.md`). Bargaining is a souq practice, not a mall, supermarket or pharmacy one (**secondary-only**; UX **inferred**).
- Policies where they apply: refund windows as live dates, renewal and cancellation terms at the point of purchase, what each tier excludes; enforce the same rules in the backend.
- Consumer terms (drafting checklist; **legal review required**): Arabic as the governing text («حُررت هذه الشروط باللغة العربية، وهي النص المعتمد»); Saudi law and a named competent court; a pre-payment summary the buyer confirms; withdrawal rights consistent with the E-Commerce Law; stated refund and complaint timelines with the right to approach the regulator kept; suspension only on listed grounds with written reasons; advance notice of changes, with reductions in rights not applied to packages already bought.

### B2B sales
- A senior decision-maker approves after procurement and technical teams evaluate. Plan for references, a pilot and the buyer's procurement timetable. Recaps and the written-proof threshold: `references/business/business-culture.md` Meetings and Contracts.
- Local agency and distribution agreements fall under the 1962 Commercial Agencies Law: the agent or distributor must be Saudi, and the agreement is registered with MoC. Courts read exclusivity broadly and termination narrowly against the principal. Amendments are a draft until gazetted (all **secondary-only**; `references/compliance/legal-system.md`). Get Saudi counsel on exclusivity and exit.
- Large buyers may seek extended payment terms; consider advances or milestone billing for projects. Apply ZATCA e-invoicing rules when the supplier and supply are in scope (`references/compliance/tax-einvoicing.md`).
- Proposals: Arabic and English with a prevailing-language clause; an executive summary first; concrete Vision 2030, local content and Saudization sections (programmes, KPIs, local jobs; `references/business/vision-2030.md`); answer RFPs in the buyer's template.

### Government (B2G) sales
- Public tenders run on Etimad (Ministry of Finance). Supplier registration is reported to need a CR plus valid Zakat/tax, GOSI, Nitaqat and Chamber certificates (**secondary-only**; Etimad's documented verification service only checks bank guarantees, for government entities); foreign-owned firms need MISA registration (and any activity-specific approval; `references/business/operations.md`).
- Procurement law is in transition. The new Government Tenders and Procurement Law (Royal Decree M/76, Cabinet Decision 199) was published in Umm al-Qura on 4 Sep 2026. Article 101 starts it 120 days after publication, in early January 2027 (**inferred** calculation; Art. 101 text **unverified**). Before that date the 2019 law applies; from it, the new law. Article 100 replaces the 2019 law; Cabinet Decision 199 preserves that law for procurement launched while it applied. Check the tender's launch date and transition rules.
- Expect a bid guarantee with the offer and a performance guarantee after award, as unconditional bank guarantees.
- Local content rules give price preference to national products and SMEs, enforce a mandatory list of national products, and may score the bidder's local content.
- Government entities generally can't contract foreign companies without a Saudi regional HQ (MISA's RHQ programme) unless the entity gets an Etimad exception before tendering (Etimad manual, Nov 2025; **verify** current rules). Platform access, tender participation and award eligibility are separate questions.
- PIF and giga-project companies buy through their own supplier portals and prequalification, not Etimad.
- Conduct: formal Arabic correspondence, no gifts to officials (anti-bribery law), questions only through the official inquiry channel. Model cash flow conservatively; payment timing varies by contract and entity.

### Buying centre and claims
- Classify B2C, B2B, B2G, hybrid or internal before design; name the end user, economic buyer, approvers (procurement, legal, security, IT), operator, payer and regulator dependency. The user is often not the buyer, and a public programme is not a reachable market.
- A government portal is discovery, not API rights, endorsement, tender readiness or a sales pipeline.
- Coverage claims need operational evidence. "Kingdom-wide", "all cities" and "same-day nationwide" need named service zones and exclusions; every SLA names its calendar (calendar days, Saudi business days or provider hours).
- Market-size claims record the metric, population, geography, date, method and source class. Prefer GASTAT and regulator data; Vision 2030 targets are policy context, not demand.

### Checklists

Launching an online store:
- [ ] CR or freelance licence, e-store registration, VAT registration if over the threshold.
- [ ] Arabic + English storefront, RTL, mobile-first.
- [ ] Footer: legal name, CR, VAT number, address, WhatsApp/phone, email.
- [ ] Arabic terms, return policy, privacy policy (`references/compliance/data-protection.md`), delivery times by region.
- [ ] VAT treatment and invoice obligations assessed for the seller and supply; consumer totals shown before payment, VAT-inclusive where applicable. Generate ZATCA e-invoices when in scope.
- [ ] mada, Apple Pay, cards, BNPL; COD optional.
- [ ] Phone + OTP login; National Address with map pin.
- [ ] Carrier or aggregator, returns pickup, fast refunds.
- [ ] Import conformity and SFDA where relevant.
- [ ] MoC discount permit before announcing any price reduction or promotional offer; licensed influencers only.

Preparing a government bid:
- [ ] Eligibility: Saudi entity, current Etimad registration, classification for construction; for foreign groups, RHQ status or the entity's approved exception for this tender.
- [ ] Confirm which procurement law and regulations apply.
- [ ] Note deadlines in Hijri and Gregorian: inquiries, site visit, submission.
- [ ] Local content: mandatory list, certificates, preference eligibility.
- [ ] Bid guarantee arranged; performance guarantee and cash flow planned.
- [ ] Arabic technical and financial envelopes in the required template; certificates valid.
- [ ] Submit on Etimad before the deadline; no direct contact with the evaluation committee.

B2B proposal outline (follow the buyer's RFP template when there is one):
1. خطاب التقديم: Cover letter (formal address, `references/language/dialects.md`)
2. الملخص التنفيذي: Executive summary
3. فهم الاحتياج ونطاق العمل: Needs and scope
4. الحل المقترح والمنهجية: Solution and methodology
5. الخبرات السابقة والمراجع: Experience and references (Saudi/GCC first)
6. فريق العمل: Team
7. المواءمة مع رؤية المملكة 2030: Vision 2030 alignment (specific programs, KPIs)
8. المحتوى المحلي والتوطين ونقل المعرفة: Local content, Saudization, knowledge transfer
9. الجدول الزمني ومراحل التسليم: Timeline and milestones
10. العرض المالي وشروط الدفع: Commercial offer and payment terms (SAR; VAT shown separately)
11. الشروط والأحكام: Terms (prevailing language, governing law)
12. الملاحق: Appendices (CR, VAT and other certificates, compliance matrix)

## Check before delivering
- [ ] The return policy states the statutory 7-day window; no "all sales final" wording.
- [ ] Shipping and COD fees show before the pay button.
- [ ] E-store registration is named as the Business Platform (business.sa), not "Maroof".
- [ ] Exact fees, penalties, guarantee percentages and commissions carry "**verify**".
- [ ] The procurement law applied is the one in force on the tender date.
- [ ] Foreign bidders get an assessment of entity, tender, current RHQ rule and any approved exception, not a blanket RHQ requirement.
- [ ] Proposals and contracts are bilingual with a prevailing-language clause; Vision 2030 alignment names programmes and KPIs.
- [ ] Every price reduction or promotional offer has an MoC permit before it is announced, shows original and sale price and the exact %, and uses a genuine "before" price.
- [ ] Imports are checked against SASO/SABER and SFDA; delivery promises are per region.
- [ ] Sales calendars, staffing and logistics cover Ramadan and Eid.
- [ ] BNPL copy says instalments, not "interest-free loans"; no Apple Pay share or BNPL demographic figures without a primary source.
- [ ] Complaint handling resolves within a day and keeps customers' names and details out of public replies.

## Sources

Citations: `references/citations/business/sales-ecommerce.md`. Open only to verify or cite a claim.
