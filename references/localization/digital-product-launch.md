# Digital product launch

Launch checks for websites and apps serving Saudi users. Linked references hold the detailed rules.

## Defaults

1. **Arabic-first, RTL, mobile-first** (`references/localization/arabic-ui.md`). For bilingual products, build both languages together and keep the language switch available. This is an **inferred** default; gamer survey results and search terms do not establish every audience's language needs.
2. **Phone number + OTP is the default login** for consumers (`references/language/communication-defaults.md` for OTP rules). Add Sign in with Apple and Google as options. Use Nafath only where identity assurance is needed and an integration is actually in place.
3. **No non-essential tracking before consent.** Analytics, ad pixels and session replay are optional processing under PDPL; pixels that send data abroad are transfers (`references/compliance/data-protection.md`).
4. **Decide data residency before choosing hosting** (`references/compliance/data-protection.md`): government, finance, health and critical-infrastructure clients usually need in-Kingdom hosting and NCA controls.
5. **WhatsApp is a primary support and notification channel;** SMS stays for OTP and critical alerts. Every channel has opt-in and opt-out.
6. **Prices, payments and invoices are local:** SAR VAT-inclusive with the riyal sign, mada and Apple Pay, ZATCA e-invoices where the seller is in scope (`references/business/sales-ecommerce.md`, `references/compliance/tax-einvoicing.md`).
7. **Research before building.** Turn the brief into questions, benchmark Saudi products first and apply rules only by activity (`references/business/product-research.md`).
8. **Claim integrations honestly.** "Integrated with Nafath/Absher/ZATCA" only when live; otherwise "designed against" (SKILL.md rule 7).

## Decision guide

| Building… | Read, in order |
|---|---|
| Consumer app or website | This checklist → `references/localization/arabic-ui.md` → `references/localization/forms-and-fields.md` → `references/compliance/data-protection.md` → `references/localization/search-and-discovery.md` |
| Online store | `references/business/sales-ecommerce.md` → this checklist → `references/compliance/tax-einvoicing.md` |
| SaaS for Saudi businesses | This checklist → `references/compliance/tax-einvoicing.md` (your own invoices) → `references/business/sales-ecommerce.md` (B2B sales) → `references/compliance/data-protection.md` (processor duties) |
| Government portal or app | This checklist (government section) → `references/language/communication-defaults.md` (government websites) → `references/compliance/data-protection.md` |
| Fintech, health, insurance | Applicable regulator first (SAMA for regulated finance, MOH for health services, Insurance Authority for insurance; CHI/NPHIES for applicable operational standards) → `references/compliance/data-protection.md` → `references/localization/fields/sector-records.md` |
| Landing page or marketing site | `references/business/marketing.md` (landing pages) → `references/localization/search-and-discovery.md` → this checklist (tracking and consent) |
| Picking vendors, libraries, fonts or test data | `references/localization/developer-resources.md` |

**Ask the user when:** the client is government, regulated finance or health (hosting, NCA, sector rules); users are consumers or businesses (VAT display, invoices); identity assurance is needed (Nafath vs phone OTP).

## Core knowledge

### Login and identity

- **Phone OTP:** Saudi mobiles only for SMS (`references/localization/fields/contact-and-address.md`); sender ID registered with CST; code rules in `references/language/communication-defaults.md`.
- **Social login:** on iOS, offering a third-party login (Google, Snapchat) also requires a privacy-focused login option; Sign in with Apple satisfies it (App Store guideline 4.8, **verify**). Google for Android-heavy audiences.
- **Nafath (النفاذ الوطني):** national single sign-on for identity-grade flows (financial onboarding, contracts, government services). Official site: www.iam.gov.sa (support 8001221111); nafath.sa is not documented as official (no official page endorses it; outside DNS lookups failed on 13 Nov 2026, **unverified**), so link iam.gov.sa. Elm sells Nafath among its Yakeen identity products, one commercial route (**secondary-only**); no public onboarding specification, price list or register of licensed providers, so confirm the route with Elm or SDAIA and plan onboarding time. Never show a Nafath button that isn't wired. Absher transaction counts and Nafath adoption figures describe service use, not an audience's expectations; test identity steps with the intended users.
- **National ID or Iqama** collected only at the step that needs it, verified through the issuer (`references/localization/forms-and-fields.md`, `references/localization/fields/identity.md`).

### Messaging and notifications

- **WhatsApp Business Platform:** approved message templates for anything business-initiated, opt-in recorded per user, Arabic and English template variants, a route to a human (`references/language/communication-defaults.md`).
- **SMS:** UCS-2 length limits (`references/language/copywriting.md`), CST sender-ID types and quiet hours for promotional SMS (`references/language/communication-defaults.md`).
- **Push:** marketing pushes avoid prayer times and run 09:00–22:00, outside those hours they are barred (`references/language/communication-defaults.md`; `references/business/marketing.md` Default 4); in Ramadan, shift to after iftar and late evening (`references/core/calendar-time.md`). Transactional pushes go any time.
- **Email:** Arabic block first with `dir="rtl"`, plain-text fallback, unsubscribe in both languages.

### Tracking, cookies and consent

- Classify every tag: strictly necessary (session, security, cart) runs without consent; analytics, advertising pixels, heatmaps and session replay wait for consent (**inferred** from PDPL consent and purpose rules; SDAIA's consultation on marketing rules was open in 2026, **verify**).
- Consent banner in Arabic and English, with accept and reject equally easy and a settings link in the footer; record the consent version and time.
- Ad pixels (Snap, TikTok, Meta, Google) and analytics vendors usually process data outside the Kingdom: treat them as cross-border transfers and list them in the privacy notice (`references/compliance/data-protection.md`). Prefer server-side conversion APIs with hashed, minimised fields.
- Keep personal data out of URLs, event names and analytics properties (`references/compliance/data-protection.md` frontend rules).
- Measurement setup for campaigns: `references/business/marketing.md` (performance marketing).

### Hosting and security

- Residency decision: `references/compliance/data-protection.md`. Cloud-region status, CST classes and AI providers: `references/localization/cloud-and-ai-providers.md`.
- **NCA controls:** government entities and critical national infrastructure, and their vendors, follow NCA's Essential Cybersecurity Controls (ECC) and, for cloud, the Cloud Cybersecurity Controls (CCC); expect these in tenders and vendor questionnaires (**verify** which set the client applies).
- CDN and WAF in front of personal data: see the CDN note in `references/compliance/data-protection.md`.

### Accessibility

- Law: the Rights of Persons with Disabilities Law («نظام حقوق الأشخاص ذوي الإعاقة») replaced the older disability-care law. It covers accessibility, non-discrimination and reasonable accommodation; art. 14 protects access to readable, visual and audible content. Issued 27 Aug 2023, published 8 Sep 2023, in force 120 days after publication: about 6 Jan 2024 (calculated, **inferred**, not an announced Gregorian date). Authority: «هيئة رعاية الأشخاص ذوي الإعاقة» (Authority for the Care of People with Disabilities, APD). The text is confirmed in HRSD's official copy and the gazette (**verify**). The implementing regulation took effect on publication, 17 May 2024.
- No mandated WCAG level for private apps was found. DGA's guide for digital channels (v2.0) covers disabled and older users, and agencies set their own levels: CST's policy commits its own services to WCAG 2.1 AAA, which binds CST, not the market. Target WCAG 2.1 AA (or 2.2) as a start (**inferred**) in both languages; test with VoiceOver and TalkBack in Arabic, where RTL reading order, mirrored icons and Arabic accessible names often fail.
- Government work follows DGA's standards and the national design system (`references/language/communication-defaults.md`).
- Don't rely on colour alone (green/red) for state; Arabic fonts need larger sizes and line height than Latin (`references/localization/arabic-ui.md` typography).

### Government clients

- `gov.sa` domain, DGA registration badge, Platforms Code (كود المنصات) design system, accessibility tools: `references/language/communication-defaults.md`.
- In-Kingdom hosting and NCA controls as above; data classification per the client's data-management office.
- Procurement through Etimad and its rules: `references/business/sales-ecommerce.md`.

### App stores and in-app payments

- Listing, keywords and screenshots: `references/localization/search-and-discovery.md`.
- Digital goods and subscriptions sold in-app follow Apple and Google billing rules in the Saudi storefront; physical goods and services use local PSPs (mada, Apple Pay) (**verify** current store policy for KSA).
- Prices in the store are set in SAR, VAT-inclusive; check how each store handles Saudi VAT on your behalf (**verify**).
- Support and privacy URLs must have Arabic versions when the listing is Arabic.

### Privacy and social features

The cited privacy studies report family and reputation concerns in their samples. Do not assume these preferences from gender or nationality. Check consent and applicable publication rules (`references/business/business-culture.md`). The following controls are **inferred** design defaults:
- Profiles private or audience-selectable; avatar optional, non-face images allowed; editable display name, no public full name.
- No auto-tagging or location publishing; share cards carry no faces or family details by default; ask before showing a relative's name in invite flows.
- Reviews show first name and initial, or are anonymous.
- Leaderboards opt-in, among friends or teams, never public bottom ranks. Gamification itself is fine (one 2017 study found higher engagement in KSA).

### AI features

For Arabic-language AI features, answer in Arabic, cite sources and route government-procedure questions to the official service; describe the feature's task and limits. These are **inferred** recommendations; national adoption figures do not establish a particular audience's needs. Dated campaign references: `references/business/content-production.md`.

### Performance and devices

- Most traffic is mobile; mobile traffic is about iOS 51.6% / Android 48.4% (StatCounter, Sep 2026, **verify**): test both equally, on 4G and 5G.
- Subset and preload Arabic fonts, check that Arabic text doesn't flash or reflow on load, and probe `Intl` on real devices (`references/localization/arabic-ui.md`).

## Check before delivering

- [ ] Arabic built and reviewed; where the product is bilingual, English built with it and the language switch on every screen; `references/localization/arabic-ui.md` checks pass; iOS and Android tested equally.
- [ ] Where present, profiles, reviews, leaderboards and share cards default to private, pseudonymous or opt-in; where present, AI features answer in Arabic with sources and route government-procedure questions to official services.
- [ ] No analytics, pixels or replay before consent; vendors listed as transfers; no personal data in URLs or events.
- [ ] Hosting matches the residency decision; NCA control set confirmed for government or critical clients.
- [ ] Each enabled channel (WhatsApp, SMS, push, email) has opt-in, opt-out, Arabic templates and quiet hours for marketing.
- [ ] Consumer prices SAR VAT-inclusive with the riyal sign (B2B ex-VAT only when labelled, per `references/business/sales-ecommerce.md`); invoices per `references/compliance/tax-einvoicing.md` where in scope. Login: phone OTP to Saudi mobiles, Nafath only if integrated, IDs collected late.
- [ ] Accessibility tested with Arabic screen readers; government work uses the DGA design system; store listings in Arabic with Arabic support and privacy pages.

## Sources

Citations: `references/citations/localization/digital-product-launch.md`. Open only to verify or cite a claim.
