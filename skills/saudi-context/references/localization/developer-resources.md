# Developer resources

Vendor docs, libraries, fonts, datasets and test-data rules. Live tools and MCP servers: `references/core/tools.md`; launch checklist: `references/localization/digital-product-launch.md`; field rules: `references/localization/forms-and-fields.md`; RTL: `references/localization/arabic-ui.md`; validators: `scripts/README.md`.

**How current is this.** Stable: library and font licences, the Unicode and CLDR behaviour behind them, and the test-data rules. Live: vendor doc structure, which pages exist, BSP and partner claims, Google Maps coverage, repository activity. Re-check a docs page before linking it in a deliverable. Provider, library and font links date to 24 Oct 2026 unless noted.

## Defaults

1. **Read the provider's own docs for anything provider-specific.** This file lists where to look, never endpoints or payloads. Payment states: `references/business/sales-ecommerce.md` (Payment states).
2. **Confirm licensing before you design around a provider.** PSP and BNPL licence status: `references/sectors/fintech.md`. SMS sender IDs and CST rules: `references/language/communication-defaults.md`.
3. **Check the licence before adding a library.** GPL-3.0 (PyArabic) and research-only terms (Farasa) can rule a library out of a commercial product.
4. **Use no real personal data in non-production environments.** Fakes must be shape-valid and obviously patterned, and staging never sends real SMS, WhatsApp or OTP traffic (**inferred**).
5. **Claim integrations honestly** (`SKILL.md` default 7). There is no public ZATCA, Absher or Nafath SDK you can just install. Each one needs onboarding, a contract or a qualified provider.

## Decision guide

| Need | Go to |
|---|---|
| Card, mada, Apple Pay or BNPL checkout | Payment table below, then `references/business/sales-ecommerce.md` |
| OTP, SMS, WhatsApp notifications | Messaging table below, then `references/language/communication-defaults.md` |
| Address entry, map pin, geocoding | Maps section below, `references/localization/fields/contact-and-address.md`, `references/core/tools.md` (SPL API) |
| ZATCA Phase 2 invoices | `references/compliance/tax-einvoicing.md` first; libraries below are secondary |
| Arabic search, stemming, NLP | `references/localization/search-and-discovery.md` and `arabic_search_normalize` first; NLP libraries below for heavier work |
| Hijri dates, prayer times | `references/core/calendar-time.md` first; libraries below |
| Test fixtures and personas | Synthetic test data below |
| Pre-release localisation QA | QA checklist below |
| Shipping labels, tracking, COD carriers | Shipping carriers and aggregators below, then `references/business/sales-ecommerce.md` |
| Salla or Zid app | E-commerce platform developer programmes below; payments and order states in `references/business/sales-ecommerce.md` |
| SME invoices from accounting SaaS | Accounting and e-invoicing SaaS below, then `references/compliance/tax-einvoicing.md` |

**Ask the user when:** the merchant has no CR or is outside KSA (PSP onboarding differs); the product is commercial and the NLP library has research-only or copyleft terms; WhatsApp is needed and no BSP is chosen.

## Core knowledge

### Payment providers

"What to read" titles come from the provider's own index or page. Moyasar, Tap, Checkout.com, Tabby and Tamara publish an `llms.txt` page index at their docs root (fastest way to find a page); HyperPay and PayTabs don't.

| Provider | Docs (checked) | What to read | Not found on 24 Oct 2026 |
|---|---|---|---|
| Moyasar | https://docs.moyasar.com | Card payments "Basic Integration" (mada, Visa, Mastercard, Amex, UnionPay); Apple Pay guides ("Web Registration", "Apple Developer Account", "Configure Apple Pay Certificates"); "Configure Webhooks" and "Webhook Reference"; "Payment Operations" (authorize, capture, void, refund); "Test Cards"; "Go-Live Checklist" | – |
| Tap | https://developers.tap.company | "Apple Pay", "Apple Pay Web SDK", "Apple Pay CSR CER Process"; "Webhook"; "Refund" reference; "Test Cards Numbers"; "Mada" (https://developers.tap.company/docs/mada: SAR only); "Marketplace overview" | Marketplace onboarding validates Saudi entity data even in test mode, so don't invent company identities to test it |
| HyperPay | https://hyperpay.docs.oppwa.com (linked from https://www.hyperpay.com/integration-guide) | "Widget Integration Guide" (its demo brand list includes `MADA`); Apple Pay for the widget; "Webhooks"; "Backoffice" (refunds) | No `llms.txt` |
| PayTabs | https://docs.paytabs.com ("PayTabs Technical Portal") | Integration-type manuals (Hosted Payment Page, Managed Form, Own Form) and the mobile SDK manuals | mada, Apple Pay, refund and IPN pages: the portal renders client-side; browse it yourself |
| Checkout.com | https://www.checkout.com/docs | "Mada" (web, Unified Payments API); "Apple Pay"; "Refund a payment"; "Webhooks and event notifications"; "Testing" and "Test cards" | – |
| Tabby (BNPL) | https://docs.tabby.ai | "Payment Processing" (**verify**, capture); "Payment webhooks" and "Dispute webhooks"; "Refund a payment" (only a payment in Closed status); "Testing Credentials"; "Full Testing Checklist" | No mada or Apple Pay setup: Tabby is the payment method, not a card acquirer |
| Tamara (BNPL) | https://docs.tamara.co | "Webhook Registration"; "KSA Testing Guide"; "Testing Cards" (lists mada); "Online Go-Live Testing Checklist"; "Simplified Refund", "Cancel an order" | – |

For every provider, read the webhook signature check and retry rules, the sandbox test cards, and the refund and partial-refund rules before writing code. Treat a webhook or a server-side fetch as the source of truth, never the redirect (`references/business/sales-ecommerce.md`, Payment states; `references/localization/arabic-ui.md`, Honest states).

### SMS and messaging

| Provider | Site and docs (checked) | Channels its docs or site show | Note |
|---|---|---|---|
| Unifonic | https://www.unifonic.com ; https://docs.unifonic.com/articles/api-documentation/send-message ; getting started https://docs.unifonic.com/articles/products-documentation/sms-02-getting-started/ | SMS, WhatsApp, voice, authentication | Sender IDs are requested in Unifonic Cloud (Channels → SMS → Request Sender ID); KSA-registered companies upload documents there, others go through support. Its WhatsApp docs claim BSP status (vendor claim, **secondary-only**) |
| Taqnyat «تقنيات» | https://taqnyat.sa ; https://dev.taqnyat.sa/en/doc/sms/ | SMS, WhatsApp, Verify, voice, mail | Its WhatsApp page claims BSP and Meta Partner status (**secondary-only**). Also hosts the SMS compliance guide cited in `references/language/communication-defaults.md` |
| Msegat «مسجات» | https://www.msegat.com ; API docs https://msegat.docs.apiary.io (linked from https://www.msegat.com/en/api/) | SMS, WhatsApp Business | No BSP claim seen on its WhatsApp page. A reported 21:00 promotional cut-off in its FAQ is **unverified**. The Apiary docs can be intermittently down |

- Check each provider's CST licence and sender-ID process before launch (**verify**). Sender-ID registration, message types, quiet hours and OTP wording: `references/language/communication-defaults.md`.
- WhatsApp: the platform docs are Meta's (https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform). Confirm a provider's BSP status against Meta's solution-provider pages (https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/overview), not the vendor's own page. Template and opt-in rules: `references/localization/digital-product-launch.md` (Messaging).

### Maps and addresses

- Google Maps Platform coverage for Saudi Arabia (https://developers.google.com/maps/coverage, **verify**): map tiles, geocoding, traffic layer, driving directions and walking directions are listed; Maps JavaScript 3D, biking directions and speed limits are not.
- Geocoding parameters (https://developers.google.com/maps/documentation/geocoding/guides-v3/requests-geocoding): `language=ar` sets the language of the results, `region=sa` only biases them, and `components=country:SA` restricts them. Arabic address quality is untested here: test with real Saudi addresses in both scripts before relying on it.
- Geocode free text only as a suggestion, and confirm the result with a map pin. Store the pin, the structured National Address and the typed text separately (**inferred**). Search folding for Arabic place names: `references/localization/search-and-discovery.md`.
- The authoritative source for National Address lookup and validation is SPL's National Address API (`references/core/tools.md`); short address shape and handling are in `references/localization/fields/contact-and-address.md`. Its letter table is **not publicly documented**, so don't decode a short address locally.

### Shipping carriers and aggregators

No Saudi carrier's open self-serve API docs were found or reachable on 13 Nov 2026 (several pages returned 404, 403 or a login), unlike PSPs: credentials come from a sales or account contact, and several carriers are reached mainly through aggregators or store-platform integrations. Docs pages are pointers, not proof of an integration or a rate (`SKILL.md` default 7).

| Provider | For | Docs (checked 13 Nov 2026) | Gotcha |
|---|---|---|---|
| SPL «سبل» (Saudi Post), shipping | Domestic and cross-border parcels, e-commerce | E-commerce services: https://splonline.com.sa/en/e-commerce-services (claims "easy and fast API integrations"); partner wiki https://wiki.partners.splonline.com.sa returned 404 for the getting-started page | API username and password come from the SPL team, per an integrator guide (**secondary-only**). Shipping is a separate service from the National Address API |
| SPL National Address API | Address lookup and validation | `references/core/tools.md` (SPL API) | Quota and price are inconsistent across SPL pages (`references/core/tools.md`); don't decode short addresses locally |
| Aramex | Shipments, labels, pickups, rates, tracking, locations | Developer hub https://www.aramex.com/developers/aramex-apis (403 to automated fetch; titles from search) ; Shipping Services API manual (PDF, XML) | Separate sandbox and production credentials, requested through an Aramex sales contact (**secondary-only**, AfterShip guide). Two manual PDFs are indexed; confirm the current one with Aramex |
| SMSA Express | Domestic courier | No official public developer docs found | Stores connect with an SMSA-issued API key (Salla help centre); tracking through third parties (AfterShip, TrackingMore). Ask SMSA for API docs and credentials (**unverified**) |
| J&T Express (KSA) | Domestic courier | No official public developer portal found | Reached through aggregators (OTO) and WMS connectors (Anchanto); a Salla cooperation agreement was reported in 2024 (**secondary-only**) |
| OTO | Aggregator: many carriers, one API (orders, prices, tracking, returns, webhooks) | Help-centre API articles under https://help.tryoto.com (login-gated on 13 Nov 2026) | Package dimensions are needed to get aggregator shipping options (search snippet, **verify**). Free demo account for testing (vendor claim) |
| Torod «طرود» | Aggregator; claims "240+ carriers" | Site lists Developers ("API docs and webhooks") at https://help.torod.co | The linked help centre showed only shipping guides, no API reference, on 13 Nov 2026: ask Torod for the API docs (**unverified**) |

- Pick an aggregator when the merchant needs several carriers or COD reconciliation across them; integrate a carrier directly when one carrier carries most volume and its account terms are better (**inferred**).
- Store the carrier's AWB or tracking number and its raw status alongside your own normalised status; carriers name statuses differently (**inferred**).
- Delivery promises by region and COD fee display: `references/business/sales-ecommerce.md`.

### E-commerce platform developer programmes

| Platform | Docs (checked 13 Nov 2026) | What to read | Gotcha |
|---|---|---|---|
| Salla «سلة» | https://docs.salla.dev (page index: https://docs.salla.dev/llms.txt) | "Authorization" (OAuth 2.0), "Salla Webhooks" (signature or token verification), Merchant API references (Orders, Products, Customers, Shipping Companies, Shipments), shipment and shipping-zone webhook events, Twilight (themes), Embedded SDK | Apps need a verified Salla Partners account; scopes are chosen in the Partners Portal (**secondary-only**, mirror). No app-publication requirements page found in the index read. Before building a carrier integration, check the carriers Salla already connects (e.g. SMSA, Salla help centre). Whether Salla itself issues the merchant's ZATCA Phase 2 invoices was not confirmed (**unverified**): check Salla's help centre and the store settings |
| Zid «زد» | https://docs.zid.sa (index: https://docs.zid.sa/llms.txt) ; partner help: https://help-partner.zid.sa | "Authorization" (OAuth 2.0, authorization-code grant), "Overview to Zid Apps", "Create your First App" | Public, private and shipping apps. **Shipping and fulfilment apps must be public**; private apps need the store on a Professional or Enterprise plan or API Access enabled. Public apps need a partnership agreement and Zid review. Keep the client secret server-side |

- Verify every webhook signature and re-fetch the order from the API before acting; treat webhooks as hints, not truth (same rule as payments, `references/business/sales-ecommerce.md`).
- Merchant VAT invoices may come from the platform or from the merchant's accounting tool: decide which system issues the ZATCA invoice before syncing orders, so one sale is never invoiced twice (**inferred**).

### Accounting and e-invoicing SaaS (SMEs)

SMEs commonly issue ZATCA invoices from accounting SaaS rather than their own code. ZATCA's Solution Providers Directory is "an indicative list", "non-legally binding to taxpayers" and "not considered as an approval by ZATCA"; the directory entries did not load on 13 Nov 2026, so **no product below is confirmed as listed** (vendor claims only). Phase 2 rules, CSID onboarding and the SDK: `references/compliance/tax-einvoicing.md`.

| Product | API docs | Note |
|---|---|---|
| Qoyod «قيود» | https://apidoc.qoyod.com (from https://www.qoyod.com/en/api-integrations/) | API v2.0, per-business key in an `API-KEY` header. Its page says the API is free on paid plans and also "Pro plan and above": confirm the tier. Claims ZATCA Phase 2 certification (vendor) |
| Wafeq «وافق» | https://developer.wafeq.com (redirects to a readme.io site) | Private API key or multi-customer OAuth app. Invoice, credit-note and simplified-invoice "report to tax authority" endpoints; a "Wafeq Public API vs ZATCA API" guide for standalone e-invoicing. No sandbox or clearance docs seen |
| Daftra «دفترة» | No official developer docs found | Claims ZATCA approval for both phases (vendor) |
| Zoho Books (KSA edition) | https://www.zoho.com/sa/books/help/e-invoicing/ | Claims ZATCA-approved Phase 2 with real-time push to Fatoora and data stored in Saudi data centres (vendor claims) |

- Before naming a product as "ZATCA-listed", open the directory and match the registered entity name. Listing is not required for compliance; the configuration must meet the rules (`references/compliance/tax-einvoicing.md`).

### Maps coverage note

Google Maps coverage, geocoding parameters and National Address handling are already in "Maps and addresses" above; nothing new was confirmed on 13 Nov 2026.

### E-invoicing

The ZATCA SDK, validator and sandbox are owned by `references/compliance/tax-einvoicing.md`. Open-source packages exist: `SallaApp/ZATCA` (PHP, MIT, "unofficial", QR code generation) and `wes4m/zatca-xml-js` (TypeScript, MIT, last push March 2024), neither verified against the current ZATCA specification (**unverified**). Run their output through the official SDK validator before use.

### Arabic text processing

| Library | Source (checked) | Licence | Use |
|---|---|---|---|
| CAMeL Tools (CAMeL Lab, NYU Abu Dhabi) | https://github.com/CAMeL-Lab/camel_tools ; https://camel-tools.readthedocs.io | Code MIT. Its datasets install separately with `camel_data`, under terms not checked here (**unverified**) | Morphology, dialect identification, NER, transliteration |
| Farasa (QCRI) | https://farasa.qcri.org | **Free for academic and research use only**; for any other use, the site says to contact QCRI | Segmentation, lemmatisation, POS, diacritisation; web API or JAR |
| PyArabic | https://github.com/linuxscout/pyarabic | **GPL-3.0** (copyleft: check before shipping it in a proprietary product) | Stripping tashkeel and tatweel, normalisation, number words |

- For search, the repo's own normaliser and its order of steps come first (`references/localization/search-and-discovery.md`; `arabic_search_normalize` in `scripts/README.md`). Add an NLP library only for morphology, dialect or entity work.
- Never write a normalised or stemmed form back to stored text.
- Arabic generation (copy, chat, translation): default to a frontier closed model such as Claude or ChatGPT. Most open models, including Arabic-focused ones, are noticeably weaker; only the largest open-weight frontier models come close (**inferred**, the maintainer's judgement, not a demonstrated Saudi-dialect ranking). Open weights, self-hosting, cost or in-Kingdom processing may change the choice; test the actual Saudi task with native raters.
- Saudi models and data (licences checked 24 Oct 2026, **verify** before use): HUMAIN's `humain-ai/ALLaM-7B-Instruct-preview` on Hugging Face declares Apache-2.0 in its metadata, but the LICENSE file it points to was not visible, and IBM-hosted ALLaM 1 has its own agreement; check each model's licence separately. SADA (SDAIA/NCAI Saudi speech dataset, ~668 hours, 435 labelled) is on Kaggle with no readable licence; a mirror's CC-BY-NC-SA claim does not clear commercial training (**unverified**).

### Arabic models (26 October 2026)

- Current candidates include Claude Opus 5.5, GPT-6.1 Sol, stable Gemini 4 Argon and Gemini 3.8 Flash, and preview Gemini 3.1 Pro; Grok 4.7 is another current release. Google lists `gemini-4-argon` as its stable flagship reasoning model. Check the vendor's model list and access conditions, not just the brand.
- Open-weight frontier candidates include Qwen3.8-2.4T-A95B (2.4T total, 95B active parameters) and Kimi K3 (2.8T total, vendor model pages). Their custom licences need review (**verify**); parameter count is not evidence of Saudi quality or easy local deployment.
- Regional candidates: ALLaM 34B powers HUMAIN Chat; the open ALLaM 7B preview is a different checkpoint. HUMAIN M3 is a research/limited hosted preview. Jais 3, Fanar 2 and Falcon-H1-Arabic are Gulf model families to test, not proven Saudi-dialect winners. Vendor benchmark claims are not independent validation.
- Published Arabic leaderboards can be stale and are often vendor-run or co-run. A 31-prompt Saudi study tested older versions, not today's whole frontier. MSA knowledge scores do not establish dialect, copy or transcreation quality. Test on your own Saudi tasks with native Saudi raters, record versions and settings, and retest when models change (**inferred**).
- BALSAM's official table and OALL's embedded leaderboard expose different task sets and model inventories; their scores are not interchangeable (**inferred**). Use the live tables for dated benchmark comparisons (**verify**), not as proof of Saudi-dialect quality or checkpoint licence terms.
- Hosting, residency and in-Kingdom AI routes (HUMAIN Node, Vertex in Dammam, Bedrock, Azure): `references/localization/cloud-and-ai-providers.md`. No closed frontier endpoint was confirmed to process entirely in KSA. A Saudi cloud region or provider name is not proof of model-specific residency. Confirm the service, logs and contractual processing locations; privacy and sector cloud rules: `references/compliance/data-protection.md`.

Evidence, provenance and unresolved licence and hosting questions: [Arabic LLM landscape October 2026](https://github.com/Etlaq/saudi-context-skill/blob/main/research/reports/Arabic%20LLM%20landscape%20October%202026.md).

### Arabic fonts

Licences below come from each family's `METADATA.pb` and `OFL.txt` in https://github.com/google/fonts (and https://github.com/IBM/plex for Plex).

| Family | Licence | Note |
|---|---|---|
| IBM Plex Sans Arabic | SIL OFL 1.1 | Reserved Font Name "Plex": a modified or subset build you redistribute must not use the name |
| Noto Naskh Arabic, Noto Sans Arabic, Noto Kufi Arabic | SIL OFL 1.1 | Naskh for long reading |
| Tajawal, Almarai | SIL OFL 1.1 | Boutros Fonts designs |
| Cairo | SIL OFL 1.1 | |
| 29LT families | Commercial foundry licence | Licence terms **unverified**. Buy per use (web, app, embedding) |

Typography rules, Latin pairing and U+20C1 riyal-sign coverage: `references/localization/arabic-ui.md` (Typography; Saudi riyal sign). Use the SAMA SVG in `references/assets/saudi-riyal-symbol.svg` rather than hoping a font has the glyph.

### Hijri and prayer libraries

| Library | Source (checked) | Licence | Note |
|---|---|---|---|
| ICU / JS `Intl` (`islamic-umalqura`) | https://github.com/unicode-org/icu | ICU licence | Default for JS; bounds and fallback in `references/core/calendar-time.md` |
| hijridate (Python) | https://github.com/dralshehri/hijridate | MIT | 1343–1500 AH; disagrees with ICU on some dates |
| adhan-js | https://github.com/batoulapps/adhan-js | MIT | Umm al-Qura method needs the Ramadan Isha adjustment (`references/core/calendar-time.md`) |
| adhanpy (Python) | https://github.com/alphahm/adhanpy | MIT | Community port of adhan-java, listed by batoulapps as an additional implementation; last push April 2024 |

There is no `adhan-python` from batoulapps. `pip install adhan` installs a different, LGPL library (`hayalasalah/adhan.py`). Converter disagreement, pinning one converter, and religious dates as data: `references/core/calendar-time.md`.

### Datasets

- Statistics and open data (GASTAT, National Open Data Portal): `references/core/tools.md`. `open.data.gov.sa` rejects requests from outside KSA.
- Regions, cities, nationalities: `references/localization/fields/lists.md`. Bank codes (no official SAMA list): `references/localization/fields/business-and-money.md`.
- Holidays: no official holiday API was found. Keep your own record per Hijri year, seeded provisionally and updated from announcements (`references/core/calendar-time.md`, Religious dates as data).

### Synthetic test data

- **Never use real IDs, IBANs, phone numbers or names from production** in fixtures, demos, screenshots or seed data (`references/compliance/data-protection.md`).
- No reserved or fictional Saudi range for mobiles, IDs or IBANs was found. Patterned values such as `+966500000000` or `1000000008` might still belong to someone. What protects people is routing: staging sends SMS, WhatsApp, email and OTP to a sink or allow-list, never to a live gateway (**inferred**).
- The scripts validate but don't generate. Generate fakes in your own code, then confirm the shape with `national_id`, `iban` and `mobile` (`scripts/README.md`), or reuse the self-test vectors (`1000000008` citizen, `2000000006` resident). ID Luhn is **de facto**; also test a Luhn failure, which must give a soft warning.
- IBANs: SAMA's examples `SA0380000000608010167519` and `SA3915000999103143430001` are real published examples (`references/localization/fields/business-and-money.md`). Use them in tests only, never as payout defaults. A computed fake such as `SA2480000000000000000000` passes mod-97 under a real bank code (80). Bank codes `00` or `99` can't be called unallocated, because digital-bank codes are **not publicly documented**.
- VAT: `300000000000003` (the `references/localization/arabic-ui.md` fixture) is shape-valid only. ZATCA's sandbox has its own test rules (`references/compliance/tax-einvoicing.md`).
- Email: use reserved domains (`example.com`, `*.example`, `*.test`; RFC 2606 and RFC 6761). `example.sa` is not reserved.
- Personas: realistic and fictional. Saudis get four name parts and the ID kind that matches (`1…`); residents get a passport-style name, their nationality and a `2…` Iqama (`references/localization/fields/identity.md`). Mix Saudi and expat names, women and men, and regions, and include a mononym and a long Arabic name. Avoid stereotyped jobs, regions or nationalities (`references/business/cultural-differences.md`).

### Localisation QA checklist for Saudi apps

Pseudo-localisation is the only part not owned elsewhere: before translation, run a build that swaps strings for padded RTL text (for example Arabic letters wrapped in markers, or the English string reversed inside RLI…PDI) to expose hard-coded strings, physical `left`/`right` CSS and truncation (**inferred**). Then:

- RTL layout, mirroring, overlays: `references/localization/arabic-ui.md` checklist.
- Arabic plurals, all six forms with the test values listed there: `references/language/transcreation.md`.
- Hijri and Gregorian display, the pinned converter, date pickers that allow Hijri entry where the document is Hijri: `references/core/calendar-time.md`, `references/localization/forms-and-fields.md`.
- Digit sets: one display system, all three accepted on input, no Arabic-Indic leaks: `references/localization/arabic-ui.md`.
- Riyal sign rendering and its fallback: `references/localization/arabic-ui.md`.
- Long Arabic strings and width budget: `references/language/copywriting.md` ("Space").
- Mixed bidi fixtures (phones, IBANs, ranges, Latin brand names): `references/localization/arabic-ui.md` (Bidi).
- Screen readers in Arabic (VoiceOver, TalkBack): `references/localization/digital-product-launch.md` (Accessibility).

### Common mistakes

- Inventing a ZATCA, Absher, Nafath or Yakeen endpoint or SDK call. Nafath and Yakeen are contracted integrations (`references/core/tools.md`); ZATCA publishes its SDK and sandbox (`references/compliance/tax-einvoicing.md`).
- Assuming a public Nafath SDK or npm package exists (third-party packages are not the issuer).
- Trusting libphonenumber metadata over the CST plan. Its SA mobile pattern (v9.0.41, checked 24 Oct 2026) is `579[0-8]\d{5}|5(?:[013-689]\d|7[0-8])\d{6}`, which rejects the `052` contingency range and `05799…`. The owner rule is `5` + 8 digits (`references/localization/fields/contact-and-address.md`). Pin the library version and update it.
- Storing Arabic-Indic digits or formatted strings (normalise first: `references/localization/forms-and-fields.md` Defaults 3).
- A Gregorian-only date picker for documents issued in Hijri (`references/core/calendar-time.md`).
- Marking an order paid from a redirect parameter (`references/business/sales-ecommerce.md`).

## Check before delivering

- [ ] Carrier, platform and accounting API claims point to the vendor's own docs; "ZATCA-listed" only after checking the directory.
- [ ] Every vendor link points to the provider's own docs root, re-checked within the month; no endpoint or payload is invented.
- [ ] PSP or BNPL licence checked (`references/sectors/fintech.md`); SMS provider and sender ID per `references/language/communication-defaults.md`.
- [ ] Payment success comes from a webhook or server fetch; refunds follow the provider's documented rules.
- [ ] Library licences fit the product.
- [ ] Fixtures hold no real personal data; staging messaging goes to a sink; Luhn and mod-97 failures are tested.
- [ ] Hijri, prayer and phone libraries are pinned, with their known disagreements noted.
- [ ] Localisation QA checklist above run on real devices in both languages.

## Sources

[Sources for this guide](../citations/localization/developer-resources.md)
