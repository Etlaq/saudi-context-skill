# Developer resources

Vendor docs, libraries, fonts, datasets and test-data rules. Live tools and MCP servers: `../core/tools.md`; launch checklist: `digital-product-launch.md`; field rules: `forms-and-fields.md`; RTL: `arabic-ui.md`; validators: `../../scripts/README.md`.

**How current is this.** Stable: library and font licences, the Unicode and CLDR behaviour behind them, and the test-data rules. Live: vendor doc structure, which pages exist, BSP and partner claims, Google Maps coverage, and repository activity. Re-check a docs page before linking it in a deliverable. Provider, library and font URL checks date to 24 Oct 2026; source-specific follow-ups are dated separately in Sources. Not every URL was re-fetched for those follow-ups.

## Defaults

1. **Read the provider's own docs for anything provider-specific.** This file lists where to look, never endpoints or payloads. Payment states: `../business/sales-ecommerce.md` (Payment states).
2. **Confirm licensing before you design around a provider.** PSP and BNPL licence status: `../sectors/fintech.md`. SMS sender IDs and CST rules: `../language/communication-defaults.md`.
3. **Check the licence before adding a library.** GPL-3.0 (PyArabic) and research-only terms (Farasa) can rule a library out of a commercial product.
4. **Use no real personal data in non-production environments.** Fakes must be shape-valid and obviously patterned, and staging never sends real SMS, WhatsApp or OTP traffic (**inferred**).
5. **Claim integrations honestly** (`../../SKILL.md` default 7). There is no public ZATCA, Absher or Nafath SDK you can just install. Each one needs onboarding, a contract or a qualified provider.

## Decision guide

| Need | Go to |
|---|---|
| Card, mada, Apple Pay or BNPL checkout | Payment table below, then `../business/sales-ecommerce.md` |
| OTP, SMS, WhatsApp notifications | Messaging table below, then `../language/communication-defaults.md` |
| Address entry, map pin, geocoding | Maps section below, `fields/contact-and-address.md`, `../core/tools.md` (SPL API) |
| ZATCA Phase 2 invoices | `../compliance/tax-einvoicing.md` first; libraries below are secondary |
| Arabic search, stemming, NLP | `search-and-discovery.md` and `arabic_search_normalize` first; NLP libraries below for heavier work |
| Hijri dates, prayer times | `../core/calendar-time.md` first; libraries below |
| Test fixtures and personas | Synthetic test data below |
| Pre-release localisation QA | QA checklist below |

**Ask the user when:** the merchant has no CR or is outside KSA (PSP onboarding differs); the product is commercial and the NLP library has research-only or copyleft terms; WhatsApp is needed and no BSP is chosen.

## Core knowledge

### Payment providers

Each docs root was fetched; "What to read" titles come from the provider's own index or page. Moyasar, Tap, Checkout.com, Tabby and Tamara publish an `llms.txt` page index at their docs root (fastest way to find a page). HyperPay and PayTabs returned 404 for it.

| Provider | Docs (checked) | What to read | Not found on 24 Oct 2026 |
|---|---|---|---|
| Moyasar | https://docs.moyasar.com | Card payments "Basic Integration" (mada, Visa, Mastercard, Amex, UnionPay); Apple Pay guides ("Web Registration", "Apple Developer Account", "Configure Apple Pay Certificates"); "Configure Webhooks" and "Webhook Reference"; "Payment Operations" (authorize, capture, void, refund); "Test Cards"; "Go-Live Checklist" | – |
| Tap | https://developers.tap.company | "Apple Pay", "Apple Pay Web SDK", "Apple Pay CSR CER Process"; "Webhook"; "Refund" reference; "Test Cards Numbers"; "Mada" (https://developers.tap.company/docs/mada: SAR only); "Marketplace overview" | Marketplace onboarding validates Saudi entity data even in test mode, so don't invent company identities to test it |
| HyperPay | https://hyperpay.docs.oppwa.com (linked from https://www.hyperpay.com/integration-guide) | "Widget Integration Guide" (its demo brand list includes `MADA`); Apple Pay for the widget; "Webhooks"; "Backoffice" (refunds) | No `llms.txt` |
| PayTabs | https://docs.paytabs.com ("PayTabs Technical Portal") | Integration-type manuals (Hosted Payment Page, Managed Form, Own Form) and the mobile SDK manuals | mada, Apple Pay, refund and IPN pages: the portal renders client-side and a static fetch showed none of them. Browse it yourself |
| Checkout.com | https://www.checkout.com/docs | "Mada" (web, Unified Payments API); "Apple Pay"; "Refund a payment"; "Webhooks and event notifications"; "Testing" and "Test cards" | – |
| Tabby (BNPL) | https://docs.tabby.ai | "Payment Processing" (verify, capture); "Payment webhooks" and "Dispute webhooks"; "Refund a payment" (only a payment in Closed status); "Testing Credentials"; "Full Testing Checklist" | No mada or Apple Pay setup: Tabby is the payment method, not a card acquirer |
| Tamara (BNPL) | https://docs.tamara.co | "Webhook Registration"; "KSA Testing Guide"; "Testing Cards" (lists mada); "Online Go-Live Testing Checklist"; "Simplified Refund", "Cancel an order" | – |

For every provider, read the webhook signature check and retry rules, the sandbox test cards, and the refund and partial-refund rules before writing code. Treat a webhook or a server-side fetch as the source of truth, never the redirect (`../business/sales-ecommerce.md`, Payment states; `arabic-ui.md`, Honest states).

### SMS and messaging

| Provider | Site and docs (checked) | Channels its docs or site show | Note |
|---|---|---|---|
| Unifonic | https://www.unifonic.com ; https://docs.unifonic.com/articles/api-documentation/send-message ; getting started https://docs.unifonic.com/articles/products-documentation/sms-02-getting-started/ | SMS, WhatsApp, voice, authentication | Sender IDs are requested in Unifonic Cloud (Channels → SMS → Request Sender ID); KSA-registered companies upload documents there, others go through support. Its WhatsApp docs claim BSP status (vendor claim, **secondary-only**) |
| Taqnyat «تقنيات» | https://taqnyat.sa ; https://dev.taqnyat.sa/en/doc/sms/ | SMS, WhatsApp, Verify, voice, mail | Its WhatsApp page claims BSP and Meta Partner status (**secondary-only**). Also hosts the SMS compliance guide cited in `../language/communication-defaults.md` |
| Msegat «مسجات» | https://www.msegat.com ; API docs https://msegat.docs.apiary.io (linked from https://www.msegat.com/en/api/) | SMS, WhatsApp Business | No BSP claim seen on its WhatsApp page. A reported 21:00 promotional cut-off in its FAQ is **unverified** (FAQ host did not resolve on 25 Oct 2026). The Apiary docs returned 502, then 200 seconds later |

- Check each provider's CST licence and sender-ID process before launch (**verify**). Sender-ID registration, message types, quiet hours and OTP wording: `../language/communication-defaults.md`.
- WhatsApp: the platform docs are Meta's (https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform). Confirm a provider's BSP status against Meta's solution-provider pages (https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/overview), not the vendor's own page. Template and opt-in rules: `digital-product-launch.md` (Messaging).

### Maps and addresses

- Google Maps Platform coverage for Saudi Arabia (https://developers.google.com/maps/coverage, fetched 24 Oct 2026, **verify**): map tiles, geocoding, traffic layer, driving directions and walking directions are listed; Maps JavaScript 3D, biking directions and speed limits are not.
- Geocoding parameters (https://developers.google.com/maps/documentation/geocoding/guides-v3/requests-geocoding): `language=ar` sets the language of the results, `region=sa` only biases them, and `components=country:SA` restricts them. This research did not test Arabic address quality: test with real Saudi addresses in both scripts before relying on it.
- Geocode free text only as a suggestion, and confirm the result with a map pin. Store the pin, the structured National Address and the typed text separately (**inferred**). Search folding for Arabic place names: `search-and-discovery.md`.
- The authoritative source for National Address lookup and validation is SPL's National Address API (`../core/tools.md`); short address shape and handling are in `fields/contact-and-address.md`. Its letter table is **not publicly documented**, so don't decode a short address locally.

### E-invoicing

The ZATCA SDK, validator and sandbox are owned by `../compliance/tax-einvoicing.md`. Open-source packages exist, for example `SallaApp/ZATCA` (PHP, MIT, "unofficial", QR code generation) and `wes4m/zatca-xml-js` (TypeScript, MIT, last push March 2024). Both repositories exist, but neither has been verified against the current ZATCA specification (**unverified**). Run their output through the official SDK validator before use.

### Arabic text processing

| Library | Source (checked) | Licence | Use |
|---|---|---|---|
| CAMeL Tools (CAMeL Lab, NYU Abu Dhabi) | https://github.com/CAMeL-Lab/camel_tools ; https://camel-tools.readthedocs.io | Code MIT. Its datasets install separately with `camel_data`, under terms not checked here (**unverified**) | Morphology, dialect identification, NER, transliteration |
| Farasa (QCRI) | https://farasa.qcri.org | **Free for academic and research use only**; for any other use, the site says to contact QCRI | Segmentation, lemmatisation, POS, diacritisation; web API or JAR |
| PyArabic | https://github.com/linuxscout/pyarabic | **GPL-3.0** (copyleft: check before shipping it in a proprietary product) | Stripping tashkeel and tatweel, normalisation, number words |

- For search, the repo's own normaliser and its order of steps come first (`search-and-discovery.md`; `arabic_search_normalize` in `../../scripts/README.md`). Add an NLP library only for morphology, dialect or entity work.
- Never write a normalised or stemmed form back to stored text.
- Arabic generation (copy, chat, translation): default to a frontier closed model such as Claude or ChatGPT. The maintainer's judgement is that most open models, including Arabic-focused ones, are noticeably weaker and only the largest open-weight frontier models come close (**inferred**, not a demonstrated current Saudi-dialect ranking). Open weights, self-hosting, cost or in-Kingdom processing may change the choice; test the actual Saudi task with native raters.
- Saudi models and data (licences checked 24 Oct 2026, **verify** before use): HUMAIN's `humain-ai/ALLaM-7B-Instruct-preview` on Hugging Face declares Apache-2.0 in its metadata, but the LICENSE file it points to was not visible, and IBM-hosted ALLaM 1 has its own agreement; check each model's licence separately. SADA (SDAIA/NCAI Saudi speech dataset, ~668 hours, 435 labelled) is on Kaggle with no readable licence; a mirror's CC-BY-NC-SA claim does not clear commercial training (**unverified**).

### Arabic model landscape (26 October 2026)

- Current candidates include Claude Opus 5.5, GPT-6.1 Sol, stable Gemini 4 Argon and Gemini 3.8 Flash, and preview Gemini 3.1 Pro; Grok 4.7 is another current release. Google lists `gemini-4-argon` as its stable flagship reasoning model. Check the vendor's model list and access conditions, not just the brand.
- Open-weight frontier candidates include Qwen3.8-2.4T-A95B (2.4T total, 95B active parameters) and Kimi K3 (2.8T total, vendor model pages). Their custom licences need review (**verify**); parameter count is not evidence of Saudi quality or easy local deployment.
- Regional candidates: ALLaM 34B powers HUMAIN Chat; the open ALLaM 7B preview is a different checkpoint. HUMAIN M3 is a research/limited hosted preview. Jais 3, Fanar 2 and Falcon-H1-Arabic are Gulf model families to test, not proven Saudi-dialect winners. Vendor benchmark claims are not independent validation.
- Published Arabic leaderboards can be stale and are often vendor-run or co-run. A 31-prompt Saudi study tested older versions, not today's whole frontier. MSA knowledge scores do not establish dialect, copy or transcreation quality. Test on your own Saudi tasks with native Saudi raters, record versions and settings, and retest when models change (**inferred**).
- BALSAM's official table and OALL's embedded leaderboard were readable on 26 Oct 2026. They expose different task sets and model inventories; their scores are not interchangeable (**inferred**). Use the live tables for dated benchmark comparisons (**verify**), not as proof of Saudi-dialect quality or checkpoint licence terms.
- No closed frontier endpoint processing entirely in KSA was confirmed by this review. A Saudi cloud region or provider name is not proof of model-specific residency. Confirm the service, logs and contractual processing locations; privacy and sector cloud rules: `../compliance/data-protection.md`.

Evidence, provenance and unresolved licence and hosting questions: `../../research/reports/Arabic LLM landscape October 2026.md`.

### Arabic fonts

Licences below come from each family's `METADATA.pb` and `OFL.txt` in https://github.com/google/fonts (and https://github.com/IBM/plex for Plex).

| Family | Licence | Note |
|---|---|---|
| IBM Plex Sans Arabic | SIL OFL 1.1 | Reserved Font Name "Plex": a modified or subset build you redistribute must not use the name |
| Noto Naskh Arabic, Noto Sans Arabic, Noto Kufi Arabic | SIL OFL 1.1 | Naskh for long reading |
| Tajawal, Almarai | SIL OFL 1.1 | Boutros Fonts designs |
| Cairo | SIL OFL 1.1 | |
| 29LT families | Commercial foundry licence | 29lt.com returned a Cloudflare 403; licence terms **unverified**. Buy per use (web, app, embedding) |

Typography rules, Latin pairing and U+20C1 riyal-sign coverage: `arabic-ui.md` (Typography; Saudi riyal sign). Use the SAMA SVG in `../assets/saudi-riyal-symbol.svg` rather than hoping a font has the glyph.

### Hijri and prayer libraries

| Library | Source (checked) | Licence | Note |
|---|---|---|---|
| ICU / JS `Intl` (`islamic-umalqura`) | https://github.com/unicode-org/icu | ICU licence | Default for JS; bounds and fallback in `../core/calendar-time.md` |
| hijridate (Python) | https://github.com/dralshehri/hijridate | MIT | 1343–1500 AH; disagrees with ICU on some dates |
| adhan-js | https://github.com/batoulapps/adhan-js | MIT | Umm al-Qura method needs the Ramadan Isha adjustment (`../core/calendar-time.md`) |
| adhanpy (Python) | https://github.com/alphahm/adhanpy | MIT | Community port of adhan-java, listed by batoulapps as an additional implementation; last push April 2024 |

There is no `adhan-python` from batoulapps. `pip install adhan` installs a different, LGPL library (`hayalasalah/adhan.py`). Converter disagreement, pinning one converter, and religious dates as data: `../core/calendar-time.md`.

### Datasets

- Statistics and open data (GASTAT, National Open Data Portal): `../core/tools.md`. `open.data.gov.sa` returned "Request Rejected" from outside KSA on 24 Oct 2026.
- Regions, cities, nationalities: `fields/lists.md`. Bank codes (no official SAMA list): `fields/business-and-money.md`.
- Holidays: no official holiday API was found. Keep your own record per Hijri year, seeded provisionally and updated from announcements (`../core/calendar-time.md`, Religious dates as data).

### Synthetic test data

- **Never use real IDs, IBANs, phone numbers or names from production** in fixtures, demos, screenshots or seed data (`../compliance/data-protection.md`).
- No reserved or fictional Saudi range for mobiles, IDs or IBANs was found. Patterned values such as `+966500000000` or `1000000008` might still belong to someone. What protects people is routing: staging sends SMS, WhatsApp, email and OTP to a sink or allow-list, never to a live gateway (**inferred**).
- The scripts validate but don't generate. Generate fakes in your own code, then confirm the shape with `national_id`, `iban` and `mobile` (`../../scripts/README.md`), or reuse the self-test vectors (`1000000008` citizen, `2000000006` resident). ID Luhn is **de facto**; also test a Luhn failure, which must give a soft warning.
- IBANs: SAMA's examples `SA0380000000608010167519` and `SA3915000999103143430001` are real published examples (`fields/business-and-money.md`). Use them in tests only, never as payout defaults. A computed fake such as `SA2480000000000000000000` passes mod-97 under a real bank code (80). Bank codes `00` or `99` can't be called unallocated, because digital-bank codes are not publicly documented.
- VAT: `300000000000003` (the `arabic-ui.md` fixture) is shape-valid only. ZATCA's sandbox has its own test rules (`../compliance/tax-einvoicing.md`).
- Email: use reserved domains (`example.com`, `*.example`, `*.test`; RFC 2606 and RFC 6761). `example.sa` is not reserved.
- Personas: realistic and fictional. Saudis get four name parts and the ID kind that matches (`1…`); residents get a passport-style name, their nationality and a `2…` Iqama (`fields/identity.md`). Mix Saudi and expat names, women and men, and regions, and include a mononym and a long Arabic name. Avoid stereotyped jobs, regions or nationalities (`../business/cultural-differences.md`).

### Localisation QA checklist for Saudi apps

Pseudo-localisation is the only part not owned elsewhere: before translation, run a build that swaps strings for padded RTL text (for example Arabic letters wrapped in markers, or the English string reversed inside RLI…PDI) to expose hard-coded strings, physical `left`/`right` CSS and truncation (**inferred**). Then:

- RTL layout, mirroring, overlays: `arabic-ui.md` checklist.
- Arabic plurals, all six forms with the test values listed there: `../language/transcreation.md`.
- Hijri and Gregorian display, the pinned converter, date pickers that allow Hijri entry where the document is Hijri: `../core/calendar-time.md`, `forms-and-fields.md`.
- Digit sets: one display system, all three accepted on input, no Arabic-Indic leaks: `arabic-ui.md`.
- Riyal sign rendering and its fallback: `arabic-ui.md`.
- Long Arabic strings and width budget: `../language/copywriting.md` ("Space").
- Mixed bidi fixtures (phones, IBANs, ranges, Latin brand names): `arabic-ui.md` (Bidi).
- Screen readers in Arabic (VoiceOver, TalkBack): `digital-product-launch.md` (Accessibility).

### Common mistakes

- Inventing a ZATCA, Absher, Nafath or Yakeen endpoint or SDK call. Nafath and Yakeen are contracted integrations (`../core/tools.md`); ZATCA publishes its SDK and sandbox (`../compliance/tax-einvoicing.md`).
- Assuming a public Nafath SDK or npm package exists (third-party packages are not the issuer).
- Trusting libphonenumber metadata over the CST plan. Its SA mobile pattern (v9.0.41, checked 24 Oct 2026) is `579[0-8]\d{5}|5(?:[013-689]\d|7[0-8])\d{6}`, which rejects the `052` contingency range and `05799…`. The owner rule is `5` + 8 digits (`fields/contact-and-address.md`). Pin the library version and update it.
- Storing Arabic-Indic digits or formatted strings (normalise first: `forms-and-fields.md` Defaults 3).
- A Gregorian-only date picker for documents issued in Hijri (`../core/calendar-time.md`).
- Marking an order paid from a redirect parameter (`../business/sales-ecommerce.md`).

## Check before delivering

- [ ] Every vendor link points to the provider's own docs root, re-checked within the month; no endpoint or payload is invented.
- [ ] PSP or BNPL licence checked (`../sectors/fintech.md`); SMS provider and sender ID per `../language/communication-defaults.md`.
- [ ] Payment success comes from a webhook or server fetch; refunds follow the provider's documented rules.
- [ ] Library licences fit the product.
- [ ] Fixtures hold no real personal data; staging messaging goes to a sink; Luhn and mod-97 failures are tested.
- [ ] Hijri, prayer and phone libraries are pinned, with their known disagreements noted.
- [ ] Localisation QA checklist above run on real devices in both languages.

## Sources

All table URLs fetched 24 Oct 2026 with HTTP 200 unless noted. Failures and limits:
- `open.data.gov.sa`: "Request Rejected" (WAF) from outside KSA.
- 29lt.com: Cloudflare 403; 29LT licence terms unverified.
- msegat.docs.apiary.io: 502, then 200.
- ZATCA SDK download page (https://zatca.gov.sa/en/E-Invoicing/SystemsDevelopers/ComplianceEnablementToolbox/Pages/DownloadSDK.aspx): 200, but its content could not be extracted; details are owned by `../compliance/tax-einvoicing.md`.
- PayTabs portal: client-rendered, so topic pages could not be confirmed.

Others:
- Arabic models (25 Oct 2026; primary indexed text and research synthesis): `../../research/reports/Arabic LLM landscape October 2026.md`. Vendor model documentation: https://www.anthropic.com/claude/opus ; https://openai.com/index/introducing-gpt-6-1-sol/ ; https://ai.google.dev/gemini-api/docs/models ; https://x.ai/news/grok-4-7 ; https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B ; https://www.kimi.ai/ai-models/kimi-k3 ; https://node.humain.com/ ; https://huggingface.co/inception42/Jais-3-32B ; https://huggingface.co/QCRI/Fanar-2-27B-Instruct ; https://huggingface.co/blog/tiiuae/falcon-h1-arabic
- Follow-up, 26 Oct 2026: Google lists stable Gemini 4 Argon at https://ai.google.dev/gemini-api/docs/models/gemini-4-argon ; legacy 2.5 availability: https://ai.google.dev/gemini-api/docs/models . Both checked through indexed vendor text.
- libphonenumber metadata: https://github.com/google/libphonenumber (`resources/PhoneNumberMetadata.xml`, release v9.0.41).
- Batoul Apps Adhan index of implementations: https://github.com/batoulapps/Adhan
- Saudi models and data: ALLaM model card https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview ; IBM ALLaM 1 licence https://www.ibm.com/docs/en/SSYOK8/wsj/analyze-data/assets/ALLaM_1_License.pdf ; SADA https://www.kaggle.com/datasets/sdaiancai/sada2022
- Leaderboards read 26 Oct 2026: BALSAM https://benchmarks.ksaa.gov.sa/b/balsam/leaderboard/table-view ; OALL https://huggingface.co/spaces/OALL/Open-Arabic-LLM-Leaderboard and its embedded table https://oall-open-arabic-llm-leaderboard.hf.space/ . Accessibility of a table does not establish its last evaluation date.
- Tap marketplace onboarding: https://developers.tap.company/docs/marketplace-overview
- PyPI listings checked: `camel-tools` 1.6.0, `pyarabic` 0.6.15, `hijridate` 2.6.0, `adhanpy` 1.0.5, `adhan` 0.1.1 (LGPL, unrelated to batoulapps).
- RFC 2606 (reserved example domains): https://www.rfc-editor.org/rfc/rfc2606 ; RFC 6761: https://www.rfc-editor.org/rfc/rfc6761
