# Sector: Transport and logistics (KSA)

Delivery apps, last-mile fleets, couriers and the drivers who work for them: which licence, which rules. Delivery promises, checkout and return logistics: `../business/sales-ecommerce.md`. Delivery and courier apps by name: `../business/consumer-apps.md`. A restaurant's delivery channel: `food-and-beverage.md`. National Address and short-address fields: `../localization/fields/contact-and-address.md`. Plates: `../localization/license-plates.md`. Summer midday work ban and HR for drivers: `../business/operations.md`. Heat and cold chain: `../core/country-primer.md`. Customs and VAT: `../compliance/tax-einvoicing.md`.

How current is this: the Transport General Authority (TGA, الهيئة العامة للنقل) as the licensing body for order delivery is stable. Licence conditions, driver rules and their regional rollout change by decision, often in phases; re-check them for each deliverable. The TGA regulation PDF is scanned; its licensing provisions were checked visually on 25 Oct 2026. Unconfirmed commencement and rollout details keep their weak labels.

## Defaults

- **Order delivery is a TGA-licensed activity.** TGA's implementing regulation for order delivery (اللائحة التنفيذية لنشاط توصيل الطلبات) prohibits operating without its licence (verify on the current regulation). A CR, an app-store listing or a contract with a restaurant does not replace it.
- Treat driver rules as phased and regional. Check which rules apply in the target city on the launch date, not the date they were announced.
- Don't model non-Saudi drivers as freelancers on the platform. A January 2024 TGA announcement reportedly moved non-Saudi delivery drivers to working through light-transport companies (شركات النقل الخفيف) in phases (**secondary-only**); Saudis have a separate freelance route (**unverified** details, below).
- Promise delivery windows by region and season, from measured times (`../business/sales-ecommerce.md`). Plan summer midday work around the ban in `../business/operations.md`.
- Integrate the National Address (SPL) only through its documented API; otherwise collect components (`../localization/fields/contact-and-address.md`).

## Decision guide

| Product or role | Route | Ask |
|---|---|---|
| Delivery app or platform (food, grocery, parcels) | TGA order-delivery licence under the implementing regulation | Is the licence issued, or only a restricted interim licence? |
| Merchant or restaurant using a licensed app | The app holds the TGA licence; the merchant checks its carrier is licensed (inferred) | Does the merchant run any own fleet? |
| Merchant's own delivery fleet | TGA route to be checked; whether own-fleet delivery needs the same licence is **unverified** | How many vehicles and drivers? Saudi or non-Saudi drivers? |
| Non-Saudi drivers | Employed through a licensed light-transport company per the 2024 announcement (**unverified** current stage per region) | Which company employs them? Which region? |
| Saudi freelance drivers | Separate freelance route (**unverified** registration steps) | Is the driver registered on the route TGA accepts? |
| Parcel courier, postal or freight | Licensing body and route not verified in this review (**unverified**) | Does the service carry parcels, mail or freight? |

**Ask the user when** the business runs its own drivers or mixes Saudi freelancers with company-employed drivers. That decides licences, contracts and Saudization.

## Core knowledge

### TGA order-delivery licence
- The implementing regulation prohibits the activity without a TGA licence («يُحظر ممارسة النشاط دون الحصول على الترخيص»; verify).
- Article 3(2) requires a valid CR including order delivery, a trademark registration certificate for the technical system, and other organisational and technical conditions. Article 3(4) sets a 3-year licence term (**verify**; TGA board decision dated 24 Aug 2025, PDF p. 6).
- Article 3(3) provides a restricted licence for 60 days after the CR condition is met, to complete the remaining conditions. It expressly prohibits operating under that restricted licence and cancels it when the period ends (**verify**; PDF p. 6). Don't launch on it.
- The regulation's final commencement date was not certified from the gazette (unverified).

### Drivers
- TGA announced six regulatory decisions for the delivery sector in January 2024 (SPA headline confirmed). The reported content: non-Saudi drivers to work through light-transport companies, driver uniforms, face verification and motorcycle controls, phased over about 14 months. The SPA page did not show the decisions' text in this review, so the content is **secondary-only**.
- Whether each region completed the rollout by 2026 is **unverified**. Ask the client or TGA before building rules on it.
- Build driver onboarding so identity checks, uniform and vehicle type are configurable per region and date (inferred).

### Terms for copy and contracts

| Arabic | Use for |
|---|---|
| نشاط توصيل الطلبات | Order-delivery activity (TGA's term) |
| تطبيق توصيل، منصة توصيل | Delivery app or platform |
| مندوب توصيل | Delivery driver or courier (common usage, **general knowledge**) |
| شركة نقل خفيف | Light-transport company employing drivers |
| العنوان الوطني، العنوان المختصر | National Address, short address (SPL) |

### Operations that touch other files
- Peaks: evenings, weekends and Ramadan nights; Ramadan and Eid order windows in Riyadh time (`../business/sales-ecommerce.md`, `../core/calendar-time.md`).
- Cash on delivery: shown with any fee up front and confirmed by WhatsApp (`../business/sales-ecommerce.md`).
- Drivers' employment, GOSI, Saudization and heat rules: `../business/operations.md`.
- Market data (delivery-order volumes, app share): `../business/sales-ecommerce.md` and `../business/consumer-apps.md`; don't repeat figures here.

### Common mistakes
- Launching a delivery app on a CR alone, or on a restricted interim licence.
- Onboarding non-Saudi drivers as independent freelancers.
- Copying another region's driver rules or a 2024 announcement as the current national rule.
- Promising same-hour delivery at summer midday, or running outdoor shifts against the ban (`../business/operations.md`).
- Free-text addresses with no short address or map pin.

## Check before delivering

- [ ] The operator's TGA licence is named and current; no launch on an interim licence.
- [ ] Driver model states Saudi freelance versus company-employed non-Saudi drivers, with the region's current stage checked.
- [ ] Driver-rule details (uniform, face verification, vehicle type) are settings with a source and date, not hard-coded.
- [ ] Delivery windows are measured per region and adjusted for summer and Ramadan.
- [ ] No integration with TGA, SPL or a carrier is claimed unless it is live (`../core/sources.md`).
- [ ] Address capture follows `../localization/fields/contact-and-address.md`.
- [ ] Licence term and interim-licence restrictions carry **verify**; own-fleet and courier licensing remain **unverified** in the deliverable.

## Sources

Verify on tga.gov.sa (regulations, licences) and spa.gov.sa (announcements). Ask TGA or a licensed adviser about commencement, transition rules and any route not confirmed here.

- TGA, implementing regulation for order delivery, board decision dated 24 Aug 2025 (scanned PDF, visually checked 25 Oct 2026; Art. 3 on p. 6 confirms the licensing conditions, 60-day restricted licence and 3-year term): https://www.tga.gov.sa/WebSiteFile/f1711830-fb1b-4569-a6c1-7f4778f9e02c
- SPA, six regulatory decisions for the delivery sector (Jan 2024; headline only rendered): https://spa.gov.sa/N2034788
- Unverified: commencement date, regional rollout of driver rules, own-fleet and parcel-courier licensing, freight.
