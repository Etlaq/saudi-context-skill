# Consumer apps and platforms (KSA)

Compare Saudi apps for everyday tasks, from ordering a meal to finding a home or using a public service. Marketing reach: `references/business/marketing.md`. Checkout/PSPs: `references/business/sales-ecommerce.md`. Payment licensing: `references/sectors/fintech.md`. Stocks: `references/sectors/capital-markets.md`. Government platforms: `references/core/government-directory.md`.

App status and ownership notes date to Oct 2026; confirm live availability and licence status before recommending an app or claiming an integration.

## Defaults

1. Describe the category, not the brand, unless the user names one: «تطبيقات التوصيل», "a classifieds app", "a BNPL provider".
2. **Check that an app is live in KSA before recommending it or designing an integration.** Brands often leave the market, merge or change names.
3. Name only Saudi-available options (not Venmo, Zelle, Cash App, DoorDash, Grubhub, Lyft, Craigslist, Zillow; **inferred**).
4. Never claim an integration with a named app, bank or wallet without proof (`SKILL.md` default 7, `references/core/sources.md`; **inferred**).
5. Give no market shares, downloads or user numbers without a cited source. Sourced figures live in `references/business/marketing.md` and `references/business/sales-ecommerce.md`.
6. Write app names as users write them in Arabic (حراج، مرسول، جاهز); keep Latin brand names in English.
7. Get permission or follow platform brand rules before using third-party logos/names; marketplace badges have their own rules (**inferred**).

## Decision guide

| Task | Do | Ask or check |
|---|---|---|
| Copy naming where people buy, eat or ride | Use category («من تطبيقات التوصيل») or user's channels | Which channels the brand sells on |
| Pricing a used car, furniture or phone | Use Haraj as informal reference (asking prices, not closed sale prices) | City and condition; asking prices drift above final prices (**inferred**) |
| Checkout, wallet or BNPL design | Follow `references/business/sales-ecommerce.md` | PSP's current supported wallets |
| Building payment or banking product | Licensing in `references/sectors/fintech.md` | Entity on SAMA's licensed-entities list |
| Persona or user journey | Use category table below | Audience segment in `references/business/marketing.md` |
| "Integrate with X" | Confirm X has public API or partner programme | Written proof before writing "integrated" |
| Login, identity, government data | Nafath and Absher via `references/localization/digital-product-launch.md` | Client eligibility to integrate |

## Core knowledge

Labels follow `references/core/sources.md` (**verify**, **secondary-only**, **unverified**, **general knowledge**).

### Classifieds and marketplaces

| App | Arabic | Used for | Why it matters | Label |
|---|---|---|---|---|
| Haraj | حراج | Classifieds: cars, devices, property, furniture, animals, services, jobs, heritage | Pricing used cars/goods; KSA plus some Kuwait/UAE/Bahrain listings; run by Haraj Information Technology Establishment; site-fee payment page and paid boosts | **secondary-only** |
| Noon | نون | General marketplace and fulfilment | Default retail marketplace (`references/business/sales-ecommerce.md`) | **unverified** features |
| Amazon.sa | أمازون السعودية | General marketplace | Same; Arabic listings matter | **general knowledge** |
| Namshi | نمشي | Fashion and beauty | Fashion returns/sizing UX benchmark | **unverified** |
| Salla, Zid | سلة، زد | SaaS storefronts | Many small Saudi brands sell on them (`references/business/sales-ecommerce.md`) | **general knowledge** |
| Shein, Temu | شي إن، تيمو | Cross-border low-price shopping | Shapes price expectations; check availability and customs treatment before mentioning | **unverified** |

Haraj culture (**general knowledge**; Arabic [verify]):
- «سوم» is a buyer's offer; «على السوم» means no fixed price, inviting offers (attested on listings; not a timed auction, seller need not accept highest). «السوم وصل» for current highest offer is **unverified**. Sellers also write «السعر عند التواصل» or firm price («حد»).
- Negotiation happens in comments, DMs and calls; car buyers often inspect in person and ask for a «فحص» before paying.
- In speech, «حراج السيارات» often means the physical used-car market, not the app.
- For "make an offer" in products, follow `references/business/sales-ecommerce.md`; fixed prices remain the norm outside used goods.

### Food, grocery and courier delivery

| App | Arabic | Used for | Notes | Label |
|---|---|---|---|---|
| HungerStation | هنقرستيشن | Restaurant/grocery delivery | Wholly owned by Delivery Hero since Jul 2023; brand line in `references/language/copywriting.md`; meal safety: [food delivery safety](../sectors/food-delivery-safety.md) | **secondary-only** |
| Jahez | جاهز | Restaurant delivery | Saudi-founded, listed; check `references/sectors/capital-markets.md` before citing financials | **secondary-only** |
| Keeta | كيتا | Restaurant delivery | Meituan international brand, launched Sep 2024; share in `references/business/sales-ecommerce.md` | **secondary-only** |
| Mrsool | مرسول | Courier ("anything from anywhere": food, pharmacy, groceries, parcels Send It, «معقّب» errands; «مرسولك جاهز») | Users order from shops with no app of their own | **secondary-only** |
| Ninja | نينجا | Quick-commerce groceries | Fast grocery delivery benchmark | **secondary-only** |
| Nana | نعناع | Grocery delivery | Supermarket basket orders | **secondary-only** |
| Careem | كريم | Food and other services | Check which services run in KSA today | **unverified** |

**Inferred** from Mrsool’s quote model, customers may expect to see and accept a courier’s price. Check the current flow before designing around it. Restaurant pricing/volumes: `references/business/sales-ecommerce.md`. TGA licensing: `references/sectors/food-and-beverage.md`.

### Ride-hailing, mobility and car rental

| App | Arabic | Used for | Label |
|---|---|---|---|
| Careem | كريم | Ride-hailing; rides owned by Uber since Jan 2020 (Uber Saudi Limited). Separate super-app Careem Technologies: e& sold Uber 12.5% on 31 Jul 2026, keeping ~37.5% (**inferred** from 50.03%). Don't state full cap table | **secondary-only** |
| Uber | أوبر | Ride-hailing | **general knowledge** |
| Jeeny | جيني | Saudi ride-hailing, formerly Easy Taxi (renamed 2018) | **secondary-only** |
| Bolt | بولت | Ride-hailing; Saudi driver terms/cities on bolt.eu | **secondary-only** |
| Yelo, Theeb, Lumi | | Daily/monthly rental, lease-to-own | **unverified** |

Ride-hailing replaced much taxi/private-driver use; women drive and ride alone as a matter of course (**general knowledge**). Car finance/lease-to-own are regulated (`references/sectors/fintech.md`).

### Payments, wallets and banks

Checkout stack (`references/business/sales-ecommerce.md`); licensing (`references/sectors/fintech.md`).

| Name | Arabic | What it is | Label |
|---|---|---|---|
| mada | مدى | National debit network; mostly used via Apple Pay | **general knowledge** |
| STC Bank | بنك اس تي سي | Digital bank (Cabinet Decision 671, 22/06/2021); SAMA go-ahead 28 Jan 2025. Formerly stc pay (`references/business/sales-ecommerce.md`) | **verify** |
| urpay | يور باي | Wallet (payments, transfers, salaries, SADAD); Global Digital Financial Solutions (Al Rajhi affiliate) | **secondary-only** |
| barq | برق | E-wallet of Barraq Finance Co., SAMA-licensed 22 Jan 2024; wallet, not bank, unrelated to delivery namesakes | **verify** |
| Tabby, Tamara | تابي، تمارا | BNPL; licence dates in `references/sectors/fintech.md` | see owner |
| D360 | بنك D360 | Shariah-compliant digital bank (Cabinet Decision 389, 14/07/1443H); operating since 17 Dec 2024. PIF/Derayah-led consortium, not wholly PIF-owned | **verify** |
| Vision Bank | | Digital bank, formerly Saudi Digital Bank (one bank); SAMA go-ahead 15 Sep 2025 | **verify** |

SAMA distinguishes three bank statuses: licensed, licensed not yet operating (e.g. EZ Bank on the register, 27 Nov 2026), and operating. Confirm on SAMA's register before calling a digital bank operating.

Bank apps (**general knowledge**): Al Rajhi (مصرف الراجحي), SNB AlAhli (البنك الأهلي السعودي), Riyad Bank (بنك الرياض), Alinma (مصرف الإنماء), SAB (البنك السعودي الأول), Banque Saudi Fransi (البنك السعودي الفرنسي), Arab National Bank (البنك العربي الوطني), Bank Albilad (بنك البلاد). P2P/bill splitting uses instant bank transfer to phone/IBAN or wallets (**inferred**). Ask the PSP whether it supports PayPal. Bank codes: `references/localization/fields/business-and-money.md`.

### Government apps
Owners: `references/core/government-directory.md`, `references/core/government-services.md`, `references/business/operations.md`. Everyday use (**general knowledge**):
- Absher (أبشر): MOI IDs, passports, Iqama, traffic fines, exit/re-entry visas.
- Tawakkalna (توكلنا): SDAIA digital documents and government services.
- Sehhaty (صحتي): MOH appointments, sick leave, vaccinations, health records.
- Nafath (نفاذ): national login and in-app transaction approval.
- Najiz (ناجز): MoJ POAs, cases, enforcement (`references/compliance/legal-system.md`).

### Travel
- Saudia (الخطوط السعودية), flynas (طيران ناس), flyadeal (طيران أديل): **general knowledge**.
- Riyadh Air (طيران الرياض): PIF-owned; SPA announced public sales and 10 Jun 2026 London inaugural (**verify**; Oct 2025 readiness flights separate, **secondary-only**). The 14 Dec 2026 advisory lists route-specific changes through March 2027. Check the individual booking and current advisory before quoting a departure or resumption date (**verify**).
- Almosafer (المسافر, Seera Group ex-Al Tayyar), Wego (ويقو): **secondary-only**; Booking.com: **unverified**.
Hotels, holiday homes, Hajj/Umrah: `references/sectors/tourism-hospitality.md`.

### Real estate, jobs and social
- Property: Aqar (عقار), Bayut (بيوت, Dubizzle Group), Haraj licensed real-estate section (**secondary-only**). Sakani and Ejar: `references/sectors/real-estate.md`.
- Jobs: Jadarat (جدارات, المنصة الوطنية الموحدة للتوظيف, HRDF under Cabinet Decision 241 of 18/3/1445H, launched Aug 2024, **verify**); Qiwa (`references/business/hr-and-workforce.md`); LinkedIn, Bayt (`بيت.كوم`, **general knowledge**); Freelance platform (`freelance.sa`, HRSD, issues `وثيقة العمل الحر` with linked bank/payment/verification, **verify**; e-store use in `references/business/sales-ecommerce.md`).
- Social (**general knowledge**): Snap Map (busy cafés/events); WhatsApp groups (family/neighbourhood/school/business, rumours); X (news/sport/official announcements); Thmanyah (ثمانية, podcast/media, details **unverified**).
- Local venue discovery and why Google Maps stars/hours are unreliable: `references/core/entertainment-and-dining.md`.
- Loyalty: Qitaf (قطاف, stc), Neqaty (نقاطي, Mobily), Mokafaa (مكافأة, owner **unverified**), Alfursan (الفرسان, Saudia, **unverified**). Figures: `references/business/marketing.md`.
- Telecom super-apps: MySTC, Mobily, Zain (**general knowledge**, features **unverified**); stc spans telecom, STC Bank and loyalty (**inferred**). MVNOs: `references/core/everyday-life.md`.

## Sources

[Sources for this guide](../citations/business/consumer-apps.md)
