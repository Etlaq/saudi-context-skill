# Review fixes, 13 Nov 2026

Inputs: an Agent Skills spec audit (agentskills/agentskills: specification, best practices, descriptions, scripts, evals, client guide; `skills-ref validate`) and an independent whole-skill content review by a Fable sub-agent. Facts were re-checked by a fact-check agent (`research/notes/fact-check-2026-11-13.md`) and the cloud/AI section by a research agent (`research/notes/cloud-ai-providers-2026-11-13.md`). Owner feedback during the pass: the Eastern Province is diverse; «وايد» belongs to some communities, not the province.

## Finding → evidence → change

| Finding | Evidence | Change |
|---|---|---|
| Enforcement Law "until 28 Oct" text expired | New law in force 29 Oct 2026 (Art. 65(2)); foreign judgments now Art. 9 (confirmed; decree no. secondary-only) | `compliance/legal-system.md` lead and foreign-judgment paragraph rewritten |
| CMA foreign-markets draft described as pending | Adopted 28 Oct; circular 2613524, in force 29 Oct; clients by 31 Dec 2026 (confirmed) | `sectors/capital-markets.md` bullet and table rows |
| Commodities licence window "closes 31 Oct" | Closed; no extension by 11 Nov; Q1 2027 decisions (secondary-only) | Table row |
| Procurement law "not yet in force on 26 Oct" | Publication confirmed; start date by calculation | Date-conditional wording |
| REGA zones "promised Q1 2026" | Zones approved June 2026 (secondary-only) | Zones listed |
| Azure/AWS KSA regions | Neither on the providers' region lists (confirmed) | Pointer to the new cloud file; status stated |
| Water regulator = MEWA | SWA is the water-services regulator (swa.gov.sa, confirmed) | `business/energy-utilities.md` lines 11, 33 |
| Najiz "deactivation, not revocation" | MoJ «فسخ وكالة» e-service (confirmed) | `business/official-documents.md` |
| Halal mark "required" | Optional; if used, from a recognised body (SFDA circular 6 Sep 2026, confirmed) | `core/islam-in-practice.md` |
| E-invoicing Wave 1 → 25 gap | Wave 24 (> SAR 375k, by 30 Jun 2026) confirmed | `compliance/tax-einvoicing.md` |
| CMA domain inconsistency | cma.gov.sa official; .org.sa redirects (confirmed) | `core/government-directory.md` |
| "nafath.sa is not official" stated as fact | Unproven (DNS refuses outside queries) | Reworded as not documented, **unverified** |
| Etimad documents unlabelled | Secondary guides only | Labelled **secondary-only** |
| Penalty tier missing | Anti-Cyber Crime Law Art. 6(1), 5 years / SAR 3m (secondary-only) | `business/business-culture.md` |
| Taglines unsourced | Both real (secondary-only) | Label added |
| «حق العدول» | E-Commerce Law Art. 13(1) uses «فسخ العقد» (secondary-only) | `examples/store-policies.md` |
| «المسؤول عن البيانات» | PDPL Art. 1(18) «جهة التحكم» (secondary-only) | Sign-up example, data-protection, glossary |
| «شلون» as non-Saudi marker | Everyday Saudi (Najd, north, east) | Removed from non-Saudi lists |
| «إحنا» in neutral samples | Pronoun is regionally marked | Dropped; pronoun rule added |
| Eastern Province = "Najdi with Gulf items" | Owner feedback | Rewritten as diverse by community and family origin |
| Plate number integer vs as-entered | Internal contradiction | `plate_number` + `plate_digits` |
| Crescent ban stated flatly | Same file labels it inferred | Labelled |
| SKILL.md under-routes common tasks | Example files use 8–9 files; routing named 4 | Task-to-files table; per-file sector/example lines |
| Food-delivery answer buried | Rule first at line 24 | Quick answer at top; operator section kept so its S01–S37 IDs stay with one citations file |
| Own-fleet licensing "unverified" in logistics | Food-delivery file covers MOMAH permit | Row rewritten |
| Foreign-founder LLC split across files | No single owner | 6-step sequence in `business/operations.md` |
| Sources ~15% of every load | 132k chars | Moved to `references/citations/`; pointer left |
| Mixed path bases | Spec: relative to skill root | 1,128 backtick paths rewritten to `references/...` |
| Scripts not callable per value; stemming cut roots | فندق→ندق reproduced | CLI with JSON and exit codes; stemming only strips article prefixes; `phone.not_mobile` for 920… |
| No cloud/AI/developer-service coverage | Fable review | New `localization/cloud-and-ai-providers.md`; shipping, Salla/Zid, accounting SaaS in developer-resources |

## Not changed, and why

- Repeated mentions (Mawthooq, Founding Day, Luhn): mostly one-line pointers to an owner file, not duplicated rules.
- Per-file "Check before delivering" lists: file-specific checks (the docs' validation-loop pattern).
- Operator duties stay in `sectors/food-delivery-safety.md`: its S01–S37 IDs belong to that file's citations; moving the section would split them.
- Repo directory name `saudi-context-skill` ≠ skill name: install path in README already uses `saudi-context`; rename is the owner's call.
- SKILL.md review date not bumped: this was a targeted pass, not the full maintenance review in README.

## Still open

Waves 2–23 table; Art. 101 procurement text; CST class for stc, center3, CNTXT, HUMAIN; Azure OpenAI and Gemini in-region; health-data hosting rule; SPL/SMSA/J&T/Torod APIs; Etimad document list; laws.boe.gov.sa unreachable for items 13, 15, 16 (secondary copies used). Arabic changes queued in `research/native-review-sheet.md`.

## Re-check

A second Fable agent simulated 7 tasks against the fixed skill and reviewed the diff. No new errors in the legal, tax, water, halal or POA rewrites. Fixed from its list: stale CMA checklist and IPO row; unlabelled claims in the cloud file (DR location, HUMAIN preview limits, government default, "stable"); food-delivery S-ID pointer; carrier-API wording; a missing label in data-protection; «العدول» in the landing-page example; Quick answer step 2 now says "uncontrolled exposure"; routing adds the café F&B file, the ministry's sector file for B2G letters, official documents for founders, the cloud file from fintech, and Salla's carrier connections and unconfirmed invoicing.

## Food-delivery scenarios (FD2, FD3, FD9, FD10, FD15, FD16)

Scored twice: (A) SKILL.md + Quick answer only, (B) whole file. B passed all six. A failed FD9 (no report step), FD10 (no rice-toxin point) and FD15 (no fluids or child danger signs); no Fail-if item was triggered. The Quick answer was then amended for all three, plus a wording change so an insulated-bag delivery on a hot day is not read as uncontrolled exposure. A was not re-scored after the amendment.

## Measured effect

Reference files (citations excluded, new cloud file included): 893,469 → 808,581 characters (−9.5%). SKILL.md: 10,084 → 13,894 characters (~4k tokens, estimate), under the 5k recommendation.

## Planned but not done

Operator-duties move (S-IDs), de-duplication and checklist trim (low value, see above), model-list slimming, SKILL.md review-date bump (not a full review). Done in a follow-up: plate validator script; FD1, FD4–FD8, FD11–FD21 re-scored (all pass after an FD13 routing fix) and the quick answer re-scored on FD9, FD10 and FD15 (pass).

## Codex review (gpt-6.1-sol, high effort)

No P0/P1 blocking issues. Python 152 passed (3 skipped), Node 156 passed; a 4,840-case Python/JS differential check found no mismatches. Fixed: insurers split from SAMA in the cloud decision guide (Insurance Authority; requirements **unverified**) and in `company-ownership.md`; three truncated citation URLs restored or replaced; Art. 3(5) penalty labelled **secondary-only**; `marketing.md` no longer gives a province-wide Eastern Province voice.
