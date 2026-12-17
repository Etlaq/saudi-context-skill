# Developer platforms, shipping and SaaS

Shipping carriers and aggregators, Salla and Zid developer programmes, accounting/e-invoicing
SaaS, and open-source ZATCA packages. Broader API index: [developer resources](developer-resources.md).

Checked 13 Nov 2026 unless noted. Docs pages are pointers, not proof of an integration or rate
(`SKILL.md` default 7).

## Shipping carriers and aggregators

SPL, Aramex and SMSA publish shipping API documentation. Confirm the carrier’s onboarding, account credentials and contracted services before promising direct integration.

| Provider | For | Docs (SPL, Aramex, SMSA and Torod checked 27 Nov 2026) | Gotcha |
|---|---|---|---|
| SPL «سبل» (Saudi Post), shipping | Domestic and cross-border parcels | `splonline.com.sa/en/e-commerce-services`; SPL partner wiki, Getting Started with SPL APIs | SPL provides approved credentials to generate a bearer token. Separate from National Address API |
| SPL National Address API | Address lookup and validation | `references/core/tools.md` | Quota and price inconsistent across SPL pages; do not decode short addresses locally |
| Aramex | Shipments, labels, pickups, rates, tracking | Aramex Saudi developer solutions centre; Shipping Services API manual (PDF, XML) | Separate sandbox/prod credentials via sales contact (**secondary-only**, AfterShip). Two manual PDFs indexed; confirm current one |
| SMSA Express | Domestic courier | Official SOAP operation list and REST Swagger reference | SMSA documents shipment creation, labels and tracking. Confirm account credentials and enabled operations with SMSA (**verify**) |
| J&T Express (KSA) | Domestic courier | No official public developer portal found | Reached via aggregators (OTO) and WMS connectors (Anchanto); 2024 Salla agreement reported (**secondary-only**) |
| OTO | Aggregator (orders, prices, tracking, returns, webhooks) | OTO’s public Orders APIs article documents create and list operations under REST v2 | Package dimensions required for shipping options (**verify**). Free demo account (vendor claim) |
| Torod «طرود» | Shipping aggregator | Torod’s API Integration help article covers store integration and tracking notifications | Obtain test and live credentials through Torod. **Verify** current carriers, quotas and contract rates. |

- Pick an aggregator when the merchant needs several carriers or COD reconciliation; integrate
  directly when a single carrier handles most shipments on better terms (**inferred**).
- Store the carrier's AWB/tracking number and raw status alongside your normalised status; carriers
  name statuses differently (**inferred**). Delivery promises and COD fee display:
  `references/business/sales-ecommerce.md`.

## E-commerce platform developer programmes

| Platform | Docs (checked 13 Nov 2026) | What to read | Gotcha |
|---|---|---|---|
| Salla «سلة» | `docs.salla.dev` (index: `docs.salla.dev/llms.txt`) | Authorization (OAuth 2.0), Salla Webhooks (signature/token check), Merchant APIs (Orders, Products, Customers, Shipping, Shipments), Twilight, Embedded SDK | Needs verified Salla Partners account; scopes chosen in Partners Portal (**secondary-only**). Check carriers Salla already connects (e.g. SMSA). Whether Salla issues merchant ZATCA Phase 2 invoices is **unverified**: check help centre and store settings |
| Zid «زد» | `docs.zid.sa` (`docs.zid.sa/llms.txt`); `help-partner.zid.sa` | Authorization (OAuth 2.0 auth-code), Overview to Zid Apps, Create your First App | Public, private and shipping apps. **Shipping and fulfilment apps must be public**; private apps need Pro/Enterprise or API Access. Public apps need partnership agreement and Zid review. Keep client secret server-side |

Verify every webhook signature and re-fetch the order from the API before acting
(`references/business/sales-ecommerce.md`). Decide whether the platform or accounting tool issues
the ZATCA invoice before syncing orders, so one sale is never invoiced twice (**inferred**).

## Accounting and e-invoicing SaaS (SMEs)

SMEs commonly issue ZATCA invoices from accounting SaaS. ZATCA's Solution Providers Directory is
"an indicative list", "non-legally binding" and "not considered as an approval by ZATCA"; entries
did not load on 13 Nov 2026, so **no product below is confirmed as listed** (vendor claims only).
Phase 2 rules, CSID onboarding and SDK: `references/compliance/tax-einvoicing.md`.

| Product | API docs | Note |
|---|---|---|
| Qoyod «قيود» | `apidoc.qoyod.com` (from `qoyod.com/en/api-integrations/`) | API v2.0, `API-KEY` header. Page says free on paid plans and "Pro plan and above": confirm tier. Claims ZATCA Phase 2 certification (vendor) |
| Wafeq «وافق» | `developer.wafeq.com` (readme.io) | Private API key or multi-customer OAuth. Invoice, credit-note and simplified-invoice report endpoints; standalone guide. No sandbox or clearance docs seen |
| Daftra «دفترة» | No official developer docs found | Claims ZATCA approval for both phases (vendor) |
| Zoho Books (KSA) | `zoho.com/sa/books/help/e-invoicing/` | Claims ZATCA-approved Phase 2 with real-time Fatoora push and Saudi data centres (vendor) |

Before calling a product "ZATCA-listed", open the directory and match the registered entity name.
Listing is not required for compliance; the configuration must meet the rules
(`references/compliance/tax-einvoicing.md`).

## E-invoicing packages

For the ZATCA SDK, validator and sandbox, see [tax and e-invoicing](../compliance/tax-einvoicing.md).
Open-source packages: `SallaApp/ZATCA` (PHP, MIT, "unofficial", QR generation) and
`wes4m/zatca-xml-js` (TypeScript, MIT, last push Mar 2024), neither verified against the current
ZATCA spec (**unverified**). Run their output through the official SDK validator before use.

## Sources

[Sources for this guide](../citations/localization/developer-platforms-and-shipping.md)
