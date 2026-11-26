# Agent and developer design resources for Saudi/Arabic products (2026-11-26)

Scope: inspiration sources, agent-facing resources (RTL kits, tokens, skills/MCP, a11y, prompting, review checklist) and missing developer material. Fonts and type rules belong to @typography-fonts. Design systems, RTL and calligraphy belong to @typography-design. Labels follow `references/core/sources.md`. Fetch date for everything below: 2026-11-26.

> [!IMPORTANT]
> `search_web` returned synthesized summaries with redirect URLs, not page text. Anything known only from those summaries is **secondary-only** and has no page URL I could confirm. The "Direct fetch" rows were read from the page or probed in the runtime. Treat inspiration entries as leads to confirm before they enter a guide.

## 1. Inspiration (all leads: confirm before citing)

| Subject | What to study | Evidence | Caveats |
|---|---|---|---|
| Ithra (King Abdulaziz Center for World Culture, Dhahran), Tanween, Ithra Design Week | Annual design programme (Tanween's 8th edition, "Design the Unspoken", then renamed Ithra Design Week after 2025); design challenges, exhibitions, Arabic type courses. ithra.com | **secondary-only** (summary cites ithra.com, arabnews, designboom). Direct fetch of ithra.com/en returned status 000 (unreachable from here). | Event naming and dates unconfirmed; re-check before stating. |
| Saudi Design Week / Saudi Design Festival | Live curation, Tarek Atrissi's variable-font identity for the festival. `saudidesignweek.com` 302-redirects to `saudidesignfestival.com` (**direct fetch**). | Redirect: direct. Atrissi identity claim: **secondary-only**. | Whether the event still runs, and under which name, is **unknown**. |
| Diriyah identity (Tarek Atrissi Design) | Najdi-rooted Arabic wordmark and a typeface revived from a historical manuscript; heritage handled through letterforms, not clichés. atrissi.com | **secondary-only**; the 1805 manuscript detail needs checking against the studio page. | Typeface licensing is the studio's and client's; do not copy. |
| NEOM identity (Landor, per summary) | Multi-script family with Kufic-leaning display Arabic and Naskh text Arabic. | **secondary-only**; designer attribution **unverified**. | Bespoke corporate fonts are not licensed for reuse. NEOM's scope has shifted publicly, so the identity may be outdated. |
| Red Sea Global, Qiddiya | Contrasting tone: regenerative-luxury calm versus energetic youth/entertainment. | **secondary-only**; the summary's descriptions were generic. | Weak evidence. Pull the brand guidelines or press case studies before using. |
| DGA Platforms Code / National Design System | Government UI tokens and components. Site: <https://design.dga.gov.sa/> (HTTP 200, **direct fetch**; title tags "نظام التصميم الوطني", "كود المنصات"; JS-rendered, so component and token content was not readable). Community repos seen via GitHub search: `mazin-musleh/NDS-vanilla` (25 stars), `Naiimbs/dga-angular`, `ivxsm/saudi-dga-design-system`. | Site exists: direct. Figma, tokens, WCAG claims: **secondary-only**. Community repos: **secondary-only**, unofficial. | Government scope. Not a brand for commercial products. Community ports can lag the official version. |
| Saudi banks, fintech, super-apps (Al Rajhi, STC Pay, Tabby, Jahez, HungerStation, Absher, Tawakkalna, Nusuk) | Real-world patterns: Arabic-first onboarding, Nafath handoff, mada and Apple Pay, SAR rendering, Arabic copy. | **not researched** in this pass. | Already partly covered under `business/consumer-apps.md` and `sectors/fintech.md`. Gap: a curated "study these screens" list needs app-store or published-review evidence. |
| Arabic type foundries and awards (TDC, Pentawards, Red Dot, Arabic Typography awards) | Where to look for honest Arabic craft. | **general knowledge**, no per-item research. | Defer to @typography-fonts for foundries. |
| Arabic poster and motion work | Not researched. | **unknown** | Do not invent names. A follow-up pass with fetched Behance/Awwwards/Type Directors Club pages is needed. |

Rule for agents: a studied reference informs structure, tone and craft, and is never traced or re-skinned. State the reference class in the brief ("calm institutional", "youth entertainment") rather than copying a brand.

## 2. Agent-facing resources

### 2.1 RTL support by framework (direct fetch unless noted)

| Stack | Finding | Source | Label |
|---|---|---|---|
| Tailwind v4 | `rtl:` and `ltr:` variants exist. `margin` utilities compile to `margin-inline-start/end`; `ms- me- ps- pe- start- end- text-start text-end rounded-s rounded-e` are the logical utilities. Docs showed v4.3. | tailwindcss.com/docs/hover-focus-and-other-states ("RTL support"); /docs/margin | verified fact (docs) |
| shadcn/ui | Docs have an RTL page: `rtl: true` in `components.json`; the CLI rewrites physical classes to logical ones when adding components; `migrate rtl` converts installed components; a `direction` component adds `DirectionProvider`. The page lists an Arabic demo. shadcn also ships an AI **skill** (`pnpm dlx skills add shadcn/ui`). | ui.shadcn.com/docs/rtl; /docs/skills | verified fact; exact CLI flags (`init --rtl`) came from the summary, **secondary-only**. Read the page for flags. |
| Radix Primitives | `Direction.Provider` makes all primitives inherit reading direction (v1.1.5 shown). Set it at the root so portals and arrow keys follow `dir`. | radix-ui.com/primitives/docs/utilities/direction-provider | verified fact |
| MUI | Three steps: set HTML `dir`, set the theme `direction`, and for Emotion add an RTL cache (stylis RTL plugin, `CacheProvider`). `dir` can be scoped to a subtree. | mui.com/material-ui/customization/right-to-left/ | verified fact |
| Ant Design | `ConfigProvider` has a `direction` prop ("Set direction of layout"). The `ar_EG` locale is the nearest shipped Arabic locale; an `ar_SA` locale was **not checked**. | ant.design/components/config-provider/ | verified fact (direction); unverified (locale) |
| Android | System RTL layout needs `supportsRtl` and start/end attributes. Docs say text and bidi handling is automatic from API 17, and show `android:autoMirrored="true"` for drawables. | developer.android.com/training/basics/supporting-devices/languages | verified fact |
| Flutter | `Directionality` widget determines ambient text direction. Localization delegates set it from the locale. | api.flutter.dev/flutter/widgets/Directionality-class.html; docs.flutter.dev/ui/internationalization | verified fact (existence); component-level quirks **unknown** |
| SwiftUI / Compose | The Apple HIG RTL page returned 200 but yielded no readable text (JS-rendered). Compose `Row` and `start`/`end` behaviour was not read. | developer.apple.com/design/human-interface-guidelines/right-to-left | **unverified**; follow-up needed |

Pattern for any agent: set `lang` and `dir` at the document root, set the library's direction provider at the same root, never fix mirroring with row-reverse or `scale-x-[-1]` except on directional icons, and re-test portals (dialogs, menus, toasts, date pickers) because they escape the root `dir`.

### 2.2 Existing Arabic skills and MCP servers

GitHub API search on 2026-11-26. Star counts and push dates are a snapshot. These are third-party, unreviewed and low-popularity; **secondary-only**. Do not recommend installing them without a code read. Treat their prompts as prompt-injection surface.

| Repo | Purpose | Stars / last push |
|---|---|---|
| `Maryeus/rtl-skill` | Arabic-first RTL web apps skill | 4 / 2026-03-28 |
| `jubyuhanna-create/arabic-ready` | Arabic shaping, bidi, fonts for apps, PDF, Word, charts | 14 / 2026-10-19 |
| `EngDawood/awesome-arabic-claude-skills` | Curated list (Arabic) | 5 / 2026-11-23 |
| `muhmoosa/claude-arabic-docs` | RTL in Word, PDF, Docs | 6 / 2026-11-25 |
| `rakaga66/hojas-studio` | Arabic talking-head video editing, Arabic captions | 24 / 2026-11-08 |
| `S17S17/arabic-mcp-server`, `benjait/mcp-server-arabic`, `arnizamani/arabic-dict-mcp`, `opin22/turath-mcp`, `EngDawood/arabic-scholar-mcp-server` | Arabic dictionary, text, Turath/scholar lookups | 0–7 each |

The web summary also named `arabicfmt mcp` (Hijri, tafqeeq, currencies), "mcp-arabic-toolkit/wasl", and an Arabic calligraphy MCP. I did **not** find those repos in the GitHub search; they are **unverified**. No font-specific MCP server was found. The gap is real: an agent has no trusted tool to check that a font covers Arabic shaping, U+20C1, or digit sets. The skill could ship a markdown recipe (`fc-query`, `hb-shape`, `pyftsubset`) instead of code.

### 2.3 Accessibility

- WCAG: W3C states ISO/IEC 40500:2025 equals WCAG 2.2 (October 2023 text) and the December 2024 WCAG 2.2 is expected as ISO/IEC 40500:2026 by late 2026. EN 301 549 (2026) uses WCAG 2.2. Source: w3.org/WAI/standards-guidelines/wcag/. **verified fact**. Which version the DGA or a Saudi regulator requires was **not checked**; see the existing DGA row in `core/government-directory.md`.
- HTML direction: W3C i18n guidance covers `dir="auto"` and `<bdi>` for unknown-direction text. Source: w3.org/International/questions/qa-html-dir. **verified fact**.
- VoiceOver and TalkBack in Arabic: only the summary supports these (all **secondary-only**, vendor blogs): read OTPs, phone numbers and card digits digit by digit; verify price and currency reading; test with the **device language set to Arabic**, because an English device falls back to the wrong voice; numeric dates can be read as fractions. Plausible but untested here. `digital-product-launch.md` already owns the Arabic screen reader section; extend it with a manual test script after a real device pass. Mark this **gap: needs device testing** (iOS Arabic voices, Android TalkBack with Google or Samsung TTS).
- Number grammar in speech (gender and case of Arabic numerals): **general knowledge**. For spoken or accessible labels, prefer full numerals as digits and let the engine read them; test counts 1, 2, 3–10, 11–99, 100 against `Intl.PluralRules('ar')`.

### 2.4 Prompting UI and image agents for Saudi-appropriate design

All **inferred** from this repo's rules (`arabic-ui.md`, `arabic-slop.md`) plus the summary's glyph-failure list. Image-model Arabic text claims are **secondary-only**.

Design brief template an agent can paste:

```markdown
Product: <what it does>, audience: <Saudi consumers | businesses | government>.
Language: Arabic first (ar-SA, MSA UI chrome), RTL, Western digits, riyal via SAMA SVG.
Tone: <calm institutional | warm retail | youthful>. Not: desert, camel, gold-on-black, Arabesque filler.
Layout: logical properties only; DOM in reading order; mirror back/next/chevrons only.
Type: one Arabic-capable family, zero letter-spacing, real weights, line-height ≥ 1.6 for body.
Content: real Arabic copy from the brief or marked [placeholder]; never lorem ipsum.
Imagery: contemporary Saudi life (people, streets, offices, homes, families, mixed ages, women and men
         in appropriate contexts), not generic Middle East stock; no text baked into raster images.
States: loading, empty, error, offline, permission denied, success, 404.
Verify: run the review checklist in section 2.5 and report failures, not just a summary.
```

Image-agent rules:
1. Generate the picture without text and set Arabic text in the layout with a real font. Models render Arabic as disconnected letters, reversed order, wrong dots and broken ligatures (secondary-only summary; consistent with practitioner experience, **general knowledge**).
2. Negative prompts: text, letters, watermark, gibberish, fake calligraphy, camel, dunes, lanterns, oud-and-gold, "Arabian Nights".
3. For calligraphic mood without readable words, label the asset decorative and give it empty alt text (`alt=""`); never let invented glyphs stand in for real words, and never put verse, divine names or Quran text in generated art (`references/language/religious-text.md`).
4. Say who is depicted: Saudi context, clothing (thobe, shemagh/ghutra, abaya, regional dress varies), settings and gender-mixing norms depend on venue and client; use the skill's cultural guides and ask when unsure.
5. Reject the gold, navy and desert-sunset palette by default. Saudi green and white are national-flag associations, use them only with a purpose (`references/business/marketing.md`).
6. No mirrored-LTR output: ask the agent to screenshot at 375 px and 1280 px in RTL and describe the first element on the right.

### 2.5 Review checklist for generated Arabic UI (agent-runnable)

Each item is checkable by DOM query, screenshot or grep. Items map to rules already in the skill; they are product defaults.

- [ ] `html[lang]` and `html[dir]` present before first paint; bilingual choice persisted.
- [ ] `grep -E '\b(ml|mr|pl|pr|left|right|text-left|text-right|float-left|float-right|border-l|border-r|rounded-l|rounded-r)-'` returns nothing except documented physical cases; no `flex-row-reverse`.
- [ ] Direction provider at root (Radix `Direction.Provider`, MUI theme `direction`, Ant `ConfigProvider direction`, Flutter `Directionality`).
- [ ] Portals, dialogs, dropdowns, toasts, tooltips and date pickers render RTL. Open each and screenshot.
- [ ] First tab stop and focus order follow reading order; arrow keys in tabs, carousels and sliders move in the visual direction.
- [ ] Back, next, chevron, breadcrumb, progress and send icons mirrored; logos, riyal sign, checkmark, media controls, clocks not mirrored.
- [ ] Digits: one system; inputs accept ٠-٩, ۰-۹ and 0-9; OTP, phone, IBAN, order ID wrapped in `<bdi dir="ltr">`.
- [ ] SAR from one component with the SAMA SVG; no U+FDFC; no `Intl` currency string pasted raw.
- [ ] Arabic text: no letter-spacing, no italics, no uppercase transforms, no truncation that cuts mid-word, line-height ≥ 1.6.
- [ ] Fonts: Arabic subset actually loaded (check `document.fonts`), fallback not a Latin-only face; no tofu; U+20C1 handled.
- [ ] No lorem ipsum, no Latin placeholder in Arabic fields, no machine-translated "العرنجية" calques; copy matches `references/language/copywriting.md`.
- [ ] Every state localised (empty, error, offline, 404, `<title>`, meta, `aria-label`, alt).
- [ ] Contrast 4.5:1 body / 3:1 large text and UI; text resize to 200% without clipping (WCAG 2.2 AA).
- [ ] Mobile 375 px: no horizontal scroll, long Arabic strings wrap (Arabic runs about 20–30% longer than English in many UIs, **inferred**, check `copywriting.md`).
- [ ] Screen reader pass in Arabic on iOS and Android for OTP, price and date components (**manual only**).
- [ ] Images: no raster text, no cliché imagery, decorative marked `alt=""`.

## 3. Missing developer material

### 3.1 ICU and locale probes (direct runtime probe)

Node v22.23.1, ICU 78.2, CLDR 48.0, Unicode 17.0, 2026-11-26. Runtime-specific; re-run on the deploy target. All **verified fact for this runtime only**.

| Locale | Default calendar | Default digits | Date (`dateStyle:'long'`, 2026-11-26 UTC) | SAR currency string |
|---|---|---|---|---|
| `ar-SA` | gregory | arab | ٢٦ نوفمبر ٢٠٢٦ | RLM `١٢٫٥٠` NBSP `ر.س.` RLM |
| `ar-EG` | gregory | arab | ٢٦ نوفمبر ٢٠٢٦ | same |
| `ar-AE` | gregory | latn | 26 نوفمبر 2026 | `12.50 ر.س.` |
| `ar` | gregory | latn | 26 نوفمبر 2026 | `12.50 ر.س.` |
| `en-SA` | gregory | latn | November 26, 2026 | `SAR 12.50` |

Consequences:
- Bare `ar` and `ar-AE` give Latin digits while `ar-SA` and `ar-EG` give Arabic-Indic. An app that falls back from `ar-SA` to `ar` changes digits silently. Pin `-u-nu-`.
- `ar-SA` does **not** default to Umm al-Qura in this ICU; the web summary's statement that it does was wrong here. Always pin `-u-ca-islamic-umalqura` for Hijri. This matches `references/core/calendar-time.md`; keep it there.
- Gregorian month names printed identically for `ar-SA` and `ar-EG` in this probe (نوفمبر). Regional month-name differences were not tested (**unverified**).
- `Intl.PluralRules('ar')` returns six categories (zero, one, two, few, many, other). Probe: 0 zero, 1 one, 2 two, 3 few, 11 many, 100 other, 101 other. UI copy with counts needs all six forms. **verified fact (runtime)**.
- `Intl.ListFormat('ar')` joins with a letter و attached to the last item ("أ وب وج"): the elision is Arabic grammar, not a bug. `RelativeTimeFormat('ar-SA-u-nu-latn')` gave "قبل 3 أيام".
- `Intl.Locale('ar-SA').maximize()` is `ar-Arab-SA`; `getCalendars` and `getNumberingSystems` are missing on Node 22. Feature-detect (`getCalendarInfo` in older engines).
- `localeCompare('ar')` ordering and Alef/Yeh normalisation (NFKC does not merge أ إ ا or ي ى) belong to `search-and-discovery.md`. Not re-tested here.
- `Intl.DisplayNames('ar',{type:'region'}).of('SA')` returns "المملكة العربية السعودية"; useful for country lists.

### 3.2 Test data and copy fixtures an agent should have (proposed, **inferred**)

- **Strings**: short (الدفع), medium (تأكيد رقم الجوال), long (خطأ في تحميل بيانات الطلب، حاول مرة أخرى لاحقًا) and very long compound sentences; mixed Arabic + Latin brand ("تطبيق Tabby"); Arabic with parentheses, quotes (« ») and trailing punctuation (، ؛ ؟); text with a tatweel; text with tashkeel; right-to-left override edge cases (LRM/RLM/U+202E) for security testing.
- **Names**: compound names (عبدالله, عبد الرحمن, آل سعود tribal and family names), particles (بن / ابن / أبو), one-name records, Latin transliteration variants of the same name. Never assume first/last order.
- **Identifiers**: National ID (starts 1) and Iqama (starts 2) test values must be clearly fake; the Luhn check is **de facto** (`fields/identity.md`). Do not seed real-looking IDs or IBANs from memory.
- **Phones**: only numbers from the CST plan format `5` + 8 digits; use documented non-assigned test numbers per provider.
- **Dates**: a Hijri-Gregorian pair around 29/30 Hijri month boundaries; weekend Fri–Sat; Ramadan and Eid rules from `calendar-time.md`.
- **Amounts**: 0, 0.5, 1, 1,234.5, 1,000,000, negative; SAR with the SAMA sign.
- **Layout fuzz**: 40-character unbroken Arabic words, mixed-direction paragraph in a table cell, RTL in a monospace code block, URLs in Arabic text.

Test runner method (markdown only): render each fixture in every component, at 375 and 1280 px, in `ar-SA` and `en-SA`, with the Arabic font disabled once to see fallback behaviour.

### 3.3 Other dev-environment items

- **Hijri in Intl**: pin `-u-ca-islamic-umalqura`; Umm al-Qura is an official table for Saudi civil use, but month start can differ from moon sighting by a day (`calendar-time.md` owns the rule). Test the 29/30 boundary.
- **CSS**: `:dir(rtl)` selector and `text-align: start` over physical alignment; `unicode-bidi: isolate` for inline LTR runs; `font-variant-numeric` for tabular digits (Arabic fonts vary: verify); `text-wrap: pretty` and `balance` do not shape Arabic words but can alter breaks (**unverified** for Arabic).
- **Fonts**: `unicode-range` and `font-display` subsets must keep the Arabic Presentation Forms and the U+20C1 range; defer to @typography-fonts.
- **Tooling**: Playwright `locale: 'ar-SA'`, `timezoneId: 'Asia/Riyadh'`, and `colorScheme` options exist (**general knowledge**; confirm in docs); Storybook RTL toggle via `dir`; Chromatic or screenshot diff for RTL; axe-core has no Arabic-specific rules.
- **Backend**: store Gregorian UTC plus a separate Hijri string only when the document is Hijri; store national address and phone in canonical form; normalise digits at the edge. Already in `forms-and-fields.md`.

## 4. Top findings

1. shadcn/ui, Radix, MUI and Ant all have documented direction support, but each needs its own provider at the root; the `dir` attribute alone does not reach portals (verified).
2. shadcn's CLI can rewrite physical to logical classes (`rtl: true`, `migrate rtl`) and ships an agent skill; this is the best-supported agent path for React (verified).
3. `ar-SA` is not Umm al-Qura by default in ICU 78/CLDR 48; `ar` and `ar-AE` default to Latin digits while `ar-SA` and `ar-EG` default to Arabic-Indic; fallbacks silently change digits (probe).
4. Arabic plural rules have six categories; UI copy and i18n libraries must supply all six (probe).
5. Existing Arabic skills and MCP servers are tiny, new and unreviewed; no font or accessibility MCP exists in the sampled search (secondary-only).
6. DGA's design system site exists and is JS-rendered; its contents (tokens, WCAG level, Figma) could not be read here, so any claim about it is unverified.
7. Image models mis-render Arabic: generate art without text and typeset the words (secondary-only, consistent with `arabic-slop.md`).
8. WCAG 2.2 equals ISO/IEC 40500:2025; EN 301 549 (2026) uses WCAG 2.2 (verified). Saudi-specific requirement unconfirmed.
9. Arabic screen-reader behaviour (OTP, price, dates) has no primary source; it needs a real device test pass.
10. The inspiration list from search is thin and mostly secondary; only the Saudi Design Festival redirect and DGA site were directly confirmed.

## 5. Gaps in the current skill

- No brief template or prompt library for design and image agents (see 2.4).
- No agent-runnable review checklist with grep and screenshot checks (see 2.5); `arabic-ui.md` has rules but no verification script in prose.
- `developer-resources.md` lacks framework RTL status, direction providers per library, skills/MCP landscape, test fixtures and the six-category plural rule.
- No inspiration or benchmark guide for Saudi design (studios, identities, awards) with licensing caveats.
- No guidance on Arabic in non-web surfaces: Flutter, SwiftUI, Compose, PDF, email HTML, push notification and SMS rendering, OG images.
- Locale fallback behaviour (`ar` vs `ar-SA` vs `ar-AE`) is not documented as a risk.
- Screen reader testing for Arabic is only a pointer.

## 6. Proposed new guides (each needs its citations companion and a SKILL.md route)

| Path | Scope |
|---|---|
| `localization/design-brief-and-prompting.md` | Brief template, anti-cliché and anti-glyph-salad rules, image-agent workflow, what to ask the user. |
| `localization/arabic-ui-review.md` | Agent-run checklist with grep, DOM and screenshot checks, severity levels, report format. |
| `localization/rtl-frameworks.md` | RTL status and setup per framework (Tailwind, shadcn, Radix, MUI, Ant, Flutter, SwiftUI, Compose, React Native), direction providers, portal pitfalls. |
| `localization/test-data-and-fixtures.md` | Arabic copy fixtures, Saudi sample data rules (fake IDs and numbers), layout fuzz, Intl and plural probes. |
| `localization/accessibility-arabic.md` | WCAG 2.2 basics for Arabic, screen-reader test script for VoiceOver and TalkBack, spoken numbers, bidi a11y. (Coordinate with `digital-product-launch.md` and @typography-design to avoid overlap.) |
| `business/design-inspiration.md` | Saudi and Arabic brand, product and editorial references with what-to-study, licensing and age caveats. |
| `core/agent-tooling.md` | Skills and MCP landscape for Arabic, trust and review rules, what a missing tool would look like (font-coverage check, Hijri, tafqeeq). |
| `localization/locale-and-icu.md` | `ar-SA` vs `ar` vs `ar-EG` vs `ar-AE` defaults, calendars, digits, CLDR/ICU version drift, runtime probe table. Could be merged into `developer-resources.md` if short. |

## 7. Follow-ups to close

- Fetch Ithra, Atrissi, Landor, DGA (GitHub or Figma community) and Apple/Compose RTL pages with a headless-rendering method or alternative URLs.
- Device pass for VoiceOver and TalkBack in Arabic.
- Verify DGA's required WCAG level and design-system obligations from an official instrument.
- Check `ar_SA` locale shipping in Ant, MUI, date-fns, dayjs.
- Re-run the `Intl` probes in Chrome, Safari, Firefox and Bun/Deno; record the CLDR versions.
