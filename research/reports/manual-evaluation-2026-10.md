# Manual evaluation, 24 October 2026

Claude (Opus 5.5) ran eight realistic tasks against the skill after commit `808debf`. For each task it read only what `SKILL.md` routed it to and graded four things:
- **Routing:** the right files were reached.
- **Sufficiency:** an agent could act without guessing.
- **Conflicts:** no two rules disagreed.
- **Reviewer:** the output would likely pass a Saudi reviewer.

This is a model's judgement, not a native-speaker review.

## Scorecard

| # | Task | Routing | Sufficiency | Conflicts | Reviewer | Notes |
|---|---|---|---|---|---|---|
| 1 | Ramadan campaign, food-delivery app (Snap/TikTok scripts, creator brief, calendar) | Pass | Pass | **Fixed** | Likely | `content-production` banned food content before iftar; `copywriting` uses «سفرتك جاهزة قبل الأذان», and pre-iftar ordering is a delivery app's peak |
| 2 | Fintech landing page and app-store listing | Pass | Partial | **Fixed** | Likely | Landing-page order was defined in both `marketing` and `copywriting`; finance ad rules are one line (SAMA, APR) |
| 3 | Salla/Zid store setup, return policy, checkout copy | Pass | Partial | **Fixed** | Likely | E-store platform named two ways; no Arabic return-policy template to adapt |
| 4 | Sign-up form: National ID, mobile, National Address, PDPL consent | Pass | Partial | **Fixed** | Likely | "No OTP at sign-up" contradicted the phone + OTP login default; no sample Arabic consent text |
| 5 | SaaS VAT invoice and pricing page in SAR | Pass | Partial | None | Likely | VAT thresholds were marked unverified although ZATCA publishes them; nothing said how B2B prices are shown |
| 6 | National Day post asking for a Quranic verse | Pass | Pass | None | Likely | `religious-text` declines verses in commercial posts and routes institutional use to the quran.ai MCP |
| 7 | B2G cover letter to a ministry | Pass | Pass | None | Likely | Honorifics, formulae and proposal outline cover it; no full sample letter |
| 8 | Nabati verse for a brand video via Qafiyah | Pass | Pass | None | Likely | Qafiyah covers Nabati; permission and checks by form are clear |

## Fixes applied in this pass

- **Ramadan food content:** `content-production.md` now allows ordering prompts before iftar and bars only showing people eating or drinking during fasting hours, matching `marketing.md`.
- **GAMR link:** `content-production.md` linked `gamr.gov.sa`, which doesn't respond. It now uses `gmedia.gov.sa`, as the other files do.
- **Register name:** `copywriting.md` said "Najdi headline". It now says "Saudi spoken headline", in line with the register renaming.
- **Landing pages:** `marketing.md` now owns the page structure and `copywriting.md` owns the lines, ending the duplicate definitions.
- **E-store platform:** `sales-ecommerce.md` now names the Business Platform (business.sa) consistently.
- **B2B prices:** `sales-ecommerce.md` gains a rule. B2B and SaaS price lists may show ex-VAT prices if clearly labelled; consumer prices always include VAT (**product default**, **verify**).
- **Phone verification:** `forms-and-fields.md` now says that where the phone is the login, the login OTP is the phone verification.
- **VAT thresholds:** `tax-einvoicing.md` now cites ZATCA's registration service page (SAR 375,000 mandatory, 187,500 voluntary) and moves from **unverified** to **verify**.

## Gaps left for later steps

- **No complete worked examples.** Tasks 2–4 and 7 were answerable but needed assembling from rules. Missing pieces:
  - an Arabic return policy;
  - consent and privacy text;
  - a full landing page;
  - a sample B2G letter.
- **Thin sector depth.** Finance (task 2) has one line in the regulatory map. Fintech, F&B, real estate and tourism need short playbooks.
- **No transcreation or brand-voice guide.** `copywriting.md` says "transcreate" but gives no workflow, voice template or termbase.
- **A tension in register guidance, not fixed:**
  - `dialects.md` calls «تبي» more Najdi and says «تبغى» reads too dialectal for most app screens.
  - `copywriting.md` formulas use «تبي».

  Settling it needs a native reviewer's call.
- **No native review yet.** Every grade above is a model's judgement.

## Earlier audit cross-check

Codex's 23 Oct audit (`content-audit-2026-10-23.md`) is handled as follows:
- **Fixed:** F01–F29, in commit `808debf`.
- **F16, partly rejected:** a newer non-draft (Oct 2020) MCIT Cloud First Policy was found and cited, with its scope and exceptions.
- **Weaker evidence, marked secondary-only or verify:**
  - the decree number of the 2026 Copyright Law (م/169);
  - the MoF payday rule;
  - the Kafalah and SVC figures.
