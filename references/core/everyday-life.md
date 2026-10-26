# Everyday life

The practical details that make answers, apps and designs about life in KSA realistic: bills, phones, homes, getting around, clinics, schools, the weekly rhythm, food, football and money. Rules owned elsewhere are linked, not repeated.

How current is this: geography, climate, housing layouts, meal habits and the weekly rhythm are stable. Transport openings, fuel prices, telecom operators and SIM rules, health and education platforms, and event hosting change every few months to years; re-check them before any consequential use. Live facts carry their label; several were confirmed on official pages in a verification pass (24–25 Oct 2026; see Sources for the checked items and limits), the rest stay **unverified**.

## Defaults

1. **Assume a car.** Outside a few metro and rail corridors, people drive or take a ride-hailing car. Never default to walking, cycling or "a short bus ride" for a commute or errand, least of all from May to September.
2. **Plan the day around heat, prayer and late evenings.** Outdoor life moves after Maghrib in the hot months; shops, malls and restaurants run late; lunch is the main meal and dinner is late (**general knowledge**). Prayer and the Saudi week: `calendar-time.md`.
3. **Use the local vocabulary for accounts.** Utility bills carry an account or subscription number (رقم الحساب / رقم الاشتراك), paid through SADAD in bank apps. Phone lines are tied to the holder's National ID or Iqama.
4. **Design for families.** Homes, outings, restaurants and listings are organised around the family: a majlis for guests, a weekend istiraha, a desert trip in winter. Single-person and Western-nuclear-family defaults read as foreign (**inferred**).
5. **Take apps, payments and delivery from their owners.** Consumer apps and ride-hailing: `../business/consumer-apps.md`. Payments and cash: `../business/sales-ecommerce.md`. Delivery habits: same file, Retail and F&B.

## Decision guide

| Task | Do |
|---|---|
| A persona, user journey or story set in KSA | Car or ride-hailing transport, evening peaks, family in the household, a phone line on the person's ID; ask nationality and city (`../business/cultural-differences.md`) |
| A utilities or bill-pay feature | Store the provider's account number as a trimmed string (format not publicly documented); pay via SADAD or a bank app; show the biller name in Arabic |
| A telecom or SIM flow | ID or Iqama, biometric verification at the point of sale, prepaid vs postpaid choice; take SIM-count limits from CST, not memory |
| A property listing or rental app | Room counts by Saudi convention (below), furnished flag, families vs singles, Ejar for the contract (`../sectors/real-estate.md`) |
| A commute, delivery or field schedule | Car times, traffic peaks, summer heat, the midday outdoor-work ban (`../business/operations.md`) |
| Health features | Sehhaty for appointments and records, 937 for advice, insurance card for private care; health record fields: `../localization/fields/sector-records.md` |
| A school or family product | Two-semester public calendar (`../business/marketing.md` seasonal table, **verify**), Madrasati for public school, private and international schools differ; take term dates from the local education authority |
| Weekend or leisure content | Malls, istiraha, desert trips, city seasons, football; not hiking at noon in July |
| Football in marketing | Pick one club with permission or stay neutral; rivalry rules: `../business/business-culture.md` taboo table |

## Core knowledge

### Utilities

- Electricity: Saudi Energy Company (الشركة السعودية للطاقة, brand "Saudi Energy", se.com.sa) supplies homes nationwide. It is the former Saudi Electricity Company (الشركة السعودية للكهرباء); the legal rename was approved on 25 Feb 2026 and completed on 1 Mar 2026 (company notice). Use the new name in copy. Its app shows the account and takes payment by mada, credit card or Apple Pay. Bills are monthly and tied to an account number (رقم الحساب) and a meter number (رقم العداد); smart meters are widespread (**general knowledge**).
- Water and sewerage: National Water Company (شركة المياه الوطنية, nwc.com.sa). Its site offers a connection request that opens an account for the property, a «حساب لا يخصني» service to report an account in someone else's name, and the «تطبيق المياه الوطنية» app (fetched Oct 2026).
- Payment: bills are paid through SADAD (سداد), the national bill-pay rail, inside every bank app, by entering the biller and the account or subscription number. Rail details: `../business/operations.md`. Ejar rent also runs on SADAD (`../sectors/real-estate.md`).
- In tenancies, the electricity account often stays in the landlord's name and the tenant pays it, or the account is transferred; Ejar contracts record who pays (**inferred**, check the contract).
- In forms, label the field with the provider's own term, keep it free text and let users scan or paste it from the bill (**inferred**).

### Telecom

- Network operators: STC (اس تي سي), Mobily (موبايلي) and Zain (زين) (**general knowledge**). CST's 2025 market report names four virtual operators (MVNOs): Virgin Mobile, Lebara, Salam Mobile and Red Bull Mobile (**verify**).
- Prepaid (مسبقة الدفع) and postpaid (مفوتر) both exist; prepaid dominates among lower-income expats and second lines (**inferred**). Data bundles sell heavily in summer (`../business/marketing.md`).
- Every SIM is registered to a National ID, Iqama, visitor visa or passport and verified by fingerprint at the shop or through the operator app (**unverified**; CST sets the rules). A per-ID cap on the number of lines exists; no current CST figure was found (older press figures date from 2017), so don't state one (**unverified**). Users can review active, authenticated telephone numbers and data SIMs registered to their ID through CST's «الاستعلام عن أرقامي» service (**verify**; checked 25 Oct 2026).
- eSIM: stc, Mobily, Zain, Lebara, Salam and Red Bull Mobile all offer it on their Saudi sites for compatible phones (operator pages, Oct 2026, **secondary-only**); Virgin Mobile's only Saudi evidence found is a 2021 brochure.
- Home internet: fibre (ألياف بصرية) in most city districts, sold by the operators; 4G/5G home routers fill gaps and serve renters who move often (**general knowledge**). Coverage per district varies; never promise fibre at an address.
- Phone number format and validation: `../localization/fields/contact-and-address.md`.

### Housing

- Apartments (شقق) and villas (فلل) dominate. Villas often have two floors plus a rooftop annex (ملحق), and many are split into floor apartments (دور) with separate entrances (**general knowledge**).
- Rooms a Saudi listing names: bedrooms (غرف نوم), a family living room (صالة), a men's or guest majlis (مجلس, sometimes a separate women's majlis), bathrooms (دورات مياه), a kitchen, a maid's room (غرفة خادمة) and a driver's room (غرفة سائق) in larger homes. A separate guest entrance (مدخل مستقل للمجلس) is a selling point (**general knowledge**).
- Listing shorthand [verify]: «شقة ٣ غرف وصالة ومجلس، مطبخ راكب، مكيفات راكبة، مدخل مستقل». «مطبخ راكب» means the kitchen is fitted; unfurnished units often come without kitchen cabinets or air conditioners, so this matters (**de facto**). Size is given in square metres; prices as annual rent.
- Furnished (مفروشة) units are mostly short-term or serviced; long leases are usually unfurnished (**inferred**).
- Families vs singles: many residential listings say «عوائل» (families only) or «عزاب» (singles). Keep it a filter, not a judgement, and check fair-advertising rules with REGA (**inferred**).
- Rent is traditionally paid annually or in two instalments, upfront; Ejar contracts can set other schedules (**unverified**). Payment channels, the Riyadh rent freeze and broker licensing: `../sectors/real-estate.md`.
- Compounds (مجمعات سكنية): gated, serviced communities with pools, gyms and schools nearby, rented mostly by Western and senior expats, often through employers (**general knowledge**).

### Transport

- Car dependence: cities are spread out, summer heat makes walking hard, and most households own one or more cars (**general knowledge**). Women drive (reform dates: `../business/cultural-differences.md` Generations and recent reforms); many families also employ a private driver.
- Riyadh Metro: all six lines run. Blue, Yellow and Purple opened 1 Dec 2024, Red and Green 15 Dec 2024, Orange 5 Jan 2025 (RCRC). Regular tickets are time passes, not per-ride fares: SAR 4 for 2 hours, 20 for 3 days, 40 for 7 days, 140 for 30 days; first class costs more (RCRC FAQ, Oct 2026, **verify**). Tickets and the Darb card (درب) are sold in the Darb app and at stations. A bus network runs alongside (**general knowledge**). Expect riders to drive or take a ride-hailing car to a station; don't assume door-to-door coverage.
- Intercity rail, operated by Saudi Arabia Railways (SAR, sar.com.sa; fetched Oct 2026): the East Line (Riyadh to Dammam), the North Line (Riyadh to Qurayyat), the Haramain High-Speed Railway (Makkah to Madinah, calling at Jeddah and King Abdulaziz International Airport; intermediate stops are **general knowledge**) and the Mashair train inside Makkah's holy sites for Hajj.
- Ride-hailing and taxis: the apps are in `../business/consumer-apps.md`. At airports, use licensed airport taxis or the app pick-up zones; don't suggest street-hailing as the normal option (**inferred**).
- Fuel: Aramco reviews petrol prices monthly, but a 2021 royal directive caps 91 at SAR 2.18 and 95 at SAR 2.33 a litre, with the state bearing any increase above that (Umm al-Qura, 10 Jul 2021, **verify**). Aramco's October 2026 list sat at those ceilings, with diesel at SAR 1.79 (Aramco, **secondary-only**). Take current prices from Aramco's monthly list; the diesel review cycle is not documented. Petrol stations are mostly attended, and big ones have a prayer room, shop and food (**general knowledge**).
- Driving culture: fast highways, speed and red-light cameras (Saher, ساهر) and fines through Absher (**general knowledge**). Road safety is a public-campaign theme; never show speeding, phone use or drifting as fun in ads (**inferred**). Plates: `../localization/license-plates.md`.
- Traffic peaks follow school and office start and finish times and the evening outing hours; in Ramadan the pre-iftar rush is the worst of the day (**inferred**).

### Healthcare

- Primary health centres (مراكز الرعاية الصحية الأولية) are the public first stop for citizens; booking runs through the Sehhaty app (sehhaty.sa, MOH).
- Seha Virtual Hospital (مستشفى صحة الافتراضي, MOH): remote specialist care linked to more than 242 hospitals, with virtual ICU rounds, telestroke, specialty clinics and home monitoring; instant consultations go through 937, the Sehhaty app and X (MOH page, fetched Oct 2026, **verify** figures). 937 is MOH's 24-hour line for medical advice, poison guidance and complaints, not ambulance dispatch (997 or 911).
- Private hospitals and clinics serve most insured expats and many Saudis. Private-sector employers insure staff and usually dependants; patients show an insurance card or, increasingly, just the ID or Iqama number at reception (**unverified**). Regulator: Insurance Authority (`sources.md`).
- Pharmacies are everywhere, many open 24 hours, and the big chains run delivery apps (**general knowledge**). SFDA scope for health products sold online: `../business/sales-ecommerce.md`.
- Sick-leave certificates are issued and checked electronically (Sehhaty) (**unverified**).

### Education

- School calendar: public schools returned to two semesters from 2025–26 (MoE, Aug 2025; `../business/marketing.md` seasonal table). Start dates differ by authority: in 2026–27 Riyadh and the Eastern Province started on 23 Aug 2026, Royal Commission (RCJY) schools on 30 Aug. Take term dates from the local education authority each year (**verify**).
- Public schools are free for citizens and largely gender-separated (the arrangement for early grades has changed, **unverified**); private schools teach the national curriculum, often with extra English; international schools teach foreign curricula and serve mainly expats (**general knowledge**). Who may enrol in which is **unverified**; ask.
- Madrasati (منصة مدرستي, MoE) is the public-school learning platform (`government-directory.md`).
- Universities: public universities are free for Saudis, with a monthly student allowance (**unverified** amount). The King Abdullah (later Custodian of the Two Holy Mosques) Scholarship Programme (برنامج خادم الحرمين الشريفين للابتعاث) sent large numbers abroad; it has four tracks: Pioneers (الرواد), Imdad (إمداد), Research and Development (البحث والتطوير) and Waed (واعد) (MoE, Oct 2026). New applications go through the Qabool platform (منصة قبول), except Waed and health agreements; Safeer tracks existing ones. Eligible universities and fields change; take them from MoE.

### Daily rhythm and leisure

- Prayer, the weekend, working hours and Ramadan shifts: `calendar-time.md`.
- Shops: many open late morning, take an afternoon lull and stay open late into the night; malls and cafés stay busy until late, especially Thursday and Friday nights; some outlets hold 24-hour licences (**inferred**; hours vary by city and licence, so take them from the business).
- Summer: the interior is extremely hot and dry, the coast hot and humid. People stay indoors by day, go out after Maghrib, and travel to Abha, Taif, Al-Baha or abroad (**general knowledge**; take temperatures from the National Center for Meteorology).
- Weekend outings: malls (family social space, `../business/sales-ecommerce.md` Retail), the istiraha (استراحة, a rented rest-house with a garden, majlis and often a pool, booked for family or friends' gatherings), desert trips («كشتة», «طلعة بر») in the cooler months, especially after rain, and city seasons and events (`../business/marketing.md` calendar).
- Gaming and esports are mainstream among young Saudis (`../business/marketing.md` audiences); cinemas and concerts are ordinary (`../business/business-culture.md` Default 1).

### Food and dining

- Main dishes and regional designations: `../business/cultural-differences.md` Regions.
- Breakfast: foul (فول) and tamees (تميس, a flatbread from the neighbourhood bakery), eggs, shakshuka, cheese and olives; in Hijaz also mutabbaq (مطبق) and ma'soob (معصوب) (**general knowledge**). Weekend breakfast outings are popular.
- Meal times: lunch is the main meal, after Dhuhr and after work or school; dinner is late in the evening, well after Isha (**inferred**). Don't schedule "lunch at 12" or "dinner at 18:30" as the norm.
- Coffee: Saudi coffee (قهوة سعودية) with dates at home, in offices and at every gathering; naming rule: `../business/business-culture.md` Etiquette. Specialty coffee has boomed, with drive-through and third-wave cafés in every district (**general knowledge**).
- Dining customs and hosting: `../business/business-culture.md`. Delivery: `../business/sales-ecommerce.md`.

### Sports and entertainment

- Football is the national sport. The top flight is the Saudi Pro League, branded Roshn Saudi League for 2026–27 (spl.com.sa, fetched Oct 2026). The biggest clubs are Al Hilal and Al Nassr (Riyadh) and Al Ittihad and Al Ahli (Jeddah); the Riyadh derby (Al Hilal v Al Nassr) and the Jeddah derby (Al Ittihad v Al Ahli) are the matches people plan evenings around (**general knowledge**).
- Other sports with Saudi events: combat sports, motorsport, tennis, golf, horse and camel racing, falconry (`../business/marketing.md` calendar).
- Hosting: the AFC Asian Cup Saudi Arabia 2027 is scheduled for 7 Jan–5 Feb 2027 (SAFF announcement, AFC match schedule, **verify** dates). FIFA World Cup 2034: `../business/vision-2030.md` Mega events.
- Cinemas, concerts and seasons: `../business/business-culture.md`, `../business/marketing.md`.

### Money in daily life

- Card and phone payments dominate, cash is shrinking: `../business/sales-ecommerce.md`.
- Salaries are paid by bank transfer into a salary account; payroll files go through Mudad (`../business/operations.md`). Government salaries land on the 27th, and spending is assumed to rise around the 25th–1st (**de facto**; `../business/marketing.md` calendar).
- Gold: jewellery from gold souqs and chains is a common store of value and a wedding gift (**general knowledge**); 21-carat is a common jewellery standard (**unverified**). Gold is priced by weight at the day's rate plus a making charge, and souq bargaining applies (`../business/sales-ecommerce.md`).
- Expat remittances: workers send money home monthly, mostly after payday, through bank apps and licensed remittance providers; the corridor (South Asia, Egypt, the Philippines and others) shapes language and timing (**inferred**).

### Common mistakes agents make

| Mistake | Fix |
|---|---|
| "Walk 10 minutes to the office" or a bike commute in a July persona | Car or ride-hailing; walking only in malls, the metro or cooler evenings |
| Assuming European transit coverage ("take the bus to any meeting") | Name the actual metro or rail line, or assume a car; check that the route exists |
| Weekends as brunch, hiking and the cinema for a couple | Family time: mall evenings, the istiraha, a winter kashta, a football night |
| "Lunch at 12, dinner at 18:30" in a schedule or notification plan | Late lunch after Dhuhr, late dinner; see `calendar-time.md` quiet hours |
| Generic "Saudi football fan" creative that mixes club colours or mocks a rival | One club with permission, or club-neutral (`../business/business-culture.md` taboo table) |
| A flat or utilities form copied from another market | Saudi room counts, families/singles flag, account number as free text, SADAD payment |

### Examples

Persona weekday, wrong: «يمشي إلى المكتب صباحًا، يتغدى ساندويتش الساعة 12، ويتعشى مع زوجته 6:30». Right (**inferred**): drives or takes the metro to work, prays Dhuhr at the office, has the family lunch at home after work, goes out after Maghrib to the mall or a café, and on Thursday night joins friends at the istiraha for the Hilal–Nassr match.

Rental card [verify]: «شقة للإيجار – حي النرجس، الرياض | ٣ غرف وصالة ومجلس مع مدخل مستقل | مطبخ راكب، مكيفات | للعوائل | الإيجار السنوي يُدفع على دفعتين عبر إيجار». Store rooms, majlis, entrance, kitchen and AC, tenant type and payment schedule as structured fields, not just text (**inferred**).

## Check before delivering

- [ ] No walking, cycling or open-air commute in summer; transport assumes a car, ride-hailing, or a named metro or rail line.
- [ ] Public transport is not described as dense or European-style; metro fares given as time passes, re-checked with RCRC.
- [ ] Meal and outing times follow Saudi habits: late lunch, late dinner, evening shopping, weekend istiraha or desert trips in season.
- [ ] Utility, telecom and health fields use the provider's term and stay free text; no invented SIM caps, fuel prices or fees.
- [ ] Listings use Saudi room conventions and flag furnished, families or singles, and the Ejar route.
- [ ] Football content names one club only with permission, or stays neutral; no rivalry taunts.
- [ ] Apps, payments, delivery and calendar facts point to their owner files rather than being restated.

## Sources

Verify on the operator or ministry first: Saudi Energy (se.com.sa), NWC (nwc.com.sa), CST (cst.gov.sa) for operators, MVNOs and SIM rules, SAR (sar.com.sa), the Royal Commission for Riyadh City for the metro and buses, Aramco for fuel prices, MOH (moh.gov.sa, sehhaty.sa), MoE (moe.gov.sa), the Saudi Pro League (spl.com.sa).

- SAR network (East Line, North Line, Haramain, Mashair; fetched 24 Oct 2026): https://www.sar.com.sa/en
- Seha Virtual Hospital (fetched 24 Oct 2026): https://www.moh.gov.sa/en/Ministry/Projects/Pages/Seha-Virtual-Hospital.aspx
- National Water Company services and app (fetched 24 Oct 2026): https://www.nwc.com.sa/
- Saudi Pro League clubs and 2026–27 branding (fetched 24 Oct 2026): https://www.spl.com.sa/en
- AFC Asian Cup Saudi Arabia 2027 dates (checked 25 Oct 2026): https://www.saff.com.sa/en/news.php?id=3440 ; AFC match schedule: https://assets.the-afc.com/2027_AFC_Asian_Cup/Downloads/Match_Schedule/AC27F_MatchSchedule_13may26.pdf
- CST registered numbers service (checked 25 Oct 2026): https://www.cst.gov.sa/services/inquire-about-my-numbers
- Riyadh Metro: RCRC opening schedule: https://www.rcrc.gov.sa/en/rcrc-announces-sequential-operation-schedule-of-riyadh-metro-lines/ ; fares and Darb (fetched 25 Oct 2026): https://www.rcrc.gov.sa/en/faqs/
- Fuel price ceiling (Umm al-Qura, fetched 25 Oct 2026): https://www.uqn.gov.sa/details?p=17949 ; Aramco monthly prices: https://www.aramco.com/en/what-we-do/energy-products/retail-fuels
- Saudi Energy rename (fetched 25 Oct 2026): https://www.se.com.sa/ar-SA/News/Shareholders/ArticleFolder/2026/03/3-1-2026-8_00_34-AM ; app: https://www.se.com.sa/Ourservices/ColumnC/Alkahraba-App/Alkahraba-App
- CST market report (MVNOs): https://www.cst.gov.sa/en/knowledge-center/reports/MDDD ; eSIM, for example stc: https://www.stc.com.sa/en/personal/mobile/other-services.html ; Salam: https://salam.sa/dxp/en/e-sim/ ; Lebara: https://lebara.sa/en/support/replacing-current-sim-with-esim/
- MoE two semesters: https://sites.moe.gov.sa/Riyadh/news/news-165/ ; 2026–27 return, Riyadh: https://sites.moe.gov.sa/Riyadh/news/news-216/ ; Eastern Province: https://www.sharqiah.gov.sa/media-center/announcements/official-school-hours ; RCJY: https://rcjy.gov.sa/ar/eventes-calendar/
- Scholarship tracks: https://sites.moe.gov.sa/scholarship-program/paths/ ; Safeer notice on Qabool: https://safeer2.moe.gov.sa/Portal/?s=08
- MOH services guide (937): https://www.moh.gov.sa/Documents/The-Guide.pdf
- Still **unverified**: the per-ID SIM cap, the diesel review cycle, full national school term dates (MoE event pages need login), riyadhmetro.sa (no DNS in Oct 2026).
