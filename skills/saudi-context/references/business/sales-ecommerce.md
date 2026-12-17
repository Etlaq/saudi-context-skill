# Sales & E-Commerce

Use this guide to plan checkout, delivery, returns and customer service for online stores, retail and F&B. For B2B and government (B2G) sales, see [B2B and B2G sales](b2b-b2g-sales.md).

## Defaults

1. Start with Arabic on mobile. Offer the storefront, checkout, terms and invoices in Arabic with English alongside.
2. **Show VAT-inclusive prices and the full total before payment,** including shipping and any COD fee, above the pay button.
3. Offer the local payment stack: mada, Apple Pay, cards, and BNPL (e.g. Tabby, Tamara). Cash on delivery is optional and secondary.
4. Write a clear return/exchange policy meeting the statutory consumer right. Publish regional delivery times and honour them.
5. Assume registration is needed: CR (or freelance licence), e-store registration on the SCBC’s e-commerce authentication service (scbc.gov.sa), and a VAT number over the threshold. Ask entity type before writing compliance text.
6. Support customers on WhatsApp with a fast human option; send order updates in Arabic by SMS or WhatsApp.

## Decision guide

| Situation | Default approach | What to ask |
|---|---|---|
| Own online store | Use checklist below; local SaaS (Salla, Zid) for speed, or Shopify/custom for control | Does the seller operate through a Saudi entity or sell from abroad? |
| Marketplace (Noon, Amazon.sa) | Focus on Arabic listings, pricing and fulfilment | Do you also want a brand store? |
| Imported physical goods | Check SASO/SABER conformity and SFDA scope (food, cosmetics, health) before launch | Which product category applies? |
| Retail / F&B | Plan for evening peaks, Ramadan hours, delivery apps, and franchise rules | Franchisor, franchisee, or owner-operated? |
| Sales copy, offers | Use `references/language/copywriting.md`; discounts need a licence (`references/business/marketing-channels-and-compliance.md`) | When is the sale? Is the licence in place? |

Register: warm neutral Saudi spoken Arabic for storefront copy; formal MSA for terms and policies (`references/language/dialects.md`).

## Core knowledge

### Online store rules (**verify** current text)
- As of 14 Dec 2026 the E-Commerce Law applies to stores serving consumers in KSA, including foreign sellers. Before updating a policy check [consumer rights](../compliance/consumer-rights.md) and the [Consumer Protection Law transition](../compliance/compliance-laws-map.md#legislative-status).
- Required disclosures: identity and contact details, CR, product details, full price with taxes/fees, payment/delivery terms, warranty.
- Consumer rights: **7-day withdrawal window from receipt for unused goods** (**verify**), subject to the exceptions in Art. 13 and Implementing Regulation Art. 11. The perishable-goods exception covers goods liable to deteriorate within seven days, unless the parties agree otherwise. Defect remedies are separate.
- Late delivery (Art. 14): unless parties agreed another period, the customer can rescind and recover what they paid plus delay costs when delivery runs >15 days from contracting (no agreed date) or >15 days past the agreed date. Force majeure excepted; seller must notify expected delays. Arabic controls; English reads "agree to extend" where Arabic says "another period" (**verify**).
- Complaints reach MoC fast: «بلاغ تجاري» and 1900 handled ~210,900 reports in Q3 2026 (~36 hours avg; online stores largest at ~101,700) (**secondary-only**). Resolve delivery/refund issues within a day (**inferred**).
- Publish terms, returns and privacy in Arabic. Have counsel confirm governing-language clauses and translation rules.

### Payments and checkout
- Cards/wallets dominate; mada (debit) is essential, usually via Apple Pay. stc pay is now STC Bank (a bank, not a wallet): check PSP support (**verify**). BNPL is mainstream for mid/high-ticket items; show instalments on product pages.
- Electronic payments were 85% of retail payments in 2025 (SAMA, **verify**); 94% of in-store card transactions were contactless (Apr 2025) and mada e-commerce reached SAR 325bn in 2025, +65% (both **secondary-only**). Apple Pay share omitted (vendor figures conflict).
- COD declined but helps low-trust buyers; show any fee up front and confirm COD orders on WhatsApp.
- Checkout norms: phone + SMS OTP login, National Address or short address with map pin (`references/localization/forms-and-fields.md`), Arabic RTL, mobile layout.
- Gateways: Moyasar, Tap, HyperPay, PayTabs, Checkout.com support mada and Apple Pay on mada; check merchant-of-record options and non-CR onboarding. Confirm a foreign PSP serves Saudi-registered businesses before designing around it (**verify**). Docs: `references/localization/developer-resources.md`.
- Labels: «بطاقة مدى أو ائتمانية»، «ادفع بـ Apple Pay»، «البطاقة المنتهية بـ 1234». Show VAT-inclusive totals with VAT: «منها 112.50 ضريبة».
- Refunds: original payment method by default; credit only when accepted separately. Make refunds idempotent and issue a credit note against the original invoice (`references/compliance/tax-einvoicing.md`).
- Marketplaces: map each supply and fee separately. Check agency terms and deemed-supplier rules (VAT Regulations Art. 47, **verify**). Record each seller's ZATCA wave and VAT status at sale time.

### Payment states
- Keep states distinct: created, pending, authorized, captured, failed, cancelled, expired, refunded, disputed, settled. Fulfil only after backend confirms payment with the provider; redirects, `status=paid` params or client screens do not count.
- Name the merchant of record, payer, payee, funds holder, PSP, refund/chargeback owner and settlement account before integrating. Using a licensed PSP differs from acting as a payment facilitator, wallet issuer or BNPL lender (SAMA-regulated).

### Logistics and imports
- Set delivery promises from carrier coverage and measured fulfilment times; publish by region; use free-shipping thresholds only when economics support it.
- Cross-border buying: 55.4% of online shoppers (share of shoppers, not spend) bought from international sites vs 95.3% from local ones (CST *Saudi Internet 2025*, **verify**). Compete on delivery time, Arabic support and local returns (**inferred**). State customs de minimis only with a current ZATCA source.
- Offer carrier pickup for returns and refund quickly; slow refunds become complaints.
- Imports: ZATCA customs clearance (VAT applies even on small consignments), SABER conformity certificates for most consumer goods, SFDA registration for food, cosmetics, supplements and medical goods.

### Retail and F&B
- Malls are family social destinations; traffic peaks evenings/weekends, running late after iftar in Ramadan. Cenomi Q1 2026 footfall +2.5% like-for-like (**verify**) while delivery grows double digits: malls win on F&B, entertainment and events (**inferred**).
- Shops may stay open during prayer under a 2021 chambers circular (**secondary-only**, not law; `references/core/prayer-and-ramadan.md`), but many pause briefly. Plan staffing around prayer times.
- Delivery apps (HungerStation, Jahez, Keeta) take substantial commissions; price per channel and encourage direct ordering. Delivery orders hit 124m in Q4 2025 (+60% YoY, TGA); Keeta took ~10% share within months of Sep 2024 launch. Peaks: evenings and Ramadan taraweeh–suhoor (all **secondary-only**).
- Franchising requires a pre-signing disclosure document and MoC registration. Master franchises to Saudi family groups are common.
- Regional assortment: shoppers moving between regions (Makkah/Jeddah or Eastern Province to Riyadh) expect home brands and pack sizes; stock region-specific SKUs where mixed, track out-of-stocks by city, offer named substitutes, and route repeated requests to range owners ([Mukhtalif, Batroli podcast clip, 24 Oct 2026](https://x.com/MukhtalifCareer/status/2114001786206114284); practice **inferred**).

- Substitution (**inferred**): confirm branch stock, brand, pack size and dietary constraints. For example, replacing 200 g at SAR 4 with 150 g at SAR 4 raises the unit price from SAR 20/kg to SAR 26.67/kg. Show the change and get approval. Offer removal and a refund if charged.

### Customer experience and pricing
- Fast WhatsApp replies, named human, polite address, Ramadan night cover, proactive delay notices. Publish Ramadan hours in Riyadh time: «ساعات الرد في رمضان من 21:00 إلى 01:00 بتوقيت الرياض.»
- Ramadan/Eid (`references/core/prayer-and-ramadan.md`): billing/subscriptions unchanged; purchase and delivery windows stated separately in Riyadh time; accepted orders survive a moon-date correction; overnight slots dated by start.
- Reviews (Google Maps, marketplaces, X): fake reviews and undisclosed paid endorsements carry legal risk. No representative channel/response-time breakdown found. Show reviewers as first name + initial or anonymous; never name a customer publicly (**inferred**). Unlawful negative reviews: `references/business/business-culture.md`.
- State warranty terms on product pages; customers expect locally honoured warranties.
- B2B price lists/SaaS pages for business buyers may show ex-VAT if labelled «غير شامل ضريبة القيمة المضافة» with VAT added before payment; consumer prices always include VAT (**product default**; **verify** with MoC for mixed audiences).
- Subscriptions: monthly price VAT-inclusive with period («49 ر.س شهريًا شامل الضريبة»; riyal sign per `references/localization/arabic-ui.md`), real annual savings only, renewal date, cancel-anytime terms at checkout. Free trials state charge date and amount before card entry.
- BNPL placement: show instalment split on product page and checkout («أو 4 دفعات بقيمة …») with provider name. Instalments describe timing, not a discount (`references/language/copywriting.md`). BNPL providers are SAMA-licensed; their display rules apply (**verify**). SAMA defines BNPL as zero term cost to consumers; ~85% of Saudi financing is Sharia-compliant (Fitch; **secondary-only**). Never write «قرض بدون فوائد» or "interest-free loan"; use provider wording like «قسّمها على 4 دفعات» (**inferred**).
- Charm prices (99, 149, 199) and round premium prices are both common. Shoppers wait for White Friday, National Day, Ramadan/Eid and sales seasons; discount rules in `references/business/marketing-channels-and-compliance.md`.
- Fixed transparent pricing online; keep "make an offer" for used goods (Haraj culture: `references/business/consumer-apps.md`). Bargaining is a souq practice, not mall/supermarket/pharmacy (**secondary-only**; UX **inferred**).
- Policies: refund windows as live dates, renewal/cancellation at checkout, tier exclusions; enforce in backend.
- Consumer terms checklist (**legal review required**): Arabic governing text («حُررت هذه الشروط باللغة العربية، وهي النص المعتمد»); Saudi law and named court; pre-payment summary confirmed by buyer; E-Commerce Law withdrawal rights; stated refund/complaint timelines keeping regulator rights; suspension only on listed grounds with written reasons; advance notice of changes without reducing rights on bought packages.

### Online store checklist
- [ ] CR or freelance licence, e-store registration (`scbc.gov.sa`) and VAT registration if over threshold.
- [ ] Arabic + English RTL mobile-first storefront with footer showing legal name, CR, VAT number, address, WhatsApp/phone and email.
- [ ] Arabic terms, return policy, privacy policy (`references/compliance/data-protection.md`), regional delivery times, carrier/returns pickup and fast refunds.
- [ ] VAT-inclusive consumer totals shown before payment; ZATCA e-invoices generated when in scope.
- [ ] Phone + OTP login, National Address with map pin, and mada, Apple Pay, cards and BNPL (COD optional).
- [ ] Import conformity (SASO/SABER) and SFDA cleared where relevant; MoC discount permit and licensed influencers before promotions.

## Sources

[Sources for this guide](../citations/business/sales-ecommerce.md)
