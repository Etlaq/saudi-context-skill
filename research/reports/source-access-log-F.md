# Source access log F (localization files)

Fetch and access notes moved out of `references/localization/` so the references keep only citations. Each citation and URL stays in its reference file.

## references/localization/developer-resources.md

- Provider, library and font URLs: checked 24 Oct 2026, HTTP 200 unless noted below; source-specific follow-ups are dated in the file's Sources, and not every URL was re-fetched.
- Payment providers: each docs root was fetched. HyperPay and PayTabs returned 404 for `llms.txt`.
- PayTabs portal (https://docs.paytabs.com): client-rendered; a static fetch showed no mada, Apple Pay, refund or IPN pages, so topic pages could not be confirmed.
- Msegat: the FAQ host did not resolve on 25 Oct 2026 (source of the unverified 21:00 promotional cut-off). msegat.docs.apiary.io returned 502, then 200 seconds later.
- Google Maps Platform coverage page: fetched 24 Oct 2026.
- 29lt.com: Cloudflare 403 on 24 Oct 2026; 29LT licence terms unverified.
- `open.data.gov.sa`: "Request Rejected" (WAF) from outside KSA on 24 Oct 2026.
- ZATCA SDK download page: HTTP 200, but its content could not be extracted.
- Gemini 4 Argon and legacy Gemini 2.5 model pages (26 Oct 2026): checked through indexed vendor text.
- BALSAM and OALL leaderboards: readable on 26 Oct 2026.

## references/localization/fields/business-and-money.md

- SAMA Arabic licensed-banks register: official indexed text checked 25 Oct 2026; direct fetch timed out.
- SWIFT IBAN registry: SWIFT itself unreachable; the layout was read from the registry mirror (secondary).

## references/localization/fields/contact-and-address.md

- my.gov.sa emergency directory: blocked from abroad.
- National Address API developer documentation (api.address.gov.sa): indexed 25 Oct 2026.

## references/localization/digital-product-launch.md

- Rights of Persons with Disabilities Law: text checked in HRSD's official copy and the gazette on 25 Oct 2026.
