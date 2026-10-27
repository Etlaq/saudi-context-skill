# Sources

Source precedence, labels and authorities. Each reference lists its sources; research record: `research/sources-and-research.md` (repo root).

## Defaults

- Look up regulated or current claims: law, regulation, government services, taxes, fees, licences, identity, telecom, payments, addresses, market size, prices, providers and consequential cultural claims.
- Classify consequential statements: verified fact (current authoritative source, within scope); domain requirement (sector, entity or workflow); product decision; default (reversible assumption); unknown (missing, stale or conflicting evidence). Keep unknowns marked; never fill them with stereotypes.
- Keep each claim's label wherever the claim is repeated:
  - **verify**: a regulated figure to re-check at the official source before use.
  - **unverified**: the official source could not be reached or does not confirm the claim.
  - **secondary-only**: supported only by news, vendors, libraries, law-firm summaries or other secondary sources.
  - **inferred**: derived here from a source, not stated by it.
  - **de facto**: common practice with no official basis. The National ID Luhn check is **de facto**.
  - **product default**: a shipped Saudi product's specification or review supplies the value or pattern, with no official source. Make it configurable. Research notes may call recommendations "**product default**"; relabel these inferred in references unless sourced from a shipped product.
  - **not publicly documented**: no public format exists; keep the field free text.
  - **[verify]**: a copy line whose naturalness a native Saudi copywriter should check; **[verify meter]** is the same for verse (`../language/poetry.md`).
  - **general knowledge**: widely known, not tied to a fetched source.
  - Evidence tiers [A] [D] [P] [W] for Arabic-style tells are defined in `../language/arabic-slop.md`.
- Keep de facto and secondary rules at their label; only an official source upgrades them.
- Apply the integration-claim rule (`../../SKILL.md`, default 7) to "approved" and "government-verified" claims, including Nusuk, Etimad, Nafath, Absher, ZATCA and SPL. Mocks, link-outs, login screens and redirects are not integrations.

## Decision guide

Source precedence, highest first:
1. the current Arabic legal instrument and the responsible authority's publication;
2. official regulator or government-service documentation;
3. provider documentation, for provider behaviour and eligibility;
4. international standards, for technical semantics;
5. high-quality independent research, for market interpretation;
6. structured local user research and practitioner evidence, for lived workflow (not law or universal culture).

If official Arabic and English differ, disclose it. The current official Arabic controls unless the authority says otherwise.

For every prescriptive claim, name its class: statute, regulation, circular, government-channel condition, provider contract, standard, common practice or product decision. State its entities, sectors, places and dates, and whether it is mandatory, recommended, transitional, inferred or unknown. Attribute channel-, sector- or provider-specific rules to that scope; avoid "Saudi requires".

Government sites may block automated fetching through a WAF or have TLS problems. Record failed attempts and try another page from the same authority. If none is reachable, label the claim unverified. Memory, social posts and vendor blogs cannot replace the official source.

## Core knowledge

### Where to look first

Starting points; verify current mandates and scope:

| Area | Authority |
|---|---|
| Personal data | SDAIA (National Data Governance Platform) |
| Banking, payments, the riyal sign | SAMA (and its Rulebook) |
| Insurance, including health insurance | Insurance Authority (regulator since Nov 2023; took over CHI's health-insurance mandate in Mar 2024). Older SAMA and CHI instruments may still apply |
| Tax, customs, e-invoicing | ZATCA |
| Telecom, numbering, cloud licensing | CST |
| Government digital channels, accessibility | DGA |
| National Address | SPL |
| Commerce, consumer protection, CR | Ministry of Commerce (MoC), Saudi Business Center |
| Employment, social insurance | Ministry of Human Resources and Social Development (HRSD), Qiwa, GOSI |
| Capital markets, listed companies, investment licences | CMA (consultations on Istitlaa), Saudi Exchange (market notices, foreign ownership report), Edaa |
| Food, drugs, cosmetics, medical devices | SFDA |
| Media, advertising, influencers | General Authority for Media Regulation (GAMR) |
| Hajj and Umrah | Ministry of Hajj and Umrah, Nusuk |
| Religious rulings (fatwa) | General Presidency of Scholarly Research and Ifta (alifta.gov.sa); not a legal source (`islam-in-practice.md`) |
| Laws and the official gazette | Bureau of Experts, Umm al-Qura gazette |
| Statistics | GASTAT |

## Check before delivering

- [ ] Vendor blogs and law-firm summaries carry secondary-source labels.
- [ ] Portals, login screens and API pages are pointers, not proof of access, an SLA or integration.
- [ ] Changing fees, thresholds, holiday dates and wave deadlines carry dates and re-check pointers.
- [ ] Source disagreements are recorded.

## Sources

Re-fetch laws, circulars, fees, thresholds, holiday dates, officeholders, provider support and statistics for every consequential use. This skill maps authorities and engineering questions; legal, tax and compliance opinions come from a licensed adviser.

- Bureau of Experts (intermittently unreachable from abroad, and it lags: it still listed the 2003 Copyright Law in Oct 2026; use uqn.gov.sa when they differ): https://laws.boe.gov.sa/ ; Umm al-Qura gazette: https://uqn.gov.sa/
- SDAIA data-protection platform: https://dgp.sdaia.gov.sa/wps/portal/pdp/home/
- SAMA Rulebook: https://rulebook.sama.gov.sa/en ; ZATCA: https://zatca.gov.sa/en/ ; CST: https://www.cst.gov.sa/en ; DGA: https://dga.gov.sa/en
- Insurance Authority: https://www.ia.gov.sa/en (FAQ: https://www.ia.gov.sa/en/help-and-supports/faqs)
- GASTAT: https://www.stats.gov.sa/en ; GAMR: https://gmedia.gov.sa/en ; Ministry of Hajj and Umrah: https://haj.gov.sa/en
