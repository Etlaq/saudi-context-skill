# Sector playbook: Real estate

Listings, brokerage, leasing, off-plan sales and non-Saudi ownership in KSA. The regulator is the Real Estate General Authority (REGA, الهيئة العامة للعقار). Linked references cover shared tax, identity and advertising questions.

## Defaults

- **Confirm the REGA advertisement-licence requirement before publishing each property ad.** For broker listings, require the advertisement licence (ترخيص إعلان عقاري), issued under the applicable marketing-rights contract. Confirm the direct-owner route with REGA.
- **Brokerage is a licensed activity.** Brokering, marketing and advertising property for others needs a **FAL** licence (رخصة فال) from REGA (Real Estate Brokerage Law, Art. 4). Property management, facilities management and auctions are for licensed establishments only.
- **Show the licence on the ad:** the broker's name and licence number on every ad (Law Art. 10(7)), plus the ad licence number. Ad-licence status is publicly checkable on REGA's inquiry service; link to it rather than claiming "verified".
- **Leases go through Ejar** (إيجار) on the unified lease contract; new residential rent is paid through Ejar's digital channels (below).
- **Off-plan units are sold only under a Wafi (وافي) licence** with a project escrow account.
- **Taxes:** RETT and VAT on property are owned by `../compliance/tax-einvoicing.md` (RETT 5%, **verify**). Keep RETT, VAT on commercial rent and the non-Saudi ownership fee distinct.
- **Addresses** use the SPL National Address (`../localization/fields/contact-and-address.md`); deed, Ejar, FAL and ad-licence numbers follow `../localization/fields/sector-records.md` (trimmed strings, formats not published).
- **Ad copy** follows `../business/marketing.md` (regulatory map) and `../language/copywriting.md`; no guaranteed-return or "certain profit" wording.

## Decision guide

| Situation | Do |
|---|---|
| Portal, app or social account showing listings | Require a FAL number and ad-licence number per listing; build the licence check and takedown flow (Core knowledge, ad rules) |
| Owner wants to advertise their own unit directly | The ad-licence rules are written for brokers and establishments; ask the user to confirm the owner route with REGA (**unverified**) |
| Rental product (listing, payment, tenant app) | Route contracts to Ejar; never present an off-platform lease as registered; Riyadh rent rules apply inside Riyadh's urban boundary |
| Developer selling before completion | Wafi marketing licence (with or without reservations), then sale licence; reservation and escrow rules below |
| Buyer is not Saudi | Apply the non-Saudi ownership law (below); Makkah and Madinah differ; zones for Riyadh and Jeddah come from the official map |
| Saudi first-time buyer, subsidised housing | Sakani (MOMAH and REDF); eligibility is for Saudi citizens; send users to sakani.sa rather than restating criteria |
| Holding vacant land or buildings | White Land and Vacant Real Estate Tax (MOMAH); flag it, don't compute it (**secondary-only** details) |

**Ask the user when:** the advertiser is a broker, developer or owner; the property is in Riyadh (rent freeze) or Makkah/Madinah (ownership limits); the buyer is Saudi, a resident expat, a non-resident or a company.

## Core knowledge

### REGA and FAL
- REGA regulates and licenses the real-estate sector (brokerage, Ejar, Wafi, non-Saudi ownership). Help line 199011.
- **FAL** activities: brokerage and marketing, advertising, consultations and analyses (individuals or establishments); property management, facilities management, auctions (establishments only). Individuals: 18+, no disqualifying record, and REGA's qualification programme for each activity. REGA states licence fees apply except for marketing and advertising licences (amounts **verify**).
- Licence validity one year, extendable to five years in total; renew within 60 days before expiry (Implementing Regulations Art. 7–8; **verify**).
- Brokers use REGA-approved contract templates, deposit the brokerage contract on the platform, and close it within five business days of the deal (Regs Art. 15, 18; **verify**).
- **Commission:** 2.5% of the price on a sale, 2.5% of the first year's rent on a lease, unless agreed otherwise in writing; paid by the party that contracted the broker (Law Art. 14; **verify**).
- Penalties are tiered by city class (A: Riyadh, Jeddah, Makkah and other major cities; B; C): e.g. unlicensed practice SAR 5,000 / 10,000 / 20,000 for first to third offence in class A; misleading property information SAR 10,000–40,000 in class A; doubled for repeats within three years (Regs Appendix 1; **verify**).

### Advertising and platforms
- One ad licence per ad, after a valid brokerage contract that grants marketing rights; applications cite the title-deed number. Status: active, expired or cancelled, searchable by licence number, brokerage-contract number or deed (REGA service, May 2024).
- **New Real Estate Marketing and Advertising Regulations**, approved by REGA's board (reported May 2026), effective on publication in Umm al-Qura (date **unverified**). As reported (**secondary-only**): ads carry the property description, condition, location, rights and disputes, advertiser name, ad-licence number and expiry, and broker licence number, or a QR code linking to them; ads come down when the deal closes or the licence expires; rules cover social media, broadcast, billboards and events; e-platforms must link technically to REGA, host servers in the Kingdom, verify advertisers via Nafath, block unlicensed ads, offer a complaints page, answer REGA data requests within two working days, and give 10 working days' notice before closing. Treat these as reported requirements for planning. Confirm the gazetted text, scope and commencement before implementing them as mandatory launch gates.
- Fines for unlicensed ads up to SAR 200,000 appear only in a vendor guide (**secondary-only**).

### Ejar and leasing
- Ejar is REGA's leasing platform; the unified lease contract has mandatory clauses (Cabinet Resolution 405, 1437 AH). Contracts are documented through a licensed broker.
- Either party may register an unregistered lease; the other has **60 days** to object, after which the data stands (**verify**).
- Since **15 Jan 2024**, rent on new residential contracts is paid only via Ejar's digital channels (mada, SADAD biller 153); payments outside them don't count as proof. Commercial leases are excluded (**verify**).
- **Automatic renewal (all cities):** leases renew unless either party gives notice at least 60 days before expiry (**verify**).
- **Riyadh rent freeze:** no increase in total rent on existing or new residential and commercial leases inside Riyadh's urban boundary for five years from **25 Sep 2025**; vacant previously-leased units keep the last Ejar rent; landlord may refuse renewal only for non-payment, certified structural danger, own or first-degree-relative use, or REGA-board cases. Fine up to 12 months' rent. REGA's board may extend it to other cities with CEDA approval (**verify** current scope).

### Wafi (off-plan)
- Wafi licenses off-plan sale and lease and registers developers. **Marketing licence** (with or without taking reservations; valid up to 180 days, **verify**) then **sale licence** (sale agreement with handover dates, escrow agreement with a Saudi-licensed bank, construction start within six months; **verify**).
- Reservations are capped at **5%** of each unit's value and go into the project escrow account (**verify**).

### Non-Saudi ownership
- The **Law of Real Estate Ownership by Non-Saudis** entered into force **22 Jan 2026** (REGA). Non-Saudi individuals (resident or not), companies and entities may own within zones set by Council of Ministers decision. Applications run on REGA's **Saudi Properties** portal (عقارات السعودية): residents with their Iqama; non-residents after a digital identity from a Saudi mission; foreign entities after MISA registration and a 700 unified number.
- **Makkah and Madinah:** REGA says ownership is limited to Saudi companies and Muslim individuals; summaries of the Implementing Regulations differ on non-Saudi-owned companies (**verify** against the text).
- Listed companies and funds: CMA controls (Jan 2026) limit Makkah and Madinah property to headquarters use unless no foreign strategic investor holds shares and non-Saudi ownership stays at or below 49% (**secondary-only**; `capital-markets.md`).
- **Riyadh and Jeddah:** only inside published zones; REGA promised the zones document in Q1 2026. The zones map is on the portal but could not be read here (**unverified**).
- **Implementing Regulations** (secondary-only, Deloitte; approved 23 Jun 2026, published 3 Jul 2026): ownership fee ceiling 5% under the law, applied rate 2% on disposals in Riyadh, Makkah, Madinah and Jeddah governorate, 0% elsewhere; a resident individual may own one residential property for personal use outside Makkah and Madinah; penalties up to 5% of the right's value (cap SAR 10m). All **verify**.

## Check before delivering

- [ ] Every listing shows the ad-licence number and broker name/FAL number (or the QR); unlicensed listings are blocked, not just flagged.
- [ ] Leases route to Ejar; residential rent payments go through Ejar channels; Riyadh rent logic honours the freeze.
- [ ] Off-plan copy names the Wafi licence; reservations ≤ 5% and into escrow.
- [ ] Non-Saudi buyer flows check zone, city (Makkah/Madinah) and buyer type, and point to Saudi Properties.
- [ ] RETT, VAT and the ownership fee are separate and routed to `../compliance/tax-einvoicing.md`; every fee, fine and date carries **verify**.
- [ ] Deed, Ejar, FAL and ad-licence fields stay free-text per `../localization/fields/sector-records.md`.

## Sources

Verify on REGA (rega.gov.sa, laws and decisions; FAL, Ejar, Wafi platforms), the Saudi Properties portal, Umm al-Qura and MOMAH. Legal or investment decisions need a licensed Saudi adviser.

- REGA, Real Estate Brokerage Law: https://rega.gov.sa/en/laws-and-decisions/regulations-and-by-laws/rules/real-estate-brokerage-law/
- REGA, Implementing Regulations of the Brokerage Law: https://rega.gov.sa/en/rules-regulations-and-guidelines/regulations/implementing-regulations-of-real-estate-brokerage-law/
- REGA, FAL: https://rega.gov.sa/en/rega-services/platforms/fal-real-estate-brokerage/ ; ad-licence inquiry: https://rega.gov.sa/en/media-center/news/rega-launches-real-estate-advertisement-license-inquiry-service/
- REGA, Ejar: https://rega.gov.sa/en/rega-services/platforms/ejar/ ; digital rent payment: https://rega.gov.sa/en/media-center/news/restricting-rent-payment-for-residential-contracts-through-digital-channels-starting-15-january/
- REGA, Riyadh landlord-tenant provisions (Sep 2025): https://rega.gov.sa/en/media-center/news-announcements/in-line-with-hrh-crown-prince-s-directive-to-take-several-measures-to-achieve-balance-in-the-real-estate-sector-in-riyadh-approval-has-been-issued-for-regulatory-provisions-aimed-at-regulating-the-relationship-between-landlords-and-tenants/
- REGA, Wafi: https://rega.gov.sa/en/rega-services/platforms/wafi-off-plan-sales-and-lease/
- REGA, non-Saudi ownership in force: https://rega.gov.sa/en/media-center/news-announcements/rega-non-saudi-property-ownership-system-enters-into-force-as-of-today/ ; overview: https://rega.gov.sa/en/rega-services/platforms/non-saudi-real-estate-ownership-in-saudi-arabia/ ; zones (JS app, not readable): https://saudiproperties.rega.gov.sa/zones?lang=en
- MOMAH, Sakani: https://momah.gov.sa/en/initiatives/sakani
- Secondary-only: Deloitte on the non-Saudi ownership Implementing Regulations: https://www.deloitte.com/middle-east/en/services/tax/perspectives/implementing-regulations-to-the-non-saudi-real-estate-ownership-law.html ; Argaam on entry into force: https://www.argaam.com/en/article/articledetail/id/1874675 ; Amlak (amlak.net.sa) on the Marketing and Advertising Regulations: https://amlak.net.sa/en/104447/ ; White Land Tax 2025 amendments (law-firm summaries, not fetched in full).
