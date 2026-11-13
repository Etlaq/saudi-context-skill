# Sector playbook: Real estate

Listings, brokerage, leasing, off-plan sales and non-Saudi ownership are regulated by the Real Estate General Authority (REGA, الهيئة العامة للعقار).

## Defaults

- Broker listings need the REGA advertisement licence before publication (ترخيص إعلان عقاري), issued under the applicable marketing-rights contract. Confirm the direct-owner route with REGA.
- Brokering, marketing and advertising property for others needs a FAL licence (رخصة فال) from REGA (Real Estate Brokerage Law, Art. 4). Property management, facilities management and auctions are for licensed establishments only.
- Every ad shows the broker's name and licence number (Law Art. 10(7)) and the ad licence number. Link to REGA's public ad-licence inquiry; do not claim "verified".
- Leases go through Ejar (إيجار) on the unified lease contract; new residential rent is paid through Ejar's digital channels (below).
- Off-plan sales need a Wafi (وافي) licence with a project escrow account.
- Property RETT and VAT: `references/compliance/tax-einvoicing.md` (RETT 5%, **verify**). Keep RETT, VAT on commercial rent and the non-Saudi ownership fee distinct.
- Addresses use the SPL National Address (`references/localization/fields/contact-and-address.md`); deed, Ejar, FAL and ad-licence numbers follow `references/localization/fields/sector-records.md` (trimmed strings, formats not published).
- Ad copy follows `references/business/marketing.md` (regulatory map) and `references/language/copywriting.md`; no guaranteed-return or "certain profit" wording.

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

Ask for advertiser type (broker, developer or owner), location (Riyadh rent freeze; Makkah/Madinah ownership limits) and buyer type (Saudi, resident expat, non-resident or company).

## Core knowledge

### REGA and FAL
- REGA covers brokerage, Ejar, Wafi and non-Saudi ownership. Help line 199011.
- FAL activities: brokerage and marketing, advertising, consultations and analyses (individuals or establishments); property management, facilities management, auctions (establishments only). Individuals: 18+, no disqualifying record, and REGA's qualification programme for each activity. REGA states licence fees apply except for marketing and advertising licences (amounts **verify**).
- Licences last one year, extendable to five years total; renew within 60 days before expiry (Implementing Regulations Art. 7–8; **verify**).
- Brokers use REGA-approved contract templates, deposit the brokerage contract on the platform, and close it within five business days of the deal (Regs Art. 15, 18; **verify**).
- Commission: 2.5% of the price on a sale, 2.5% of the first year's rent on a lease, unless agreed otherwise in writing; paid by the party that contracted the broker (Law Art. 14; **verify**).
- Penalties are tiered by city class (A: Riyadh, Jeddah, Makkah and other major cities; B; C): e.g. unlicensed practice SAR 5,000 / 10,000 / 20,000 for first to third offence in class A; misleading property information SAR 10,000–40,000 in class A; doubled for repeats within three years (Regs Appendix 1; **verify**).

### Advertising and platforms
- Each ad needs a licence after a valid marketing-rights brokerage contract, except under Article 9 below. Applications cite the title-deed number. Status: active, expired or cancelled, searchable by licence number, brokerage-contract number or deed (REGA service, May 2024).
- The Real Estate Marketing and Advertising Regulations took effect on publication in Umm al-Qura, 1 May 2026 (Art. 12; **verify**). Scope: social media, broadcast, billboards and events. Ads show property details, rights and disputes, advertiser and licence details, or the ad-licence number with a QR code linking to the required data (Arts. 3, 5). Remove them when their purpose ends or the licence expires (Art. 6). Licensed e-platforms must link to REGA, use Nafath for advertiser accounts, host the server in KSA, block unlicensed ads, offer complaints handling, answer REGA data requests within two working days, and give at least 10 working days' notice before closing or changing the operating model (Art. 8). Article 9 waives a separate ad licence when another regime licenses whole-project marketing; check off-plan projects and auctions.
- Fines for unlicensed ads up to SAR 200,000 appear only in a vendor guide (**secondary-only**).

### Ejar and leasing
- Ejar is REGA's leasing platform; the unified lease contract has mandatory clauses (Cabinet Resolution 405, 1437 AH). Contracts are documented through a licensed broker.
- Either party may register an unregistered lease; the other has 60 days to object, after which the data stands (**verify**).
- Since 15 Jan 2024, rent on new residential contracts is paid only via Ejar's digital channels (mada, SADAD biller 153); payments outside them don't count as proof. Commercial leases are excluded (**verify**).
- All cities: leases renew automatically unless either party gives at least 60 days' notice before expiry (**verify**).
- Riyadh rent freeze: no increase in total rent on existing or new residential and commercial leases inside Riyadh's urban boundary for five years from 25 Sep 2025. Vacant previously-leased units keep the last Ejar rent. Landlords may refuse renewal only for non-payment, certified structural danger, own or first-degree-relative use, or REGA-board cases. The fine is up to 12 months' rent. REGA's board may extend it to other cities with CEDA approval (**verify** current scope).

### Wafi (off-plan)
- Wafi licenses off-plan sale and lease and registers developers. First a marketing licence (with or without taking reservations; valid up to 180 days, **verify**), then a sale licence (sale agreement with handover dates, escrow agreement with a Saudi-licensed bank, construction start within six months; **verify**).
- Reservations are capped at 5% of each unit's value and go into the project escrow account (**verify**).

### Non-Saudi ownership
- The Law of Real Estate Ownership by Non-Saudis entered into force on 22 Jan 2026 (REGA). Non-Saudi individuals (resident or not), companies and entities may own within zones set by Council of Ministers decision. Applications run on REGA's Saudi Properties portal (عقارات السعودية): residents with their Iqama; non-residents after a digital identity from a Saudi mission; foreign entities after MISA registration and a 700 unified number.
- Makkah and Madinah: REGA says ownership is limited to Saudi companies and Muslim individuals; summaries of the Implementing Regulations differ on non-Saudi-owned companies (**verify** against the text).
- Listed companies and funds: CMA controls (Jan 2026) limit Makkah and Madinah property to headquarters use unless no foreign strategic investor holds shares and non-Saudi ownership stays at or below 49% (**secondary-only**; `references/sectors/capital-markets.md`).
- Riyadh and Jeddah: only inside published zones (approved June 2026, **secondary-only**). Riyadh zones include Qiddiya, New Murabba, Sports Boulevard, Diriyah Gate, King Salman Park, Sedra, KAFD, King Salman International Airport and the transit-oriented development site; Jeddah covers Downtown Jeddah and development zones 1–55. Check the plot on REGA's map before quoting.
- Implementing Regulations (**secondary-only**, Deloitte; approved 23 Jun 2026, published 3 Jul 2026; all **verify**): the law sets a 5% ceiling on the ownership fee, and the applied rate is 2% on disposals in Riyadh, Makkah, Madinah and Jeddah governorate and 0% elsewhere. A resident individual may own one residential property for personal use outside Makkah and Madinah. Penalties reach 5% of the right's value, capped at SAR 10m.

### Sakani housing support
- Sakani offers ready-market housing, off-plan units, self-build and residential land, subject to supply and eligibility (**verify**). Non-refundable SAR 100,000 or 150,000 support depends on its matrix; not every citizen receives a grant.
- The current implementing regulation sets a minimum age of 20 for husbands or fathers, with different conditions for other eligible family representatives (**verify**). Check Saudi nationality, residence, suitable-home ownership and prior support on Sakani; discard the older “married Saudi aged 25+” shortcut.
- No universal Sakani deadline was established. Project or land-booking windows do not close the programme. Check the live product and eligibility result.

## Check before delivering

- [ ] Every listing shows the ad-licence number and broker name/FAL number (or the QR); unlicensed listings are blocked, not just flagged.
- [ ] Leases route to Ejar, with residential rent paid through Ejar channels; Riyadh rent logic honours the freeze.
- [ ] Off-plan copy names the Wafi licence; reservations ≤ 5% and into escrow.
- [ ] Non-Saudi buyer flows check zone, city (Makkah/Madinah) and buyer type, and point to Saudi Properties.
- [ ] RETT, VAT and the ownership fee are separate and routed to `references/compliance/tax-einvoicing.md`; every fee, fine and date carries **verify**.
- [ ] Deed, Ejar, FAL and ad-licence fields stay free-text per `references/localization/fields/sector-records.md`.

## Sources

Citations: `references/citations/sectors/real-estate.md`. Open only to verify or cite a claim.
