# Sector playbook: Food and beverage

Licences, food-handler records and menu disclosures for restaurants, cafés, cloud kitchens, kiosks and F&B retail.

## Defaults

- The municipality (Ministry of Municipalities and Housing, MOMAH, through Balady) licenses and inspects outlets. SFDA sets food-safety, labelling and menu-disclosure standards, cited directly in MOMAH restaurant requirements.
- Every food handler needs a Balady health certificate (الشهادة الصحية) before working; the establishment keeps them on file for inspectors.
- Show calories and allergens in Arabic on every menu, including screens and delivery listings (**verify** the digital scope with SFDA). Another language may appear alongside Arabic.
- Accept electronic payment; refusal is prohibited. Post accepted methods at the entrance or inside.
- Plan iftar and suhoor menus, night trading and staff hours around Ramadan (`references/core/prayer-and-ramadan.md`; copy in `references/language/copywriting.md`).
- Use approved ingredients and verify suppliers and halal certification claims (`references/business/business-culture.md`). SFDA certificate rules for imports and composite foods, and the status of the circular on optional halal marks for local manufacturers and importers (**verify** before quoting its proposed 1 Jan 2027 date): `references/core/islam-in-practice.md`.
- Mark every fee, ratio and date **verify**.

## Decision guide

| Question | Route |
|---|---|
| Opening an outlet: CR, MISA, Qiwa, Saudization basics | `references/business/operations.md`, then the licence stack below |
| Selling through HungerStation, Jahez, Keeta and similar | Channel pricing and commissions: `references/business/sales-ecommerce.md`; marketing levers: `references/business/marketing-channels-and-compliance.md` |
| Delivery food safety, summer heat, courier bags, temperature limits or suspected poisoning | `references/sectors/food-delivery-safety.md` (consumer decisions) and `references/sectors/food-delivery-operations.md` (operator duties) |
| Running a promotion, discount or influencer campaign | MoC discount licence and Mawthooq: `references/business/marketing-channels-and-compliance.md` |
| Health or nutrition claims ("low fat", "high protein", "healthy") | SFDA.FD 2333 on health and nutrition claims (cited in the MOMAH requirements; **verify**); ad rules in `references/business/marketing-channels-and-compliance.md` |
| Menu, ordering or nutrition app fields | Food data and dish names: `references/localization/fields/sector-records.md`; health data privacy: `references/compliance/data-protection.md` |
| Invoices, VAT-inclusive menu prices | `references/compliance/tax-einvoicing.md`; price display in `references/localization/arabic-ui.md` |
| Sweetened or energy drinks on the menu | Excise tax: `references/compliance/tax-einvoicing.md` (see the 2026 note below) |
| Outlet in Madinah or the Haram central area | Regional localisation and delivery rules differ; check the regional decision |

Ask for the format (dine-in, takeaway, cloud kitchen, kiosk, food truck or packaged retail) and city. Both affect licences and staffing ratios. Madinah has a separate localisation decision. Shisha, live entertainment and 24-hour opening each need a permit.

## Core knowledge

### Licence stack

Confirm each permit's current conditions with its issuer (**verify**).

- Obtain a CR with the right ISIC activity, then a Balady municipal licence for the premises. Civil Defense (Salamah) safety approval is commonly required (`references/business/operations.md`).
- The MOMAH restaurant requirements (اشتراطات المطاعم, ministerial decision 4600653138/1 of 15/10/1446H, 2025 edition; verify for a later edition) cover restaurants and cafés with or without table service, cloud kitchens and food kiosks. A separate 2025 document covers fine-dining (المطاعم الفاخرة). Product and fit-out rules:
  - Keep food preparation visible or behind clear glass, never covered; cameras and screens are allowed.
  - A shopfront unified QR code links to the licence and government documents, including out of hours; printing is optional.
  - Display required awareness boards, including allergens, calories and meat types served (camel, beef, lamb, goat, poultry, fish) with origin: imported (country, chilled or frozen) or local.
  - CCTV per the Security Surveillance Cameras Law; no sleeping on premises; smoking only in designated areas.
  - Cloud kitchens need a seated waiting and hand-over area (minimum sizes given for single kitchens and complexes; **verify**) and must manage courier traffic.
  - Labels on prepared food are in Arabic, another language only beside Arabic.
- Home delivery also needs the municipal delivery permit. Current source/status and courier/temperature duties: [food delivery operations](food-delivery-operations.md#operator-duties), **verify**.
- Extra permits on Balady cover 24-hour operation and a tobacco permit for shisha or other tobacco products (Monsha'at store manual; conditions on Balady).
- Live music, singing or stand-up needs a GEA permit through Tarfeeh. A separate recorded-background-music licence remains **unverified**; check GEA and the Music Commission.

### Health certificates

- Every food-establishment worker needs one, as do workers in public-health trades such as salons and laundries. Balady steps: request, municipal licence and profession check, medical exam at an MOH-approved centre, health-education course where available, payment, printing.
- Fee on the service page: 60 (riyals implied), payable by mada, cards, Apple Pay or Sadad (**verify**). Valid one year, renewable from 60 days before expiry (MOMAH news; the service page itself states no validity; **verify**). A seasonal certificate service also exists for temporary workers.
- Store the certificate number as a trimmed string with issue and expiry dates; alert before expiry. Its format is **not publicly documented**.

### Menu disclosure (SFDA)

- Allergens: the 14 specified allergens and their protein derivatives, under SFDA.FD GSO 2605 for food served outside the home; packaged food follows GSO 9 and SFDA.FD 5028. Unlabelled prepared food shows allergens on the menu, packaging, display board or ticket, or staff trained to answer (MOMAH requirements, 5.5).
- Show meal and drink calories; retain accredited-lab analysis or in-house analysis following SFDA instructions. SFDA announced calorie display in 2018 with enforcement reported from 2019 (**secondary-only**).
- From 1 July 2025, SFDA requires a high-salt marker, caffeine disclosure for drinks and the activity time needed to burn a meal's calories on food-establishment menus, including paper, electronic and online-ordering menus (SFDA announcement, 18 Jun 2025; **verify**). Sugar and fat indicators were not confirmed by that announcement (**unverified**). Include confirmed fields in menu data; get calculation and display rules from SFDA's Mwasfah store.
- When a side dish changes, check the actual recipe and serving size, then update the counter menu, kiosk and ordering app together. If ingredients are missing, ask the restaurant before describing suitability for an allergy (**inferred**).
- Data model: per item and per preparation method, `{ kcal, allergens[14], caffeine_mg?, high_sodium?, activity_minutes? }`, with Arabic labels as the source of truth (**inferred**).

### Saudization

- Localisation ratios vary. Madinah Province (HRSD procedural guide): 40% for restaurants with service, banquet kitchens, fast food and juice shops (from 4 workers per shift), 50% for cafés (from 2), excluded occupations aside (**verify** current text and dates).
- HRSD’s national decision covers restaurants from four workers per shift and cafés from two. In standalone or mixed-use buildings the rates are 20% and 30% respectively, rising to 40% and 50% in enclosed malls. Check the covered activities, exemptions and current regional rules with HRSD before staffing (**verify**).
- Delivery: the Transport General Authority licenses order delivery; driver, carrier and app rules are in `references/sectors/logistics.md`. A restaurant's own fleet needs the TGA route checked.

### Tax and pricing notes

- ZATCA confirms sugar-content excise tiers from the beginning of 2026 (**verify**). Rates, the conflicting older FAQ entry and VAT-inclusive menu pricing: `references/compliance/tax-einvoicing.md`.

### Ramadan and marketing

- Daytime dine-in is closed during Ramadan fasting hours for most outlets; trade shifts to iftar, after taraweeh and suhoor, with pre-iftar takeaway and delivery peaks (**de facto**; check any municipal circular for the year). Staff hours for Muslim employees: `references/core/prayer-and-ramadan.md`.
- Outlets commonly invite food creators to openings, use Snap Map and run delivery-app promotions (`references/business/marketing-channels-and-compliance.md`). Licensed creators only; no Kaaba or Haram imagery in Ramadan or Hajj food ads (`references/language/copywriting.md`, `references/business/imagery-and-taboos.md`).

## Sources

[Sources for this guide](../citations/sectors/food-and-beverage.md)
