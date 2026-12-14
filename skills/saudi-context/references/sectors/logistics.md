# Sector: Transport and logistics (KSA)

Licensing and driver rules for delivery apps, last-mile fleets and couriers. Delivery promises, checkout and return logistics: `references/business/sales-ecommerce.md`. Delivery and courier apps by name: `references/business/consumer-apps.md`. A restaurant's delivery channel: `references/sectors/food-and-beverage.md`. National Address and short-address fields: `references/localization/fields/contact-and-address.md`. Plates: `references/localization/license-plates.md`. Summer midday work ban and HR for drivers: `references/business/hr-and-workforce.md`. Heat and cold chain: `references/core/country-primer.md`. Customs and VAT: `references/compliance/tax-einvoicing.md`.

The Transport General Authority (TGA, الهيئة العامة للنقل) licenses order delivery; the regulation took effect on 2 Sep 2025. Check regional driver rollout separately.

For delivered-meal safety, container duties, meal temperature, motorcycle multi-order assignment (TGA order-delivery text, S35) and the municipal 60-minute delivery violation (S34), use [food delivery operations](food-delivery-operations.md#operator-duties). Climate context remains in the country primer.

## Defaults

- Order delivery needs a TGA licence under the implementing regulation (اللائحة التنفيذية لنشاط توصيل الطلبات; verify on the current regulation). A CR, app-store listing or restaurant contract does not replace it.
- Check driver rules for the target city and launch date; announcements may precede phased rollout.
- A January 2024 TGA announcement reportedly moved non-Saudi drivers to light-transport companies (شركات النقل الخفيف) in phases (**secondary-only**). Saudis have a separate freelance route (**unverified** details below).
- Promise delivery windows by region and season from measured times (`references/business/sales-ecommerce.md`); do not promise same-hour delivery at summer midday, and plan outdoor work around the ban in `references/business/hr-and-workforce.md`.
- **Parcel dispatch:** TGA requires a National Address on covered postal shipments from 1 Jan 2026 (SPA, **verify** current carrier scope). A map pin or gate note gives extra directions only. Check which address representation the carrier accepts. Do not extend this parcel rule to pickup or restaurant orders by analogy.
- If SPL lookup is down, save a draft, collect [address components](../localization/fields/contact-and-address.md#national-address-spl) manually and confirm acceptance before dispatch. Offer pickup where available (**inferred**). Claim SPL or carrier integration only after live verification.

## Decision guide

| Product or role | Route | Ask |
|---|---|---|
| Delivery app or platform (food, grocery, parcels) | TGA order-delivery licence under the implementing regulation | Is the licence issued, or only a restricted interim licence? |
| Merchant or restaurant using a licensed app | The app holds the TGA licence; the merchant checks its carrier is licensed (**inferred**) | Does the merchant run any own fleet? |
| Merchant's own delivery fleet | Food: the MOMAH home-delivery requirements cover the establishment's own vehicles and couriers through a municipal delivery permit, while third-party delivery companies need TGA licensing (**verify**; `references/sectors/food-delivery-operations.md`, Operator duties). Other goods: whether own-fleet delivery needs the TGA licence is **unverified** | How many vehicles and drivers? Saudi or non-Saudi drivers? |
| Non-Saudi drivers | Employed through a licensed light-transport company per the 2024 announcement (**unverified** current stage per region) | Which company employs them? Which region? |
| Saudi freelance drivers | Separate freelance route (**unverified** registration steps) | Is the driver registered on the route TGA accepts? |
| Parcel courier, postal or freight | Licensing body and route not verified in this review (**unverified**) | Does the service carry parcels, mail or freight? |

Ask whether the business runs its own drivers or mixes Saudi freelancers with company-employed drivers. The answer decides licences, contracts and Saudization.

## Core knowledge

### TGA order-delivery licence
- The licence prohibition reads «يُحظر ممارسة النشاط دون الحصول على الترخيص» (**verify**).
- Article 3(2) requires a valid CR including order delivery, a trademark registration certificate for the technical system, and other organisational and technical conditions. Article 3(4) sets a 3-year licence term (**verify**; TGA board decision dated 24 Aug 2025, PDF p. 6).
- Article 3(3) provides a restricted licence for 60 days after the CR condition is met, to complete the remaining conditions. It expressly prohibits operating under that restricted licence and cancels it when the period ends (**verify**; PDF p. 6). Don't launch on it.
- The regulation took effect on 2 Sep 2025 on publication in Umm Al-Qura, issue 5104, p. 34. Verify the transition provisions for existing licensees.

### Drivers
- TGA announced six delivery-sector decisions in January 2024 (SPA headline confirmed): non-Saudi drivers to work through light-transport companies, driver uniforms, face verification and motorcycle controls, phased over about 14 months. Only the headline is on SPA; these details are **secondary-only**.
- Regional rollout by 2026 is **unverified**; confirm with the client or TGA.
- Build driver onboarding so identity checks, uniform and vehicle type are configurable per region and date (**inferred**).

### Terms for copy and contracts

| Arabic | Use for |
|---|---|
| نشاط توصيل الطلبات | Order-delivery activity (TGA's term) |
| تطبيق توصيل، منصة توصيل | Delivery app or platform |
| مندوب توصيل | Delivery driver or courier (common usage, **general knowledge**) |
| شركة نقل خفيف | Light-transport company employing drivers |
| العنوان الوطني، العنوان المختصر | National Address, short address (SPL) |

### Peak windows and COD
- Peaks: evenings, weekends and Ramadan nights; Ramadan and Eid order windows in Riyadh time (`references/business/sales-ecommerce.md`, `references/core/calendar-time.md`).
- Cash on delivery: shown with any fee up front and confirmed by WhatsApp (`references/business/sales-ecommerce.md`).

## Sources

[Sources for this guide](../citations/sectors/logistics.md)
