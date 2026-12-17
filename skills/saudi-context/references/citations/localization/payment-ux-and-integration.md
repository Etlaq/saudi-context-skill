# Sources: Payment UX and integration

Open these sources only to verify or cite a claim in `references/localization/payment-ux-and-integration.md`. Claim register: (repository only, `research/notes/payment-ux-and-integration/claims.md`). Accessed
2026-11-27.

## Access log

- `developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest/1916122-supportednetworks`:
  HTTP 404 on 2026-11-27.

## Secondary-only (search summaries, not verified at the primary page)

- Local `SA`/`SAR` setup and routing practice per PSP summaries. Verify the merchant contract.
- `mada` co-badged BIN routing, 3DS2 mandate, pre-auth caveats and refund timing vs credit cards:
  search summaries citing `hyperpay.com`, `gocashlabs.com`, `iwesabe.com`, `origami.sa`.
- STC Bank (formerly stc pay) and urpay `mada`/Apple Pay card issuance: search
  summaries citing `apple.com`, `urpay.com.sa`, `saudilifeguide.org`.

## Inherited from sibling guides

- PSP doc URLs, Tabby `Closed` refund rule and Tamara endpoints:
  `references/localization/developer-resources.md`.
- Payment state truth, Arabic checkout labels and VAT display:
  `references/business/sales-ecommerce.md`.
- `mada`, BNPL licensing and STC Bank status: `references/sectors/fintech.md`.
- RTL/LTR input isolation and riyal sign rendering: `references/localization/arabic-ui.md`.

## Targeted checks, 14 Dec 2026

- [Apple's web network list](https://developer.apple.com/documentation/applepayontheweb/supported-networks) lists mada from version 5. [Apple's network ordering](https://developer.apple.com/documentation/applepayontheweb/applepayrequest/supportednetworks) establishes preference on supported systems. Settlement routing still needs PSP confirmation.
- [urpay privacy policy](https://www.urpay.com.sa/en/privacy) names Global Digital Financial Solutions. [Al Rajhi's report](https://alrajhibank.com.sa/ir25/business_in_perspective/subsidiaries/neoleap.html) describes neoleap integration.
- Event replay, reconciliation and refund examples are **inferred** engineering recommendations. Use the selected provider's event IDs, states and verification protocol.

17 Dec 2026. The [Apple documentation data](https://developer.apple.com/tutorials/data/documentation/applepayontheweb/supported-networks.json) **verified** the mada entry at version 5. This table alone gives no ordering rule.

14 Dec 2026 · [Stripe duplicate event handling](https://docs.stripe.com/webhooks#handle-duplicate-events) illustrates delivery semantics for one provider. Order-level fulfilment and ledger rules are **inferred** design guidance. Verify each PSP’s identifiers and refund lifecycle.
