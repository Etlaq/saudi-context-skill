# Developer resources

Vendor docs, APIs, libraries, datasets and test-data rules. Tools and MCP servers:
`references/core/tools.md`; launch checklist: `references/localization/digital-product-launch.md`;
field rules: `references/localization/forms-and-fields.md`; RTL:
`references/localization/arabic-ui.md`.

Sub-guides: [platforms, shipping and SaaS](developer-platforms-and-shipping.md) (carriers,
Salla/Zid, accounting/ZATCA SaaS) and [Arabic NLP, models and test data](arabic-nlp-and-test-data.md)
(libraries, fonts, Hijri, datasets, synthetic fixtures, QA).

Provider, library and font links date to 24 Oct 2026 unless noted. Confirm URLs, page existence,
BSP/partner claims, Google Maps coverage and repo activity on the live source before linking.

## Defaults

1. **Read the provider's own docs for endpoints and payloads.** Payment states:
   `references/business/sales-ecommerce.md`.
2. **Confirm a provider's licensing before designing around it.** PSP/BNPL licences:
   `references/sectors/fintech.md`. SMS sender IDs and CST rules:
   `references/language/communication-defaults.md`.
3. **Check a library's licence before adding it.** GPL-3.0 (PyArabic) and research-only terms
   (Farasa) can rule it out of a commercial product.
4. **Use no real personal data in non-production environments.** Fakes must be shape-valid and
   patterned; staging never sends real SMS, WhatsApp or OTP traffic (**inferred**).
5. **Claim integrations honestly** (`SKILL.md` default 7). ZATCA publishes a validation SDK. Production invoicing requires onboarding. Absher and Nafath access depends on the issuer’s integration arrangements. Third-party
   Nafath packages on npm/GitHub are not official issuer SDKs.

Record the provider, operation, environment, last successful test date, production approval and fallback (**inferred**). For example, if address lookup worked only in the sandbox, describe it as tested there, keep manual entry available and leave production verification pending. Do not put credentials or customer records in the evidence.

## Decision guide

| Need | Go to |
|---|---|
| Card, mada, Apple Pay or BNPL checkout | Payment table below, then `references/business/sales-ecommerce.md` |
| OTP, SMS, WhatsApp notifications | Messaging table below, then `references/language/communication-defaults.md` |
| Address entry, map pin, geocoding | Maps below, `references/localization/fields/contact-and-address.md`, `references/core/tools.md` (SPL API) |
| Shipping, Salla/Zid, accounting/ZATCA SaaS | [developer-platforms-and-shipping](developer-platforms-and-shipping.md) |
| Arabic NLP, models, Hijri, test data, QA | [arabic-nlp-and-test-data](arabic-nlp-and-test-data.md) |
| RTL per UI library, `Intl`, agent skills | [rtl-frameworks-and-testing](rtl-frameworks-and-testing.md) |

**Ask the user when:** the merchant has no CR or is outside KSA (PSP onboarding differs); the
product is commercial and an NLP library has research-only or copyleft terms; WhatsApp is needed
and no BSP is chosen.

## Core knowledge

### Payment providers

Moyasar, Tap, Checkout.com, Tabby and Tamara publish an `llms.txt` at their docs root; HyperPay
and PayTabs do not.

| Provider | Docs (checked) | What to read | Not found on 24 Oct 2026 |
|---|---|---|---|
| Moyasar | https://docs.moyasar.com | Basic Integration (mada, Visa, MC, Amex, UnionPay); Apple Pay guides; Webhooks; Payment Operations; Test Cards; Go-Live Checklist | – |
| Tap | https://developers.tap.company | Apple Pay, CSR CER Process; Webhook; Refund; Test Cards; Mada (`/docs/mada`: SAR only); Marketplace overview | Marketplace onboarding validates Saudi entity data even in test mode |
| HyperPay | https://hyperpay.docs.oppwa.com (from `hyperpay.com/integration-guide`) | Widget Integration Guide (demo includes `MADA`); Apple Pay; Webhooks; Backoffice (refunds) | No `llms.txt` |
| PayTabs | https://docs.paytabs.com | Hosted Payment Page, Managed Form, Own Form and mobile SDK manuals | mada, Apple Pay, refund and IPN pages render client-side |
| Checkout.com | https://www.checkout.com/docs | Mada (web, Unified Payments API); Apple Pay; Refund; Webhooks; Test cards | – |
| Tabby (BNPL) | https://docs.tabby.ai | Payment Processing (**verify** capture); Payment/Dispute webhooks; Refund (Closed status only); Testing Credentials & Checklist | Not a card acquirer (no mada/Apple Pay) |
| Tamara (BNPL) | https://docs.tamara.co | Webhook Registration; KSA Testing Guide; Testing Cards (lists mada); Go-Live Checklist; Simplified Refund; Cancel order | – |

Read webhook signature checks, retry rules, sandbox cards and partial-refund rules before coding.
The source of truth is a webhook or server-side fetch, never the redirect
(`references/business/sales-ecommerce.md`; `references/localization/arabic-ui.md`, Honest states).

### SMS and messaging

| Provider | Site and docs (checked) | Channels | Note |
|---|---|---|---|
| Unifonic | `unifonic.com`; `docs.unifonic.com/articles/api-documentation/send-message`; `sms-02-getting-started/` | SMS, WhatsApp, voice, auth | Sender IDs via Unifonic Cloud (KSA companies upload docs; others via support). Claims BSP status (**secondary-only**) |
| Taqnyat «تقنيات» | `taqnyat.sa`; `dev.taqnyat.sa/en/doc/sms/` | SMS, WhatsApp, Verify, voice, mail | Claims BSP and Meta Partner status (**secondary-only**). Hosts SMS compliance guide (`references/language/communication-defaults.md`) |
| Msegat «مسجات» | `msegat.com`; `msegat.docs.apiary.io` (from `msegat.com/en/api/`) | SMS, WhatsApp Business | No BSP claim seen. Reported 21:00 promo cut-off **unverified**. Apiary docs intermittently down |

Check each provider's CST licence and sender-ID process before launch (**verify**). Confirm
WhatsApp BSP status on Meta's solution-provider pages, not the vendor's own page; template and
opt-in rules are in `references/localization/digital-product-launch.md`.

### Maps and addresses

- Google Maps Platform coverage for Saudi Arabia (`developers.google.com/maps/coverage`, checked 13
  Nov 2026, **verify**): tiles, geocoding, traffic, driving and walking listed; JS 3D, biking and
  speed limits are not.
- Geocoding (`requests-geocoding`): `language=ar` sets the result language. To favour Saudi
  results use `region=sa`. To restrict results to Saudi Arabia use `components=country:SA`.
  Test addresses in both scripts.
- Geocode free text as a suggestion only; confirm with a map pin. Store pin, structured National
  Address and typed text separately (**inferred**). Search folding:
  `references/localization/search-and-discovery.md`.
- Authoritative National Address lookup: SPL API (`references/core/tools.md`); short address shape:
  `references/localization/fields/contact-and-address.md`. Its letter table is **not publicly documented**: do not decode
  locally.

### Phone validation libraries

Do not rely on `libphonenumber` metadata alone over the CST plan. Its SA mobile pattern (v9.0.44,
checked 27 Nov 2026) is `579[0-8]\d{5}|5(?:[013-689]\d|7[0-8])\d{6}`, rejecting `052` and
`05799…`. Use `5` + 8 digits for a Saudi mobile after removing the prefix (`references/localization/fields/contact-and-address.md`). Pin the library
version and update on allocation changes.

## Sources

[Sources for this guide](../citations/localization/developer-resources.md)
