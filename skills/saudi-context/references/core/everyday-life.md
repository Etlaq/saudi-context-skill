# Everyday life

Check current transport openings, fuel prices, telecom and SIM rules, platform pages and school dates. Facts without an official source in `references/citations/core/everyday-life.md` remain **unverified**.

## Defaults

1. Check the real route, transit coverage, weather and walking distance.
2. Plan around local prayer times, heat and household or venue hours.
3. Use the biller's account label; for SIM registration, check accepted IDs.
4. Confirm household and occasion before choosing a majlis, استراحة or other setting.
5. Apps: `references/business/consumer-apps.md`. Payments: `references/business/sales-ecommerce.md`.

## Decision guide

| Task | Do |
|---|---|
| Persona or story | Establish city, household and daily route; check transport and work hours against that setting. |
| Utilities / bill-pay feature | Store account number as trimmed string (format **not publicly documented**); pay via SADAD or bank app; show biller name in Arabic |
| Telecom / SIM flow | Use operator's current registration route, eligible documents and verification method |
| Property listing / rental app | Room counts by Saudi convention (below), furnished flag, families vs singles, Ejar contract (`references/sectors/real-estate.md`) |
| Commute, delivery or field schedule | Car times, traffic peaks, summer heat, midday outdoor-work ban (`references/business/hr-and-workforce.md`) |
| Health features | Sehhaty for appointments/records, 937 for advice, insurance card for private care; fields: `references/localization/fields/sector-records.md` |
| School / family product | Two-semester public calendar (`references/business/marketing.md`, **verify**), Madrasati for public school; private/international schools differ; check local education authority for term dates |
| Weekend / leisure content | Malls, istiraha, desert trips, city seasons, football; not hiking at noon in July |
| Football in marketing | Pick one club with permission or stay neutral; rivalry rules: `references/business/business-culture.md` |

## Core knowledge

### Utilities

- Electricity: Saudi Energy Company (الشركة السعودية للطاقة, brand "Saudi Energy", se.com.sa; legal rename from Saudi Electricity Company approved 25 Feb 2026, completed 1 Mar 2026). Use the new name. App takes mada, credit card or Apple Pay. Monthly bills tie to account number (رقم الحساب) and meter number (رقم العداد); smart meters are widespread (**general knowledge**).
- Water and sewerage: National Water Company (شركة المياه الوطنية, nwc.com.sa) offers connections, account opening, «حساب لا يخصني» to report misattributed accounts, and the «تطبيق المياه الوطنية» app.
- Payment: enter biller and account/subscription number in any bank app via SADAD (سداد; `references/business/operations.md`). Ejar rent also uses SADAD (`references/sectors/real-estate.md`).
- Tenants often pay electricity bills even when the account stays in the landlord’s name. The account can also transfer to the tenant. Ejar records who pays (**inferred**, check contract). Match provider field labels, accept free text, and allow scanning/pasting (**inferred**).

### Telecom

- Network operators: STC (اس تي سي), Mobily (موبايلي), Zain (زين) (**general knowledge**). CST's 2025 report names four MVNOs: Virgin Mobile, Lebara, Salam Mobile and Red Bull Mobile (**verify**).
- Prepaid (مسبقة الدفع) and postpaid (مفوتر) both exist; prepaid dominates among lower-income expats and second lines (**inferred**). Data bundles peak in summer (`references/business/marketing.md`).
- Check operator registration routes for citizens, residents and visitors before specifying documents or biometrics. Per-ID SIM cap is **unverified**; do not invent one. Users can check registered numbers via CST's «الاستعلام عن أرقامي» (**verify**).
- eSIM: stc, Mobily, Zain, Lebara, Salam and Red Bull Mobile offer it for compatible phones (Oct 2026, **secondary-only**); Virgin Mobile's only Saudi evidence found is a 2021 brochure.
- Home internet: fibre (ألياف بصرية) in most city districts; 4G/5G home routers fill gaps and suit frequent movers (**general knowledge**). Check address coverage first. Phone format: `references/localization/fields/contact-and-address.md`.

### Housing

- Apartments (شقق) and villas (فلل) dominate; villas often have two floors, rooftop annex (ملحق), or split floor apartments (دور) with separate entrances (**general knowledge**).
- Listings name bedrooms (غرف نوم), family living room (صالة), guest majlis (مجلس; sometimes separate women's majlis), bathrooms (دورات مياه), kitchen, maid's room (غرفة خادمة) and driver's room (غرفة سائق) in larger homes. Separate guest entrance (مدخل مستقل للمجلس) is a selling point (**general knowledge**).
- Shorthand [verify]: «شقة 3 غرف وصالة ومجلس، مطبخ راكب، مكيفات راكبة، مدخل مستقل». «مطبخ راكب» means fitted kitchen; unfurnished units often lack cabinets and AC (**de facto**). Size is in m²; rent is annual. Furnished (مفروشة) units are mostly short-term (**inferred**).
- Families vs singles: listings often say «عوائل» or «عزاب». Use a neutral filter and check REGA ad rules (**inferred**).
- Rent traditionally runs upfront, annually or semi-annually; Ejar can set other schedules (**unverified**). Payment channels, Riyadh rent freeze and broker rules: `references/sectors/real-estate.md` and `references/sectors/tenant-and-housing-rights.md`. Compounds may have shared facilities and employer-arranged leases.

### Transport

- Car dependence: spread-out cities, summer heat and multi-car households (**general knowledge**). Women drive (`references/business/cultural-differences.md`); many families employ a private driver.
- Riyadh Metro: all six lines run—Blue, Yellow, Purple opened 1 Dec 2024; Red, Green 15 Dec 2024; Orange 5 Jan 2025 (RCRC). Regular tickets are time passes: SAR 4 (2h), 20 (3d), 40 (7d), 140 (30d); first class costs more (RCRC FAQ, Oct 2026, **verify**). Tickets and Darb card (درب) sell in the Darb app and stations; buses run alongside (**general knowledge**). Many riders drive or ride-hail to stations.
- Intercity rail (SAR, sar.com.sa): East Line (Riyadh–Dammam), North Line (Riyadh–Qurayyat), Haramain High-Speed (Makkah–Madinah via Jeddah and KAIA; intermediate stops **general knowledge**), and Mashair train (Hajj).
- Ride-hailing/taxis: `references/business/consumer-apps.md`. Use licensed taxis or app zones at airports (**inferred**).
- Fuel: Aramco reviews petrol monthly, but a 2021 royal directive caps 91 at SAR 2.18/L and 95 at SAR 2.33/L (Umm al-Qura, 10 Jul 2021, **verify**). Aramco’s December 2026 table lists 91 at SAR 2.18/L, 95 at 2.33, 98 at 3.89 and diesel at 1.79. **Verify** the month before quoting. Stations are usually attended (**general knowledge**).
- Driving: fast highways, Saher (ساهر) cameras, fines via Absher (**general knowledge**). Never depict speeding, phone use or drifting as fun (**inferred**). Plates: `references/localization/license-plates.md`. Traffic peaks at school/office hours, evening outings and Ramadan pre-iftar (**inferred**).

### Healthcare

- Primary health centres (مراكز الرعاية الصحية الأولية) are the public first stop for citizens; MOH lists primary-care appointment booking in Sehhaty.
- Seha Virtual Hospital (مستشفى صحة الافتراضي, MOH): remote specialist care linked to 242+ hospitals (virtual ICU, telestroke, clinics, home monitoring); instant consults via 937, Sehhaty and X (MOH, Oct 2026, **verify**). 937 is MOH's 24h advice/poison/complaints line, not ambulance dispatch (`references/core/emergencies-and-safety.md`).
- Private hospitals/clinics serve insured expats and many Saudis; employers insure staff and dependants (`references/sectors/health-insurance-and-care.md`). Regulator: Insurance Authority (`references/core/sources.md`).
- Pharmacies are widespread. Many open 24h and chains run delivery apps (**general knowledge**). Online health products: `references/business/sales-ecommerce.md`. Sick-leave notes: `references/core/social-support-and-residency.md` (Seha).

### Education

- Public schools returned to two semesters from 2025–26 (MoE, Aug 2025; `references/business/marketing.md`). Start dates vary: 2026–27 Riyadh/Eastern started 23 Aug 2026, RCJY schools 30 Aug (**verify** with local education authority).
- Public schools are free for citizens, largely gender-separated (early-grade arrangement changed, **unverified**); private schools teach the national curriculum (often extra English); international schools serve mainly expats (**general knowledge**). Enrolment eligibility **unverified**. Madrasati (منصة مدرستي, MoE) is the public platform (`references/core/government-directory.md`).
- Public universities are free for Saudis with a monthly allowance (**unverified** amount). Custodian of the Two Holy Mosques Scholarship Programme has four tracks: Pioneers (الرواد), Imdad (إمداد), R&D (البحث والتطوير), Waed (واعد) (MoE, Oct 2026). New applications use Qabool (منصة قبول) except Waed and health agreements; Safeer tracks existing ones.

### Daily rhythm and leisure

- Prayer, weekends, work hours, Ramadan: `references/core/calendar-time.md` and `references/core/prayer-and-ramadan.md`.
- Shops often open late in the morning, quiet down in the afternoon and stay open late. Malls and cafés keep late hours, especially Thu–Fri, and some open 24h (**inferred**; check city/business). Summer heat pushes life indoors until Maghrib and drives travel to Abha, Taif, Al-Baha or abroad (**general knowledge**; `references/core/country-primer.md`).
- Weekends: malls (`references/business/sales-ecommerce.md`), istiraha (استراحة, rented rest-house with garden/majlis/pool), desert trips («كشتة») and beaches (`references/core/outdoors-desert-and-beaches.md`), city seasons (`references/business/marketing.md`). Gaming/esports are popular; cinemas and concerts are ordinary (`references/business/business-culture.md`).

### Food and dining

Dish designations: `references/business/cultural-differences.md`; use the cook's name/preparation. Kabsa is widely eaten, distinct from heritage designations.
- Breakfast: foul (فول), tamees (تميس), eggs, shakshuka, cheese, olives; in Hijaz also mutabbaq (مطبق) and ma'soob (معصوب) (**general knowledge**). Meal times follow work/school/season; in Ramadan separate sunset iftar from pre-dawn suhoor.
- Hosts serve Saudi coffee with dates. Menu naming, dining customs and delivery: `references/business/business-culture.md`, `references/business/sales-ecommerce.md`.

### Sports and entertainment

- Football is the national sport: Roshn Saudi League (2026–27, spl.com.sa); biggest clubs Al Hilal and Al Nassr (Riyadh), Al Ittihad and Al Ahli (Jeddah), with Riyadh and Jeddah derbies (**general knowledge**). Also combat sports, motorsport, tennis, golf, horse/camel racing, falconry (`references/business/marketing.md`).
- AFC Asian Cup 2027: 7 Jan–5 Feb 2027 (SAFF/AFC, **verify**). FIFA 2034: `references/business/vision-2030.md`. Cinemas/concerts: `references/business/business-culture.md`.

### Money in daily life

- Card/phone payments dominate (`references/business/sales-ecommerce.md`). Salaries pay via bank/Mudad (`references/business/hr-and-workforce.md`); government salaries land on the 27th (**verify**; `references/business/marketing.md`), with spending rising ~25th–1st (**de facto**).
- Gold jewellery from souqs/chains is a store of value and wedding gift (**general knowledge**); 21-carat common (**unverified**). Priced by weight + making charge; bargaining applies (`references/business/sales-ecommerce.md`). Expats send money home monthly after payday. Language and timing vary by country pair (**inferred**).

### Example

Rental card [verify]: «شقة للإيجار – حي النرجس، الرياض | 3 غرف وصالة ومجلس مع مدخل مستقل | مطبخ راكب، مكيفات | للعوائل | الإيجار السنوي يُدفع على دفعتين عبر إيجار». Store rooms, majlis, entrance, kitchen/AC, tenant type and schedule as structured fields (**inferred**).

## Sources

[Sources for this guide](../citations/core/everyday-life.md)