# Sources

Source precedence, claim labels, which authority to check. Each reference lists its own sources; the research record is `research/sources-and-research.md` (repo root).

## Defaults

- Retrieve regulated or current claims rather than recalling them: law, regulation, government services, taxes, fees, licences, identity, telecom, payments, addresses, market size, prices, providers and consequential cultural claims.
- Classify every consequential statement into one of five classes: verified fact (a current authoritative source, within its scope); domain requirement (applies because of the sector, entity or workflow); product decision; default (a reversible starter assumption); unknown (missing, stale or conflicting evidence: leave it marked unknown rather than filling it with a stereotype).
- Keep each claim's label wherever the claim is repeated:
  - **verify**: a regulated figure to re-check against the official source before relying on it.
  - **unverified**: the official source could not be reached or does not confirm the claim.
  - **secondary-only**: supported only by secondary sources (news, vendors, libraries, law-firm summaries).
  - **inferred**: derived here from a source, not stated by it.
  - **de facto**: common practice with no official basis. The National ID Luhn check is de facto.
  - **product default**: a value or pattern taken from a shipped Saudi product's specification or review, with no official source. Treat it as a starting point and make it a setting. Research notes sometimes tag a researcher's recommendation "product default"; when promoting it into a reference, relabel it inferred unless a shipped product is the source.
  - **not publicly documented**: no public format exists; keep the field free text.
  - **[verify]**: a copy line whose naturalness a native Saudi copywriter should check; **[verify meter]** is the same for verse (`../language/poetry.md`).
  - **general knowledge**: widely known, not tied to a fetched source.
  - Evidence tiers [A] [D] [P] [W] for Arabic-style tells are defined in `../language/arabic-slop.md`.
- Keep de facto and secondary rules at their label; only an official source upgrades them.
- The integration-claim rule (`../../SKILL.md`, default 7) also covers "approved" and "government-verified", and Nusuk and Etimad as well as Nafath, Absher, ZATCA and SPL. A mock, link-out, login screen or redirect is not an integration.

## Decision guide

Source precedence, highest first:
1. the current Arabic legal instrument and the responsible authority's publication;
2. official regulator or government-service documentation;
3. provider documentation, for provider behaviour and eligibility;
4. international standards, for technical semantics;
5. high-quality independent research, for market interpretation;
6. structured local user research and practitioner evidence, for lived workflow (not law or universal culture).

If official Arabic and English differ, treat the current official Arabic text as controlling unless the authority says otherwise, and disclose the mismatch.

Scope test for every prescriptive claim: what class is it (statute, regulation, circular, government-channel condition, provider contract, standard, common practice, product decision)? Which entities, sectors, places and dates does it cover? Is it mandatory, recommended, transitional, inferred or unknown? When a source covers one channel, sector or provider, attribute the claim to that scope instead of writing "Saudi requires".

Blocked sources: many government sites block automated fetching, sit behind a WAF or have TLS problems. Record the attempt and look for another official page from the same authority. If none is reachable, label the claim unverified; model memory, social posts and vendor blogs do not stand in for the official source.

## Core knowledge

### Where to look first

Starting points, not exhaustive; verify each one's current mandate and scope:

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

- [ ] Vendor blogs and law-firm summaries are cited as secondary sources, distinct from the regulation itself.
- [ ] Government portals, login screens and API pages are cited as pointers only, never as proof of access, an SLA or an integration.
- [ ] Every fee, threshold, holiday date or wave deadline that its source says changes carries a date and a re-check pointer.
- [ ] Every source disagreement is recorded, not resolved silently.

## Sources

Re-fetch laws, circulars, fees, thresholds, holiday dates, officeholders, provider support and statistics for every consequential use. This skill maps authorities and engineering questions; legal, tax and compliance opinions come from a licensed adviser.

- Bureau of Experts (intermittently unreachable from abroad, and it lags: it still listed the 2003 Copyright Law in Oct 2026; use uqn.gov.sa when they differ): https://laws.boe.gov.sa/ ; Umm al-Qura gazette: https://uqn.gov.sa/
- SDAIA data-protection platform: https://dgp.sdaia.gov.sa/wps/portal/pdp/home/
- SAMA Rulebook: https://rulebook.sama.gov.sa/en ; ZATCA: https://zatca.gov.sa/en/ ; CST: https://www.cst.gov.sa/en ; DGA: https://dga.gov.sa/en
- Insurance Authority: https://www.ia.gov.sa/en (FAQ: https://www.ia.gov.sa/en/help-and-supports/faqs)
- GASTAT: https://www.stats.gov.sa/en ; GAMR: https://gmedia.gov.sa/en ; Ministry of Hajj and Umrah: https://haj.gov.sa/en
