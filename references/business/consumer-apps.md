# Consumer apps and platforms (KSA)

Which consumer apps Saudis use, by category, and what each one tells an agent about everyday behaviour. Marketing reach and channel figures: `marketing.md`. Store, checkout and PSP rules: `sales-ecommerce.md`. Payment and bank licensing: `../sectors/fintech.md`. Stocks and listed companies: `../sectors/capital-markets.md`. Government platforms: `../core/government-directory.md`.

How current is this: the categories, the government apps and the habits around them (Haraj bargaining, WhatsApp groups, Snap Map) are stable over years. App features, ownership, licence status, which brands still operate and who leads a category change within months. Re-check any named app before recommending it or claiming an integration.

## Defaults

1. Describe the category, not the brand, unless the user names a brand or asks for one: «تطبيقات التوصيل», "a classifieds app", "a BNPL provider".
2. **Check that an app is live in Saudi Arabia before recommending it or designing an integration.** Brands exit, merge and rename here often.
3. Name only Saudi-available options. Venmo, Zelle, Cash App, DoorDash, Grubhub, Lyft, Craigslist and Zillow are not the Saudi reference points (**inferred**).
4. Never claim an integration with a named app, bank or wallet unless the user has shown one. The integration-claim rule in `../../SKILL.md` (default 7) and `../core/sources.md` applies to private platforms too (**inferred**).
5. Give no market shares, download counts or user numbers unless they come from a cited source. Category leads and figures that are already sourced live in `marketing.md` and `sales-ecommerce.md`.
6. Write app names the way users write them in Arabic copy (حراج، مرسول، جاهز), and keep the Latin brand name in English copy.

## Decision guide

| Task | Do | Ask or check |
|---|---|---|
| Copy that mentions where people buy, eat or ride | Use the category («من تطبيقات التوصيل»), or the user's own channels | Which channels the brand actually sells on |
| Pricing a used car, furniture or a phone | Treat Haraj listings as the informal price reference; prices are asking prices, not sale prices | City and condition; asking prices drift above final prices (**inferred**) |
| Checkout, wallet or BNPL design | Follow `sales-ecommerce.md` for the payment stack | The PSP's current list of supported wallets |
| Building a payment or banking product | Licensing in `../sectors/fintech.md` | The entity on SAMA's licensed-entities list |
| Persona or user journey | Use the category table below to fill daily-life touchpoints | Audience segment in `marketing.md` |
| "Integrate with X" | Confirm X has a public API or partner programme, then design against it | Written proof of access before writing "integrated" |
| Login, identity, government data | Nafath and Absher via `../localization/digital-product-launch.md` | Whether the client is eligible to integrate |

## Core knowledge

Labels below: **verify** = confirmed on the provider's or an official page, but it changes; **unverified** = not confirmed this session; **general knowledge** = widely known and stable. Every feature, owner and status line can go stale.

### Classifieds and marketplaces

| App | Arabic | Used for | Why it matters to an agent | Label |
|---|---|---|---|---|
| Haraj | حراج | Classifieds: cars first, then devices, real estate, furniture, animals, services, jobs, heritage items | Where people price used cars and second-hand goods. Listings cover Saudi cities and some in Kuwait, the UAE and Bahrain. Run by Haraj Information Technology Establishment; has a site-fee payment page and paid boosts | verify |
| Noon | نون | General marketplace and its own fulfilment | A default marketplace for retail sellers (`sales-ecommerce.md`) | unverified features |
| Amazon.sa | أمازون السعودية | General marketplace | Same; Arabic listings matter | general knowledge |
| Namshi | نمشي | Fashion and beauty e-commerce | A fashion benchmark for returns and sizing UX | unverified |
| Salla, Zid | سلة، زد | SaaS storefronts for Saudi merchants | Many small Saudi brands sell on them. Store setup: `sales-ecommerce.md` | general knowledge |
| Shein, Temu | شي إن، تيمو | Cross-border low-price shopping | Shapes price expectations for fashion and small goods; check current availability and customs treatment before mentioning | unverified |

Haraj culture (general knowledge; Arabic phrasing [verify]):
- «سوم» is the offer a buyer makes on a listing; «على السوم» means the seller has set no fixed price and waits for offers, and «السوم وصل» reports the current highest offer. Sellers often write «السعر عند التواصل» or a firm price («حد»).
- Negotiation happens in comments, private messages and phone calls; many buyers inspect cars in person and may ask for a «فحص» (inspection) before paying.
- In speech, «حراج السيارات» in a city often means the physical used-car market, not the app.
- For "make an offer" in your own product, follow `sales-ecommerce.md`; fixed prices remain the norm outside used goods.

### Food, grocery and courier delivery

| App | Arabic | Used for | Why it matters | Label |
|---|---|---|---|---|
| HungerStation | هنقرستيشن | Restaurant and grocery delivery | One of the main F&B channels; brand line in `../language/copywriting.md` | general knowledge |
| Jahez | جاهز | Restaurant delivery | Saudi-founded; listed company, check `../sectors/capital-markets.md` sources before citing financials | unverified listing detail |
| Keeta | كيتا | Restaurant delivery | Recent entrant with fast growth; share figures: `sales-ecommerce.md` | see owner file |
| Mrsool | مرسول | Courier for "anything from anywhere": food, pharmacy, groceries, parcels (Send It), a «معقّب» agent for government and commercial errands; tagline «مرسولك جاهز» | The "send someone to fetch it" habit. Users order from shops with no app of their own | verify |
| Ninja | نينجا | Quick-commerce groceries | Sets expectations for fast grocery delivery | unverified |
| Nana | نعناع | Grocery delivery | Supermarket-style basket orders | unverified |
| Careem | كريم | Food and other services alongside rides | Check which Careem services run in KSA today | unverified |

Mrsool habit (**inferred** from the app's model): couriers quote a delivery price on a request, so users expect to see and accept a courier's offer rather than a fixed fee. Confirm the current flow before describing it. Restaurant pricing per channel and delivery volumes: `sales-ecommerce.md`. Delivery licensing (TGA): `../sectors/food-and-beverage.md`.

### Ride-hailing, mobility and car rental

| App | Arabic | Used for | Label |
|---|---|---|---|
| Careem | كريم | Ride-hailing; long-standing in KSA | general knowledge; ownership has changed more than once, so check before stating who owns it |
| Uber | أوبر | Ride-hailing | general knowledge |
| Jeeny | جيني | Saudi ride-hailing app | unverified status |
| Bolt | بولت | Ride-hailing | unverified that it operates in KSA |
| Car rental and leasing apps (e.g. Yelo, Theeb, Lumi) | | Daily and monthly rental, lease-to-own | unverified |

Why it matters: ride-hailing replaced much of the taxi and private-driver use, and women drive and ride alone as a matter of course (general knowledge). Car finance and lease-to-own products are regulated finance (`../sectors/fintech.md`).

### Payments, wallets and banks

The checkout stack (mada, Apple Pay, cards, BNPL, COD) and its figures are owned by `sales-ecommerce.md`; licensing by `../sectors/fintech.md`.

| Name | Arabic | What it is | Label |
|---|---|---|---|
| mada | مدى | The national debit network; most cards carry it, usually used through Apple Pay | general knowledge |
| STC Bank | بنك اس تي سي | Digital bank, licensed by Council of Ministers Decision 671 (22/06/2021), supervised by SAMA. The former stc pay; see `sales-ecommerce.md` | verify |
| urpay | يور باي | Wallet for payments, transfers, salary payments and SADAD bills | verify features; operator not named on its site (unverified) |
| Barq | برق | Wallet and transfer app | unverified |
| Tabby, Tamara | تابي، تمارا | BNPL; licence dates in `../sectors/fintech.md` | see owner file |
| D360 | بنك D360 | Shariah-compliant digital bank, licensed by Cabinet Decision 389 (14/07/1443H), supervised by SAMA | verify |
| Vision Bank, Saudi Digital Bank | | Licensed digital banks; launch status not confirmed | unverified |

Bank apps (general knowledge): Al Rajhi (مصرف الراجحي), SNB AlAhli (البنك الأهلي السعودي), Riyad Bank (بنك الرياض), Alinma (مصرف الإنماء), SAB (البنك السعودي الأول), Banque Saudi Fransi (البنك السعودي الفرنسي), Arab National Bank (البنك العربي الوطني) and Bank Albilad (بنك البلاد). Saudis pay people and split bills by instant bank transfer to a phone number or IBAN, or through a wallet, not through Venmo-style social payments (**inferred**). Bank codes: `../localization/fields/business-and-money.md`.

### Government apps

Owners: `../core/government-directory.md` (names, domains, operators), `../core/government-services.md` (how to use them) and `operations.md` (business platforms). Everyday use, general knowledge:
- Absher (أبشر): MOI services, IDs, passports, Iqama, traffic fines, exit and re-entry visas.
- Tawakkalna (توكلنا): SDAIA's app for digital documents and a growing set of government services.
- Sehhaty (صحتي): MOH appointments, sick leave, vaccinations and health records.
- Nafath (نفاذ): national login and in-app approval of logins and transactions.
- Najiz (ناجز): Ministry of Justice services, POAs, cases, enforcement (`../compliance/legal-system.md`).

### Travel

| Name | Arabic | Label |
|---|---|---|
| Saudia | الخطوط السعودية | National carrier; general knowledge |
| flynas | طيران ناس | Low-cost carrier; general knowledge |
| flyadeal | طيران أديل | Saudia Group low-cost carrier; general knowledge |
| Riyadh Air | طيران الرياض | New national carrier; launch and route status unverified (riyadhair.com returned 403) |
| Almosafer, Wego, Booking.com | المسافر، ويقو | Flight and hotel booking; unverified |

Hotels, holiday homes, tourism licensing and Hajj and Umrah: `../sectors/tourism-hospitality.md`. Airline miles: see Loyalty below.

### Real estate

- Aqar (عقار) and Bayut (بيوت): property listing apps; Haraj also has a licensed real-estate section (Haraj verify, others unverified). Saudis search rentals and land here before calling a broker.
- Sakani (سكني) for subsidised housing and Ejar (إيجار) for leases and rent payment: rules and eligibility in `../sectors/real-estate.md`, which also owns ad-licence requirements.

### Jobs and freelancing

- Jadarat (جدارات): the national job platform for Saudi job seekers (unverified; jadarat.sa returned an empty page).
- Qiwa (قوى): contracts and employer services (`operations.md`).
- LinkedIn for professional and B2B roles; Bayt (بيت.كوم) for regional job ads (general knowledge).
- Freelance platform (منصة العمل الحر, freelance.sa): run by HRSD; issues the freelance document (وثيقة العمل الحر), with a linked bank account, digital payment options and document verification (verify). A freelance licence for selling online: `sales-ecommerce.md`.

### Social and content

Reach and usage figures: `marketing.md`; production: `content-production.md`. Habits worth knowing (general knowledge):
- Snapchat's Snap Map is used to find what's busy: cafés, events, queues.
- WhatsApp groups carry family, neighbourhood, school-parent and business talk; forwarded messages spread news and rumours.
- X is where news, sport, government announcements and public debate break.
- Thmanyah (ثمانية) is the best-known Saudi podcast and media producer (unverified details).

### Loyalty programmes

Qitaf (قطاف, stc) and Neqaty (نقاطي, Mobily) are telecom points schemes; Mokafaa (مكافأة) is a bank rewards scheme (owner unverified); Saudia's Alfursan (الفرسان) is the best-known airline miles scheme (unverified). Partner and member figures: `marketing.md`.

### Telecom and super-apps

stc (MySTC), Mobily (موبايلي) and Zain (زين) apps handle bills, top-ups, eSIM and plan changes, and wrap in loyalty, entertainment and payments (general knowledge; features unverified). stc's group spans telecom, STC Bank and loyalty, the closest Saudi example of a super-app (**inferred**). Virtual operators exist (e.g. Virgin Mobile, Lebara, Salam; unverified).

### Common mistakes

- Naming foreign apps that don't operate in Saudi Arabia (DoorDash, Venmo, Zelle, Lyft, Craigslist) as local options.
- Assuming Venmo, Zelle or PayPal habits: person-to-person money moves by bank transfer and wallet apps (**inferred**). Check any PayPal flow with the PSP.
- Inventing integrations or APIs: "connects to Haraj", "syncs with Absher", "pays via STC Bank" with no documented partner programme.
- Outdated names: stc pay is now STC Bank; Careem's ownership has changed, so state it only from a current source; SAMA is now the Saudi Central Bank under the same acronym.
- Quoting market share, downloads or rankings from memory.
- Treating Haraj asking prices as transaction prices.
- Listing digital banks as live without checking their launch status.

### Mentioning platforms in generated content

- Default to the category: «اطلبها من تطبيقات التوصيل», "available on major marketplaces". Name a brand only when the user asks or the brand is the client's real channel.
- Before writing "order on X" or "pay with Y", confirm the client sells there or accepts it.
- Logos and names of third-party apps need permission or the platform's brand rules; marketplace badges have their own guidelines (**inferred**).
- In personas and journeys, a Saudi day touches several of these categories; pick from the tables and keep the label.

## Check before delivering

- [ ] Each named app is live in KSA, checked against its own site or store listing in the last few months.
- [ ] No market share, user count or ranking without a cited source; sourced figures point to `marketing.md` or `sales-ecommerce.md`.
- [ ] No integration claimed without proof; "designed against" used otherwise.
- [ ] stc pay written as STC Bank; Careem ownership not stated from memory; digital-bank status checked.
- [ ] Generated copy names categories unless the user asked for brands.
- [ ] Payment or banking products route to `../sectors/fintech.md` for licensing.

## Sources

Check each app's own website and its Saudi App Store or Google Play listing; for banks and wallets, SAMA's licensed-entities list; for government apps, `../core/government-directory.md`.

- Haraj (categories, operator, fee page): https://haraj.com.sa/ (fetched 24 Oct 2026)
- Mrsool (services, tagline): https://mrsool.co/ (fetched 24 Oct 2026)
- STC Bank (licence, SAMA supervision): https://www.stcbank.com.sa/ (fetched 24 Oct 2026)
- D360 (licence, SAMA supervision): https://d360.com/ (fetched 24 Oct 2026)
- urpay (features; no operator or licence named): https://www.urpay.com.sa/ (fetched 24 Oct 2026)
- Freelance platform, HRSD: https://www.freelance.sa/ (fetched 24 Oct 2026)
- SAMA licensed entities: https://www.sama.gov.sa/en-US/Supervision/LicenseEntities/Pages/default.aspx (TLS failure, 24 Oct 2026); sandbox fintechs: https://www.sama.gov.sa/en-US/Supervision/SandBox/Pages/Permitted-Fintechs.aspx
- Failed: riyadhair.com (403), jadarat.sa (empty page), careem.com/en-SA (404). Everything marked unverified above was not fetched this session.
