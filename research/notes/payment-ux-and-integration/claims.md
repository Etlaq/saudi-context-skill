# Claim register: payment UX and integration (2026-11-27)

Guide: `skills/saudi-context/references/localization/payment-ux-and-integration.md`. Accessed
2026-11-27.

| # | Claim | Source | Document date | Status |
|---|---|---|---|---|
| 1 | Apple Pay JS `supportedNetworks` uses `'mada'` (Apple Pay v5+), with `countryCode: 'SA'` and `currencyCode: 'SAR'` | Search summary citing `developer.apple.com`, `moyasar.com` (`applepaypaymentrequest/1916122-supportednetworks` returned 404) | not seen | **secondary-only** |
| 2 | On iOS 15.4+ / macOS 12.3+ / watchOS 8.5+, order in `supportedNetworks` matters for co-badged cards (place `'mada'` first to prioritise local debit) | Search summary citing `developer.apple.com` | not seen | **secondary-only** |
| 3 | Most mada cards are co-badged with Visa or Mastercard; foreign/misconfigured gateways can misroute local debit over international rails unless BIN-routed to mada | Search summaries citing `hyperpay.com`, `gocashlabs.com`, `yourmahbub.com` | not seen | **secondary-only** |
| 4 | 3DS2 strong customer authentication is enforced for online card payments in KSA; gateways must handle challenge/OTP/biometric flows | Search summary citing `iwesabe.com` | not seen | **secondary-only** |
| 5 | mada pre-auth/capture support varies by acquirer (legacy setups treat mada as instant sale); mada refunds return directly to the debit bank account (faster than 7–14 business days for credit cards) | Search summaries citing `hyperpay.com`, `origami.sa` | not seen | **secondary-only** |
| 6 | STC Bank (formerly stc pay) is a SAMA-licensed digital bank; urpay is a Neoleap/SNB-backed digital wallet regulated by SAMA; both issue mada/co-badged cards and support Apple Pay | Search summaries citing `apple.com`, `urpay.com.sa`, `saudilifeguide.org`; STC Bank status also in `business/sales-ecommerce.md` | not seen | **secondary-only** |
| 7 | PSP docs (Moyasar, Tap, HyperPay, PayTabs, Checkout.com, Tabby, Tamara) and webhook-as-truth rule | `localization/developer-resources.md`, `business/sales-ecommerce.md` | 24 Oct 2026 | as labelled there |
| 8 | Tabby Refund requires Closed payment status; Tamara has Simplified Refund and Cancel order; mada/BNPL licensing status | `localization/developer-resources.md`, `sectors/fintech.md` | 24 Oct 2026 | as labelled there |
