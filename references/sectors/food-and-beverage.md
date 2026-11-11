# Sector playbook: Food and beverage

Licences, food-handler records and menu disclosures for restaurants, cafés, cloud kitchens, kiosks and F&B retail.

## Defaults

- The municipality (Ministry of Municipalities and Housing, MOMAH, through Balady) licenses and inspects outlets. SFDA sets food-safety, labelling and menu-disclosure standards, cited directly in MOMAH restaurant requirements.
- Every food handler needs a Balady health certificate (الشهادة الصحية) before working; the establishment keeps them on file for inspectors.
- Menus carry calories and allergens in Arabic (another language may sit beside it), on every menu the outlet offers, including screens and delivery listings (**verify** the digital scope with SFDA).
- Accept electronic payment; refusal is prohibited. Post accepted methods at the entrance or inside.
- Plan iftar and suhoor menus, night trading and staff hours around Ramadan (`../core/calendar-time.md`; copy in `../language/copywriting.md`).
- Use approved ingredients and verify suppliers and halal certification claims (`../business/business-culture.md`). SFDA certificate rules for imports and composite foods, and its halal-mark rule applying from 1 Jan 2027 (announced): `../core/islam-in-practice.md`.
- Mark every fee, ratio and date **verify**; orientation, not a licence opinion.

## Decision guide

| Question | Route |
|---|---|
| Opening an outlet: CR, MISA, Qiwa, Saudization basics | `../business/operations.md`, then the licence stack below |
| Selling through HungerStation, Jahez, Keeta and similar | Channel pricing and commissions: `../business/sales-ecommerce.md`; marketing levers: `../business/marketing.md` |
| Delivery food safety, summer heat, courier bags, temperature limits or suspected poisoning | `food-delivery-safety.md` owns consumer decisions and delivery safety requirements |
| Running a promotion, discount or influencer campaign | MoC discount licence and Mawthooq: `../business/marketing.md` |
| Health or nutrition claims ("low fat", "high protein", "healthy") | SFDA.FD 2333 on health and nutrition claims (cited in the MOMAH requirements; **verify**); ad rules in `../business/marketing.md` |
| Menu, ordering or nutrition app fields | Food data and dish names: `../localization/fields/sector-records.md`; health data privacy: `../compliance/data-protection.md` |
| Invoices, VAT-inclusive menu prices | `../compliance/tax-einvoicing.md`; price display in `../localization/arabic-ui.md` |
| Sweetened or energy drinks on the menu | Excise tax: `../compliance/tax-einvoicing.md` (see the 2026 note below) |
| Outlet in Madinah or the Haram central area | Regional localisation and delivery rules differ; check the regional decision |

Ask for the format (dine-in, takeaway, cloud kitchen, kiosk, food truck or packaged retail) and city; licences and staffing ratios differ, with a separate Madinah localisation decision. Shisha, live entertainment and 24-hour opening each need a permit.

## Core knowledge

### Licence stack (orientation; verify each with the issuer)

- Obtain a CR with the right ISIC activity, then a Balady municipal licence for the premises. Civil Defense (Salamah) safety approval is commonly required (`../business/operations.md`).
- The MOMAH restaurant requirements (اشتراطات المطاعم, ministerial decision 4600653138/1 of 15/10/1446H, 2025 edition; verify for a later edition) cover restaurants and cafés with or without table service, cloud kitchens and food kiosks. A separate 2025 document covers fine-dining (المطاعم الفاخرة). Product and fit-out rules:
  - Keep food preparation visible or behind clear glass, never covered; cameras and screens are allowed.
  - A shopfront unified QR code links to the licence and government documents, including out of hours; printing is optional.
  - Display required awareness boards, including allergens, calories and meat types served (camel, beef, lamb, goat, poultry, fish) with origin: imported (country, chilled or frozen) or local.
  - CCTV per the Security Surveillance Cameras Law; no sleeping on premises; smoking only in designated areas.
  - Cloud kitchens need a seated waiting and hand-over area (minimum sizes given for single kitchens and complexes; **verify**) and must manage courier traffic.
  - Labels on prepared food are in Arabic, another language only beside Arabic.
- Home delivery also needs the municipal delivery permit. Current source/status and courier/temperature duties: [food delivery safety](food-delivery-safety.md#operator-duties), **verify**.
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
- Data model: per item and per preparation method, `{ kcal, allergens[14], caffeine_mg?, high_sodium?, activity_minutes? }`, with Arabic labels as the source of truth (**inferred**).

### Saudization

- Localisation ratios vary. Madinah Province (HRSD procedural guide): 40% for restaurants with service, banquet kitchens, fast food and juice shops (from 4 workers per shift), 50% for cafés (from 2), excluded occupations aside (**verify** current text and dates).
- A 2021 national decision raised ratios in restaurant and café outlets per a procedural guide, reported as 40% and 50% in indoor malls, with restaurant and café manager reserved for Saudis (**secondary-only**). Read the current guide on HRSD before staffing.
- Delivery: the Transport General Authority licenses order delivery; driver, carrier and app rules are in `logistics.md`. A restaurant's own fleet needs the TGA route checked.

### Tax and pricing notes

- ZATCA confirms sugar-content excise tiers from the beginning of 2026 (**verify**). Rates, the conflicting older FAQ entry and VAT-inclusive menu pricing: `../compliance/tax-einvoicing.md`.

### Ramadan and marketing

- Daytime dine-in is closed during Ramadan fasting hours for most outlets; trade shifts to iftar, after taraweeh and suhoor, with pre-iftar takeaway and delivery peaks (**de facto**; check any municipal circular for the year). Staff hours for Muslim employees: `../core/calendar-time.md`.
- Food creators at openings, Snap Map and delivery-app promos are the usual levers (`../business/marketing.md`). Licensed creators only; no Kaaba or Haram imagery in Ramadan or Hajj food ads (`../language/copywriting.md`, `../business/business-culture.md`).

## Check before delivering

- [ ] Licence stack named for the format: CR, Balady municipal licence, Civil Defense, health certificates, plus 24-hour, tobacco or GEA live-show permits where used.
- [ ] Every menu surface (print, board, app, delivery listing) shows calories and the 14 allergens in Arabic; the July 2025 salt, caffeine and activity fields follow the current SFDA technical regulations (**verify**).
- [ ] Meat type and origin display, shopfront QR code and electronic-payment sticker are in the fit-out or listing; staff records hold health-certificate expiry with reminders; localisation ratios come from the current HRSD guide for the region.
- [ ] Ramadan hours and copy follow `../core/calendar-time.md` and `../language/copywriting.md`; every fee, ratio and effective date carries **verify** or its label.

## Sources

Verify on Balady (licences, health certificates, permits), MOMAH (restaurant requirements), SFDA (menu and labelling standards), HRSD (localisation guides), GEA (Tarfeeh permits), TGA (delivery) and ZATCA (excise).

- MOMAH, اشتراطات المطاعم (decision 4600653138/1, 1446H/2025): https://momah.gov.sa/sites/default/files/2025-04/ashtratat%20almta%60m.pdf
- Balady, issuance of health certificate: https://balady.gov.sa/en/services/issuance-health-certificate
- Balady news, MOMAH on health certificates (validity, scope): https://balady.gov.sa/en/about-balady/news/ministry-municipalities-and-housing-emphasizes-importance-health-certificates
- Monsha'at store operation manual, dine-in restaurants (GEA live-show, 24-hour and tobacco permits): https://monshaat.gov.sa/en/guide/6520/6780/6824
- HRSD, Medina Province localisation procedural guide: https://www.hrsd.gov.sa/sites/default/files/2023-03/Procedural%20Guide%20on%20the%20Decision%20to%20Localize%20Medina%20Province.pdf
- SFDA, menu requirements from 1 Jul 2025 (18 Jun 2025): https://www.sfda.gov.sa/ar/news/18680 ; technical regulations: https://mwasfah.sfda.gov.sa/Home
- ZATCA sweetened-drink tiers (2026): https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx?cat=4
- SFDA news (workshop on menu calorie and activity labelling, Sep 2025): https://oldsfda.sfda.gov.sa/en/news/4714987
- **Secondary-only**: Foodics on the July 2025 menu rules: https://www.foodics.com/calorie-counts-on-menus-new-sfda-regulations-for-restaurants/ ; 2021 national restaurant and café localisation (Argaam, Gulf News); TGA delivery rules (Argaam, Gulf News, Zawya).
