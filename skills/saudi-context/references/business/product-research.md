# Product research for Saudi apps

Use this guide to turn a Saudi app brief into requirements a product team can review. Launch checklist: `references/localization/digital-product-launch.md`. Claim labels and source precedence: `references/core/sources.md`.

## Defaults

1. **Read the brief.** Keep the original wording. For each known fact, point to the words that establish it. Separate design choices and open questions. Who uses the service, who orders it and who pays? These can be different people. Ask only what changes the business model, privacy, regulated activity or core journey. Keep researching while answers are pending.
2. **Research Saudi first, then GCC, then global.** If Saudi sources leave gaps, explain each time you turn to another market. Starting locally does not make every local pattern a good fit.
3. **Never invent proof.** No invented competitors, customers, testimonials, market sizes, prices, partners or compliance claims. Use placeholders for facts the product owner must supply and flag them as unresolved.
4. **Show where a decision changes the build.** For example, if the brief leaves payment timing open, describe what changes at checkout for each option.
5. **Preserve the user's intent.** The output is a proposed build specification for review. Flag every change to the business model; keep the original brief recoverable.
6. **Search Arabic and English.** Prepare search terms for each question in both languages. Remove secrets, personal data, internal URLs and unpublished identifiers before searching publicly. Record failed and blocked retrievals; many government sites block automated fetching (`references/core/sources.md`, Decision guide).

## Decision guide

Research questions (log a brief reason for any skipped topic):

- Customer segments and jobs. If the buyer is unclear, compare two plausible buyers and show where the flow changes. Identify the supplier.
- Problem frequency and existing alternatives, including offline ones.
- Demand signals and their limits (cautions below).
- Direct and adjacent competitors; benchmark grid below.
- Pricing and willingness-to-pay hypotheses.
- Acquisition and trust channels (channel facts: `references/business/marketing.md`).
- Local workflows, operations and fulfilment feasibility.
- Language, RTL and accessibility (`references/localization/digital-product-launch.md`, Accessibility).
- Data and integration dependencies; which are proven and which assumed.
- Sector compliance questions, routed by activity (below).

Asking users directly (recruiting, moderation, language, consent): `references/business/marketing.md` (Research with Saudi users).

**Prioritise facts that could change the MVP, data collection, business model, payments or launch constraints.**

**When to stop.** For each critical decision, provide evidence or mark it unresolved and explain how to proceed safely. Do not silently choose a default. If the budget runs out, list the gaps and avoid claiming complete coverage.

## Core knowledge

### Apply rules by activity

Classify the activity and data flow before adding requirements, then route:

- Checkout through a licensed PSP is not operating a payment service (`references/sectors/fintech.md`); PSP roles and payment states: `references/business/sales-ecommerce.md` (Payment states).
- Check whether ZATCA e-invoicing applies to each transaction (`references/compliance/tax-einvoicing.md`). Making an app alone does not establish an invoicing duty.
- For a marketplace, follow the [supplier and fee checks](sales-ecommerce.md), including possible deemed supply.
- Identity-grade checks (Nafath, National ID) only where the activity needs them (`references/localization/digital-product-launch.md`, `references/localization/forms-and-fields.md`).
- Data-transfer and residency analysis is conditional on the actual flow (`references/compliance/data-protection.md`); there is no blanket residency rule.
- Sector obligations: the matching file under `references/sectors/`.

An official service page or a provider's marketing does not establish that an API is public, that the product is eligible, or that a feature works or converts. A government portal is discovery, not API rights (`references/business/b2b-b2g-sales.md`, Buying centre and claims).

### Evidence types

Classify each claim for the reviewer:

| Type | Meaning | Consequence |
|---|---|---|
| Observation | Directly supported, scoped fact | May support a requirement |
| Inference | Interpretation connecting observations | Show assumptions and alternatives |
| Recommendation | Proposed product choice | State benefit, cost and validation |
| Unknown | Missing or conflicting evidence | Research, ask, constrain or defer |

Labels on repetition follow `references/core/sources.md` (**verify**, **inferred**, **product default**, **unverified**, **secondary-only**); do not redefine them here. Resolve contradictions by scope: period, population, geography, definition, legal status. Keep competing claims with their scope instead of averaging incompatible figures.

### Market-evidence cautions

- National adoption, penetration and download counts are not this product's demand, TAM or willingness to pay. Size a segment from the user's own data or a scoped source (`references/business/marketing.md`; segmenting: `references/business/cultural-differences.md`).
- Survey figures describe stated behaviour of the sampled population; measured series describe events. Keep the two apart (`references/business/cultural-differences.md`, stated vs measured).

### Saudi-first benchmarking

Pick references that solve a similar job for a similar user. Record per reference: market, customer, product model, the journey actually inspected, evidence date, access limits and why it is comparable. Do not invent local competitors to fill a quota; where no Saudi reference exists, say so and fall back to GCC then global with the reason logged. Starting list of Saudi apps: `references/business/consumer-apps.md`.

| Dimension | Inspect | Output |
|---|---|---|
| Value and trust | Promise, proof, fees, support, policies | Adopt, adapt, reject or investigate |
| Core journey | Entry, choice, review, completion, recovery | Structure and state coverage |
| Language and UI | Arabic, RTL, labels, layout, accessibility | Localisation and interaction rules |
| Commercial flow | Pricing disclosure, payment, refund states | Conditional requirements and tradeoffs |
| Operations | Fulfilment, availability, cancellation | Feasibility and dependency questions |

Test a benchmarked feature as a hypothesis rather than importing it as a rule.

### Writing the build prompt

Say what the person is trying to finish, which material or data exists and how to tell
when the task has worked. A brief can describe a difficult moment in a single sentence.

> A dispatcher in Dammam gets a revised arrival time while assigning a driver. Let them see
> which trip changed and keep the assignment they were editing.

Name the records people act on and who can change them. Preserve required routes, roles, permissions and exclusions. Keep established terms and voice. Mark provisional copy where it could be mistaken for a fact. Leave screen boundaries open
where the team can still choose them. For visual work, see [design prompts](../localization/interface-design.md#writing-a-design-prompt).

Specify any [recovery behavior and wording](../localization/forms-validation-and-ux.md#state-and-copy-inventory-per-screen)
that affects the outcome. Name the owner of translations and the integration requirements,
including eligibility and credentials. Label mocks and unresolved assumptions. Never invent a
successful response, testimonial, price or compliance claim.

### Traceability

Each high-impact requirement traces to the normalized brief, a piece of evidence, an explicit user choice or a labelled hypothesis. Qualifiers sit next to the requirement they qualify, not in a closing disclaimer. A reviewer can accept, reject or revise each one.

## Sources

[Sources for this guide](../citations/business/product-research.md)
