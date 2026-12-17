# Payment UX and integration

Checkout UX, `mada` on Apple Pay, BIN routing, 3DS2 RTL webviews, digital wallets and BNPL
payment states (November baseline, targeted checks 14 December 2026). Sources:
[payment UX citations](../citations/localization/payment-ux-and-integration.md).

Find provider documentation in [developer resources](developer-resources.md). Use
[sales and e-commerce](../business/sales-ecommerce.md) for payment states and Arabic checkout
labels. For SAMA and BNPL licensing, see [fintech](../sectors/fintech.md).

## Defaults

- **Put `'mada'` first in Apple Pay `supportedNetworks`** with `countryCode: 'SA'` and
  `currencyCode: 'SAR'` (**secondary-only**).
- **Route domestic `mada` BINs on local `mada` rails**, never through international credit rails
  (**secondary-only**).
- **Never mark an order paid from a client redirect or 3DS2 return.** Confirm via signed webhook or
  server-side fetch (`references/business/sales-ecommerce.md`).
- **Isolate card numbers, CVV, expiry and OTPs as `dir="ltr"`** inside RTL checkouts
  (`references/localization/arabic-ui.md`).
- **Check acquirer support before using auth/capture on `mada`.** Legacy setups treat `mada` as
  instant sale (**secondary-only**).

## Decision guide

| Method or flow | Implementation rule | Label |
|---|---|---|
| Apple Pay (`mada` + cards) | Set `countryCode: 'SA'`, `currencyCode: 'SAR'`, `supportedNetworks: ['mada', 'visa', 'masterCard', 'amex']` | **secondary-only** |
| Co-badged `mada` card entry | Detect `mada` BINs and route through a local PSP supporting `mada` rails | **secondary-only** |
| 3DS2 challenge webview | Render full-width responsive iframe/redirect; keep OTP inputs `dir="ltr"` | **inferred** |
| STC Bank / urpay | Funded by `mada` top-up or IBAN; customers pay via issued `mada`/Visa/Mastercard or Apple Pay | **secondary-only** |
| Tabby / Tamara (BNPL) | Use authorize/capture/refund webhooks; Tabby refunds require `Closed` status | **verify** |

## Core knowledge

### mada on Apple Pay

- Apple Pay on the Web supports `'mada'` in `supportedNetworks` from version 5 (Apple). For native code verify the SDK's network constants separately.
- Most `mada` cards are co-badged with Visa or Mastercard. On iOS 15.4+, macOS 12.3+ and
  watchOS 8.5+, Apple documents the first supported network as the preference for co-badged cards. List `'mada'` first for local preference (**inferred**). Confirm actual routing with the acquirer.
- Your Apple Pay Merchant ID must be configured for `SA`/`SAR` and paired with an acquirer or PSP
  supporting `mada` over Apple Pay (`references/localization/developer-resources.md`).

```javascript
const paymentRequest = {
  countryCode: 'SA',
  currencyCode: 'SAR',
  merchantCapabilities: ['supports3DS', 'supportsCredit', 'supportsDebit'],
  supportedNetworks: ['mada', 'visa', 'masterCard', 'amex'],
  total: { label: 'Store Name', amount: '100.00' },
};
```

### BIN routing and co-badged cards

- `mada` is operated by Saudi Payments under SAMA (**secondary-only**). Because `mada` cards carry
  Visa or Mastercard numbers, foreign or misconfigured gateways often route them over international
  card rails, raising fees and causing silent declines (**secondary-only**).
- Never hard-code static `mada` BIN prefixes in client code; let a SAMA-compliant PSP (Moyasar,
  Tap, HyperPay, PayTabs, Checkout.com) handle live BIN tables and routing (**inferred**).

### 3DS2 and RTL checkout UX

- 3DS2 strong customer authentication is enforced for online card transactions (**secondary-only**).
  Challenge flows display bank OTP or app-approval pages inside a webview or redirect.
- Never apply CSS transforms (`scaleX(-1)`) or `dir="rtl"` to third-party 3DS2 iframes; keep card
  PAN, expiry (`MM/YY`), CVV and OTP fields `dir="ltr"` (`references/localization/arabic-ui.md`).
- Keep Arabic checkout labels and VAT-inclusive totals per
  `references/business/sales-ecommerce.md`, and render SAR amounts with one component
  (`references/localization/arabic-ui.md`).

### Payment retries and refunds

- **Inferred implementation:** verify the provider event, deduplicate by provider, merchant account and event ID. Record each distinct capture once by its provider transaction ID. Atomically reserve fulfilment once per order (or planned fulfilment unit), independent of payment attempt. Reuse that key on dispatch retries. If two attempts both capture, retain both ledger entries and reconcile excess payment separately. On duplicate capture or a late authorization, reconcile with server state before changing the order. Never dispatch twice or regress a confirmed capture.
- Track each refund ID and amount. Pending and failed refunds do not reduce captured funds. A successful SAR 30 refund against SAR 100 captured leaves SAR 70 net. Replaying the same refund leaves SAR 70. Reconcile the credit note with [tax and invoicing](../compliance/tax-einvoicing.md). Keep bank posting separate from refund initiation.

### Digital wallets (STC Bank and urpay)

For provider identities see [consumer apps](../business/consumer-apps.md).

- **STC Bank** (formerly stc pay) is a SAMA-licensed digital bank; **urpay** is a
  SAMA-regulated electronic-money wallet (**secondary-only**, `references/sectors/fintech.md`).
- Both issue `mada` or co-badged physical/virtual cards and support Apple Pay, so standard `mada`
  and Apple Pay checkout accepts them without a separate wallet integration (**inferred**). Direct
  wallet buttons require checking each PSP's current support (**verify**).

### Tabby, Tamara and lifecycle states

- **Authorize vs capture:** verify with your PSP whether `mada` supports pre-authorization on your
  merchant account before building auth-then-capture flows (**secondary-only**).
- **BNPL states:** read Tabby's `Payment Processing` (**verify** capture), `Payment webhooks` /
  `Dispute webhooks` and `Refund a payment` (only `Closed` payments can be refunded); read Tamara's
  `Webhook Registration`, `Simplified Refund` and `Cancel an order`
  (`references/localization/developer-resources.md`).
- **Refund timelines:** credit-card refunds typically take 7–14 business days, while `mada`
  refunds return directly to the linked bank account faster (immediate notification to 1–3
  business days cited, **secondary-only**). Do not promise exact bank posting times in UI copy.

## Sources

[Sources for this guide](../citations/localization/payment-ux-and-integration.md)
