# Product research for Saudi apps

Turn an app or product brief into researched, traceable requirements. This file owns the method; the linked files own the Saudi facts it routes to. Launch checklist: `../localization/digital-product-launch.md`. Interviewing Saudi users: `marketing.md` (Research with Saudi users). Claim labels and source precedence: `../core/sources.md`.

## Defaults

1. **Normalize the brief first.** Record what is known (product, audience, geography, language, constraints, any existing prompt) and what is unknown. Ask only questions that change the business model, sensitive-data collection, regulated activity or the core journey; keep researching while they stay open.
2. **Research Saudi first, then GCC, then global.** Attempt Saudi coverage before any fallback and log why each fallback happened. Local-first is an order of investigation, not a preference for every local pattern.
3. **Never invent proof.** No invented competitors, customers, testimonials, market sizes, prices, partners or compliance claims. Use placeholders for facts the product owner must supply and flag them as unresolved.
4. **Keep unknowns as gates, not silent assumptions.** An unanswered question that changes the product stays a labelled conditional requirement, not a quietly picked default.
5. **Preserve the user's intent.** The output is a proposed build specification for review. Flag every change to the business model; keep the original brief recoverable.
6. **Search Arabic and English.** Translate the brief into query families in both languages; strip secrets, personal data, internal URLs and unpublished identifiers before public search. Record failed and blocked retrievals; many government sites block automated fetching (`../core/sources.md`, blocked sources).

## Decision guide

The question map. Investigate each dimension; mark what does not apply "not relevant, because…" rather than filling it with generic content:

- Customer segments and jobs; who fulfils or supplies.
- Problem frequency and existing alternatives, including offline ones.
- Demand signals and their limits (cautions below).
- Direct and adjacent competitors; benchmark grid below.
- Pricing and willingness-to-pay hypotheses.
- Acquisition and trust channels (channel facts: `marketing.md`).
- Local workflows, operations and fulfilment feasibility.
- Language, RTL and accessibility (`../localization/digital-product-launch.md`, Accessibility).
- Data and integration dependencies; which are proven and which assumed.
- Sector compliance questions, routed by activity (below).

Asking users directly (recruiting, moderation, language, consent): `marketing.md` (Research with Saudi users).

**Prioritize by decision impact.** Spend retrieval effort on facts that could change the MVP, data collection, the business model, payments or a launch constraint. One more example of a known pattern is worth less than resolving who fulfils the service.

**Stop rule.** Stop when every critical decision has relevant evidence or a documented unresolved status with a safe product consequence. A large source count does not excuse a missed critical question; a budget stop produces explicit gaps, not a claim of exhaustive research.

## Core knowledge

### Apply rules by activity

Classify the activity and data flow before adding requirements, then route:

- Checkout through a licensed PSP is not operating a payment service (`../sectors/fintech.md`); PSP roles and payment states: `sales-ecommerce.md` (Payment states).
- ZATCA e-invoicing binds the actual taxable invoicing context, not every app (`../compliance/tax-einvoicing.md`).
- Identity-grade checks (Nafath, National ID) only where the activity needs them (`../localization/digital-product-launch.md`, `../localization/forms-and-fields.md`).
- Data-transfer and residency analysis is conditional on the actual flow (`../compliance/data-protection.md`); there is no blanket residency rule.
- Sector obligations: the matching file under `../sectors/`.

An official service page or a provider's marketing does not establish that an API is public, that the product is eligible, or that a feature converts. A government portal is discovery, not API rights (`sales-ecommerce.md`, Buying centre and claims).

### Evidence types

Classify each claim for the reviewer:

| Type | Meaning | Consequence |
|---|---|---|
| Observation | Directly supported, scoped fact | May support a requirement |
| Inference | Interpretation connecting observations | Show assumptions and alternatives |
| Recommendation | Proposed product choice | State benefit, cost and validation |
| Unknown | Missing or conflicting evidence | Research, ask, constrain or defer |

Labels on repetition follow `../core/sources.md` (**verify**, **inferred**, **product default**, **unverified**, **secondary-only**); do not redefine them here. Resolve contradictions by scope: period, population, geography, definition, legal status. Keep competing claims with their scope instead of averaging incompatible figures.

### Market-evidence cautions

- National adoption, penetration and download counts are not this product's demand, TAM or willingness to pay. Size a segment from the user's own data or a scoped source (`marketing.md`; segmenting: `cultural-differences.md`).
- Survey figures describe stated behaviour of the sampled population; measured series describe events. Keep the two apart (`cultural-differences.md`, stated vs measured).
- A vendor's marketing supports a claim about what it advertises, not that a feature works.

### Saudi-first benchmarking

Pick references that solve a similar job for a similar user. Record per reference: market, customer, product model, the journey actually inspected, evidence date, access limits and why it is comparable. Do not invent local competitors to fill a quota; where no Saudi reference exists, say so and fall back to GCC then global with the reason logged. The Saudi app landscape as a starting list: `consumer-apps.md`.

| Dimension | Inspect | Output |
|---|---|---|
| Value and trust | Promise, proof, fees, support, policies | Adopt, adapt, reject or investigate |
| Core journey | Entry, choice, review, completion, recovery | Structure and state coverage |
| Language and UI | Arabic, RTL, labels, layout, accessibility | Localisation and interaction rules |
| Commercial flow | Pricing disclosure, payment, refund states | Conditional requirements and tradeoffs |
| Operations | Fulfilment, availability, cancellation | Feasibility and dependency questions |

Distinguish an observable feature from the reason it might work. A benchmark transfers as a hypothesis to test, not a rule.

### Blueprint before prompt

Convert findings into a buildable blueprint before writing any enhanced prompt:

- Roles, permissions, core entities and the main journey from first use to recovery, not only the home path.
- Screen or route inventory with navigation and completion criteria; name what is excluded from the MVP and why.
- State and copy per screen: `../localization/forms-and-fields.md` (State and copy inventory per screen).
- Integration boundaries with required credentials or eligibility; mocks stay labelled and no success response is fabricated.
- Content: terminology, tone and translation ownership. No invented testimonials, prices or compliance statements; use placeholders.

### Traceability

Each high-impact requirement traces to the normalized brief, a piece of evidence, an explicit user choice or a labelled hypothesis. Qualifiers sit next to the requirement they qualify, not in a closing disclaimer. A reviewer can accept, reject or revise each one.

## Check before delivering

- [ ] Known and unknown are listed; only business-model, sensitive-data, regulated-activity or core-journey questions were asked.
- [ ] Every market fact resolves to evidence or is removed; Saudi sources were tried first and every regional or global fallback has a logged reason.
- [ ] Rules were applied by the product's actual activity and data flow; no licensing, identity or invoicing requirement was added by default.
- [ ] Unresolved decisions appear as conditional gates with a safe consequence, not silent defaults.
- [ ] The business model is unchanged, or every change is flagged for the user's decision.
- [ ] No invented competitors, customers, numbers, prices or compliance claims; placeholders are flagged.
- [ ] Each screen names its states and copy inventory; mocks are labelled.

## Sources

Verify the product's actual obligations against the authorities named in `../core/sources.md` (which authority to check) and the current texts linked from each routed reference: SAMA via `../sectors/fintech.md`, ZATCA via `../compliance/tax-einvoicing.md`, SDAIA via `../compliance/data-protection.md`. This file defines a method, not market facts.

- Etlaq internal product-research specification v1.0 (26 Oct 2026), not public: the method here (normalize, question map, Saudi-first benchmarking, evidence types, blueprint, traceability).
