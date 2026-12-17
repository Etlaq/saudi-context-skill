# Example: product brief for a home-maintenance booking app

A home repair can start with a tenant reporting a leak or a property manager arranging access to several flats. The address tells you where the job is. It does not tell you who can approve a quote.

This example uses `references/business/product-research.md` to turn a one-sentence request into a booking flow. It reports no research findings.

> «سند» (Sanad) is fictional. The brief leaves demand, competitors, pricing and the operating model open for research. No Arabic line is final copy. Ask a Saudi reviewer to check each one [verify].

**Rules applied**
- Normalize, question map, Saudi-first benchmarking, rules by activity, evidence types, traceability: [../business/product-research.md](../business/product-research.md)
- Field minimisation, address components, ask-late: [../localization/forms-and-fields.md](../localization/forms-and-fields.md), [../localization/fields/contact-and-address.md](../localization/fields/contact-and-address.md)
- State and copy per screen: [../localization/forms-validation-and-ux.md](../localization/forms-validation-and-ux.md) (Screen state and copy inventory)
- RTL, riyal sign, honest states: [../localization/arabic-ui.md](../localization/arabic-ui.md)
- Payment roles and states: [../business/sales-ecommerce.md](../business/sales-ecommerce.md) (Payment states); provider docs: [../localization/developer-resources.md](../localization/developer-resources.md)
- Field privacy and residency: [../compliance/data-protection.md](../compliance/data-protection.md)
- UI register: [../language/dialects.md](../language/dialects.md); slop pass: [../language/arabic-slop.md](../language/arabic-slop.md)

## Input brief

"Plan an app for booking home maintenance in Riyadh."

## Normalized brief

| Known | Unknown |
|---|---|
| Home maintenance bookings | Who orders, approves, pays and grants access? |
| Riyadh | Who fulfils the work and who is the seller of record? |
| App | Which platforms and languages at launch? Instant confirmation or a request? |
| | Pay in the app, on completion, or either? |
| | Fixed price list, or provider quotes? |

Start with the decisions that change this build. Branding, the exact service list and the launch date can wait.

| Question | What the answer determines |
|---|---|
| Who books the visit? | A household might book directly. A property manager might choose a unit and request access from its occupant. Confirm before adding approval steps. |
| Who fulfils the service, the company, named partners or providers in an open marketplace? | Roles, entities and liability |
| Is a booking confirmed instantly or after provider acceptance? | Booking states and transitions |
| Does the user pay in the app or on completion? | Checkout, PSP onboarding and refunds |
| Who sells the repair and who charges any platform fee? | Check supplier roles, including possible deemed supply, and whether e-invoicing applies to each transaction (`references/compliance/tax-einvoicing.md`) |
| Do providers see customer identity or only the booking? | Data collection (`references/compliance/data-protection.md`) |

## Question map excerpt

| Dimension | Status |
|---|---|
| Segments and jobs | Open. Compare direct household bookings with work orders placed for someone else. |
| Existing alternatives | Open: direct calls and WhatsApp bookings are plausible competitors; confirm, don't assume |
| Competitors | Open: Saudi-first benchmarking (`references/business/product-research.md`); starting categories in `references/business/consumer-apps.md`. No names until inspected |
| Pricing model | Unknown: fixed list vs provider quotes; confirm who sets the price |
| Acquisition and trust | Open: follows the audience decision |
| Language and UI | Proposed starting point pending audience research. Arabic RTL with tested states (`references/localization/arabic-ui.md`; `references/localization/digital-product-launch.md`, Accessibility) |
| Data and integrations | Partial: address needs SPL components or a map pin; payment and identity stay conditional |
| Sector compliance | Check the parties and activities. Assess invoicing separately for the repair and any platform fee. Avoid assuming payment-service or identity requirements. |
| Loyalty, B2B, tenders | Business accounts depend on the buyer. No evidence yet for loyalty or tenders. |

## Worked marketplace branch

Suppose a provider performs the repair and the platform charges the provider a commission.
Use the [payment roles](../business/sales-ecommerce.md#payment-states) to check the contracts
and [invoicing rules](../compliance/tax-einvoicing.md) before choosing a checkout flow.

| Item | Decision to confirm |
|---|---|
| Repair | Identify the customer and supplier, including whether the platform is a deemed supplier. Verify who must issue the invoice. |
| Commission | Confirm who supplies the platform service, who pays the fee and who invoices it. |
| Cancellation | Check which charges reverse, who refunds each amount, and which original invoices need credit notes. |

Keep unresolved roles open even when one PSP collects the entire payment.

## One possible branch for a household booking

Suppose the resident orders and pays directly, the operator supports Arabic, and the quoted consumer price includes VAT. These are assumptions for the example below. Confirm them before using this branch.

| Evidence or status | Decision | Validation |
|---|---|---|
| Arabic-first default; RTL rules in `references/localization/arabic-ui.md` | Semantic RTL; phone and booking references isolated LTR | Arabic screenshots, keyboard and screen-reader pass |
| Minimisation (`references/compliance/data-protection.md`) | Collect mobile + OTP, name, service, address, slot; no National ID, no location history | Field-by-field purpose review |
| Review-before-confirm pattern | Editable summary of service, address, slot and price before confirm | User corrects a booking in tests |
| Payment model unresolved | Exclude checkout from the MVP until payment timing is known; keep the conditional branch below | Product-owner decision, then provider sandbox test |
| Demand and competitors unresolved | No demand, share or rival claims in the spec; category research gate before positioning | Evidence attached, or the gap stays open |

## Sample build prompt

> Build the Arabic booking experience for a Riyadh home maintenance service. A resident
> has picked a time and notices the address is wrong. Let them correct it and review the
> service, address, slot and VAT-inclusive price in riyals before confirming.
>
> Support a short address or SPL components with a map pin. If location access is denied,
> keep manual entry available. If the slot disappears, help the resident choose another
> without retyping the address. Distinguish a timetable still loading from a day with no
> appointments. Explain a service outage separately. Keep validation errors by the field.
> For a fixed price, show the total before booking. For quotes, let the resident request a price and approve it before committing. Use the wording below only at the booking step.
>
> Use «تأكيد الحجز» [verify] for direct booking or «إرسال طلب الحجز» [verify] if a provider
> must still accept. If submission never reached the service, offer a safe retry.
> If the connection drops after sending, check the original request before asking the
> resident to submit again. Only the backend or provider can confirm a booking.
> Make status, cancellation and support easy to find.
>
> Show VAT-inclusive prices with the [riyal sign](../localization/arabic-ui.md#saudi-riyal-sign)
> wherever a price appears. Promise only arrival or response times the operator has committed to.
>
> Add checkout only if in-app payment is confirmed. Use a licensed PSP chosen by the product owner. Follow `references/business/sales-ecommerce.md` (Payment states) for states, server-side confirmation and refunds. Use `references/localization/developer-resources.md` for the provider sandbox and documentation. Keep operating a wallet, holding customer funds or running a payout service out of scope pending separate review (`references/sectors/fintech.md`).
>
> Confirm which languages and provider tools are needed at launch. Leave loyalty and public ratings for later unless the brief depends on them.

## What stays open across branches

Research the Saudi market for this service first. For each competitor you benchmark, record the user journey and date. In a marketplace plan, say who sells the repair, whether the platform could be a deemed supplier, and who charges any commission. Check invoicing applicability separately for each supply, even if one checkout collects both. Label any unresolved assumptions about fulfilment, payment timing, seller of record, provider identity checks, demand, competitors and pricing. Keep the corresponding decisions conditional.
