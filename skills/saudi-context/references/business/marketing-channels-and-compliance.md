# Marketing channels, compliance and checklists

Choose channels, plan conversion tracking and check Saudi advertising rules before launching a consumer or B2B campaign or landing page. For audience data, consumer patterns and the calendar, see [marketing](marketing.md). Copywriting: `references/language/copywriting.md`.

## Defaults

- Keep one Saudi regulatory checklist from brief to launch: MoC discount/e-commerce rules, GAMR Mawthooq creator licensing, ZATCA VAT-inclusive pricing, CST messaging rules, SDAIA PDPL consent and sector pre-approvals.
- If tracking is authorized and the browser and server report the same conversion, deduplicate the two events. Under PDPL, treat hashed identifiers sent to ad platforms abroad as cross-border transfers of personal data.
- Match a campaign page to the ad’s language and offer. For stores, check prices, payment methods and the current Business Platform (scbc.gov.sa) verification record.

## Core knowledge

### Channel principles
Production (scripts, briefs, captions, replies): `references/business/content-production.md`.
- **Snapchat:** full-screen, sound-on, creator-style footage, AR lenses, Snap Map for venues.
- **TikTok:** creator-native, trend-aware; Spark-style boosting; heavy late-night use.
- **Meta:** Reels + performance. Test click-to-WhatsApp where sales can reply; validate Facebook reach per resident group.
- **X:** agenda-setter for news, sports, government, finance (reach −6.8%, **verify**). Monitor sentiment on X, Snap, TikTok; formal complaints go to MoC (`references/business/sales-ecommerce.md`).
- **Google Search:** separate Arabic/English campaigns covering Arabic spelling variants and transliterated names. Maintain Google Maps/Business Profile for retail/F&B.
- **Influencers:** pick mix by objective, audience evidence and budget; follower count doesn't predict conversion. Check Mawthooq licences and KSA audience share.
- **OOH & malls:** Riyadh/Jeddah digital screens; mall activations on Ramadan nights and summer.
- **SMS/WhatsApp:** low frequency, promotional labels, registered sender IDs, opt-out and quiet hours (`references/language/communication-defaults.md`).
- **Marketplaces & delivery apps:** Noon, Amazon.sa, HungerStation, Jahez (`references/business/consumer-apps.md`); weigh in-app ads against net margin.

### Performance marketing
- **Tracking stack** (**product default**): Snap Pixel + CAPI, TikTok Pixel + Events API, Meta Pixel + CAPI, Google tag + enhanced conversions. Send purchases server-side with shared event IDs; split AR/EN campaigns.
- **PDPL:** pixels/server events sending hashed email/phone, IP or device IDs abroad are cross-border transfers needing lawful basis, transfer route, sub-processor list and privacy disclosure (`references/compliance/data-protection.md`; consent gating: `references/localization/digital-product-launch.md`). Hashed identifiers remain personal data (**inferred**).
- **Click-to-WhatsApp:** capture ad referral on first inbound message and send closed orders back as conversions (**product default**).
- **Salary week & Ramadan:** raise bids ~25th–1st for government-paid audiences; finish learning phases pre-Ramadan, shift budget after iftar–suhoor, expect higher auctions in last 10 days then an Eid dip.

### B2B and LinkedIn
- Target account lists (corporates, ministries, PIF portfolio companies) with AR/EN lead-gen forms (PDPL notice/lawful basis apply).
- Named executives posting in AR/EN outperform company pages (**unverified**; test). Pair with LEAP/FII events, email follow-up, then WhatsApp once a relationship exists. Sales/B2G rules: `references/business/b2b-b2g-sales.md`.

### Landing pages
Start where the visitor arrived. A product ad might lead straight to a size choice. A
workshop invitation might open with the date and a sample of what people will make. A
gallery can open on the work itself. Choose the sequence and [visual treatment](../localization/interface-design.md)
to suit that purpose. Serve Arabic at the default URL for Saudi audiences without a saved preference. Respect explicit language links and [remember the visitor’s choice](../localization/arabic-ui.md). Keep the language switch easy to find.

For a store, keep consumer prices VAT-inclusive where applicable. Follow [store disclosures](sales-ecommerce.md)
for the legal name, CR/Unified Number, VAT number, verification, delivery and returns.
Check current Business Platform verification and badge rules. Show payment marks such as mada or Apple Pay only for
methods the store accepts. Publish genuine reviews with permission. State regional delivery times, the applicable
return window and support hours in Riyadh time where relevant. Put conditions near the
decision they change. Explain recurring questions in MSA where people encounter them.
Offer WhatsApp only if staff can respond there.

### Regulatory map
Verify every licence, claim rule and effective date with the named regulator.

| Topic | What to know | Regulator |
|---|---|---|
| Ads & influencers | Paid creators need Mawthooq licence; label ads. No offence to religion, State or public morals; no flag/emblem misuse; protect children | GAMR (formerly GCAM, renamed 2023, **verify**): gmedia.gov.sa; open the current Mawthooq service and follow its application link |
| Discounts & promos | **Licence before advertising discounts.** Show original/sale price, exact %, dates. Competitions/draws licensed | Ministry of Commerce (MoC) |
| Pricing & language | **Displayed prices include VAT.** Consumer info/terms in Arabic | MoC, ZATCA |
| E-commerce | Show seller identity, registration, full price, delivery/return terms; no misleading e-ads | MoC (E-Commerce Law as of 27 Nov 2026). Check the [Consumer Protection Law transition](../compliance/consumer-rights.md) for later campaigns |
| Messaging | Sender-ID registration by category, consent, opt-out, quiet hours (`references/language/communication-defaults.md`) | CST |
| Personal data | Direct marketing needs consent and easy opt-out under current PDPL (2026 amendments remain proposals until enacted) | SDAIA (PDPL) |
| Regulated sectors | Health/food/cosmetics: SFDA (pre-approval for many ads). Finance: SAMA ad rules (Arabic, term/APR, SAMA statement, compliance sign-off, **verify**; `references/sectors/fintech.md`). Real estate: REGA ad licence + broker name/licence on every ad (Brokerage Law Art. 10(7); `references/sectors/real-estate.md`). Healthcare: MoH | Sector regulators |
| Banned | Alcohol, gambling/betting, lotteries, pork, tobacco/vape ads, adult content, dating | |

- **Health/fitness apps:** general wellness is outside medical-device rules; claims to diagnose, treat, manage disease or outcome promises ("lose 5 kg") can make an app a medical device (SFDA MDS-G027, 11 Aug 2025, **verify**; `references/sectors/healthcare.md`).
- **Trainers/coaches:** claim "licensed" only with Ministry of Sport credential; omit before/after photos, guarantees, treatment wording («علاج، تأهيل»), minors' images and unlicensed supplements (**product default**: Saudi app coach terms).
- **Claims discipline:** publish counts («أكثر من 10 آلاف»), ratings and offers only when true/sourced; label illustrative images («صورة تعبيرية») and unreleased apps («غير متاح للتحميل بعد»).

### Workflow checklists
- **Product launch:** complete entity/store/local payments/Arabic checkout (`references/business/sales-ecommerce.md`, `references/localization/digital-product-launch.md`); set audience and launch cities (often Riyadh + Jeddah first) outside last 10 days of Ramadan/Hajj unless relevant; prepare AR-first creative, Snap/TikTok + Meta/Google, all licences, consented CRM and sender IDs; seed creators, Arabic PR, activation, monitor X/Snap.
- **Ramadan campaign:** book TV/streaming/creators months ahead; real CSR via Ehsan; phase pre-Ramadan stock-up → early brand story → last-10-days gifting/Eid → Eid; shift media/CS to after iftar–suhoor, show food/drink only after iftar, use seasonal greetings not Quranic verses (`references/language/religious-text.md`), cap frequency, compare vs last Ramadan.
- **Influencer campaign:** brief/contract per `references/business/content-production.md`; verify Mawthooq, KSA share and history; unique codes/links, daily monitoring, Arabic holding statement.

## Sources

[Sources for this guide](../citations/business/marketing-channels-and-compliance.md)
