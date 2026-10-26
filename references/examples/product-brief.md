# Example: product brief for a home-maintenance booking app

A worked pass of `../business/product-research.md` on one brief: normalized brief, the questions that matter, a question map, an evidence-to-decision trace and a compiled build-prompt excerpt. It shows method, not findings.

> **Pattern: adapt, don't copy.** The name «سند» (Sanad) is invented. Demand, competitors, pricing and the operating model are unresolved on purpose: they are the gates a real run closes. No Arabic line is final copy; a Saudi reviewer checks each [verify].

**Rules applied**
- Normalize, question map, Saudi-first benchmarking, rules by activity, evidence types, traceability: [../business/product-research.md](../business/product-research.md)
- Field minimisation, address components, ask-late: [../localization/forms-and-fields.md](../localization/forms-and-fields.md), [../localization/fields/contact-and-address.md](../localization/fields/contact-and-address.md)
- State and copy per screen: [../localization/forms-and-fields.md](../localization/forms-and-fields.md) (State and copy inventory per screen)
- RTL, riyal sign, honest states: [../localization/arabic-ui.md](../localization/arabic-ui.md)
- Payment roles and states: [../business/sales-ecommerce.md](../business/sales-ecommerce.md) (Payment states); provider docs: [../localization/developer-resources.md](../localization/developer-resources.md)
- Field privacy and residency: [../compliance/data-protection.md](../compliance/data-protection.md)
- UI register: [../language/dialects.md](../language/dialects.md); slop pass: [../language/arabic-slop.md](../language/arabic-slop.md)

## Input brief

"Build an Arabic app to book home maintenance services in Riyadh."

## Normalized brief

| Known | Unknown |
|---|---|
| Consumer booking for services at the home | One operator with own crews, or a marketplace of providers? |
| Riyadh only | Who fulfils the work; who is the seller of record? |
| Arabic first; English possible later | Instant confirmation, or request-then-confirm? |
| | Pay in the app, on completion, or either? |
| | Fixed price list, or provider quotes? |

Questions that change the build (ask only these):
1. Who fulfils the service: the company, named partners or an open marketplace? Changes roles, entities and liability.
2. Is a booking confirmed instantly or after provider acceptance? Changes the state machine.
3. Does the user pay in the app or on completion? Changes checkout, PSP onboarding and refunds.
4. Who is the seller of record? Changes invoice duties (`../compliance/tax-einvoicing.md`).
5. Do providers see customer identity, or only the booking? Changes data collection (`../compliance/data-protection.md`).

Skip what changes nothing structural: branding, the exact service list, launch date.

## Question map excerpt

| Dimension | Status |
|---|---|
| Segments and jobs | Open: tenant vs owner, single vs family home; needs research |
| Existing alternatives | Open: direct calls and WhatsApp bookings are plausible competitors; confirm, don't assume |
| Competitors | Open: Saudi-first benchmarking (`../business/product-research.md`); starting categories in `../business/consumer-apps.md`. No names until inspected |
| Pricing model | Unknown: fixed list vs provider quotes; tied to the fulfilment answer (question 1) |
| Acquisition and trust | Open: follows the audience decision |
| Language and UI | Default resolved: Arabic-first RTL, tested states (`../localization/arabic-ui.md`; `../localization/digital-product-launch.md`, Accessibility) |
| Data and integrations | Partial: address needs SPL components or a map pin; payment and identity stay conditional |
| Sector compliance | Routed by activity: consumer services baseline; e-invoicing only if the app is seller of record; no payment-service or Nafath requirement |
| Loyalty, B2B, tenders | Not relevant: consumer MVP has no points scheme, business accounts or tenders; revisit if the model changes |

## Evidence-to-decision trace

| Evidence or status | Decision | Validation |
|---|---|---|
| Arabic-first default; RTL rules in `../localization/arabic-ui.md` | Semantic RTL; phone and booking references isolated LTR | Arabic screenshots, keyboard and screen-reader pass |
| Minimisation (`../compliance/data-protection.md`) | Collect mobile + OTP, name, service, address, slot; no National ID, no location history | Field-by-field purpose review |
| Review-before-confirm pattern | Editable summary of service, address, slot and price before confirm | User corrects a booking in tests |
| Payment model unresolved | Exclude checkout from the MVP until question 3 is answered; keep the conditional branch below | Product-owner decision, then provider sandbox test |
| Demand and competitors unresolved | No demand, share or rival claims in the spec; category research gate before positioning | Evidence attached, or the gap stays open |

## Compiled build-prompt excerpt

> Build an Arabic-first booking flow for home maintenance in Riyadh. Preserve the confirmed fulfilment model. Screens: service choice, slot picker, address (short address or SPL components plus map pin), editable review, confirmation, booking status, cancellation and support.
>
> Specify every screen's states: empty, loading, slot unavailable, validation error, submission failure, permission denied, interrupted and retry. Only a backend or provider confirmation marks a booking confirmed (`../localization/arabic-ui.md`, Honest states).
>
> Copy inventory per screen: title, one-line explanation, CTA, labels, hints, errors, empty state, confirmation and support route, in Arabic with English where in scope. CTA: «تأكيد الحجز» [verify]. Submission failure: «تعذّر إرسال الطلب. تحقّق من الاتصال وأعد المحاولة.» [verify]
>
> Where a price is shown it is VAT-inclusive with the riyal sign. Promise no arrival or response time the operator has not committed to.
>
> Conditional payment branch (only if in-app payment is confirmed): checkout through a licensed PSP the product owner chooses; states, server-side confirmation and refunds per `../business/sales-ecommerce.md` (Payment states); provider sandbox and docs per `../localization/developer-resources.md`. No wallet, stored value or payouts; those are regulated activities (`../sectors/fintech.md`).
>
> Out of MVP scope, deferred not removed: provider marketplace tooling, public ratings, loyalty, English UI.

## What stays open

Fulfilment model, payment timing, seller of record, provider identity checks, demand, competitors and pricing remain gates. A real run researches the Saudi category first, records each benchmark's journey and date, and keeps every unresolved item a labelled conditional, never a silent default.
