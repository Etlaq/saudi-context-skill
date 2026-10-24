# Digital product launch

A launch checklist for a website, web app or mobile app serving Saudi users. Most rules are owned elsewhere; this file orders them for a build and adds what sits between them: login, messaging, tracking and consent, hosting, accessibility, government clients and app stores.

## Defaults

1. **Arabic-first, RTL, mobile-first** (`arabic-ui.md`). Build both languages from day one; retrofitting RTL costs more than building it. Offer a language toggle on every screen: bilingual use is common (SCOP 2025: 60% of gamers want both, **verify**; "Translator" is CST's top search term, **secondary-only**; default **inferred**).
2. **Phone number + OTP is the default login** for consumers (`../language/communication-defaults.md` for OTP rules). Add Sign in with Apple and Google as options. Use Nafath only where identity assurance is needed and an integration is actually in place.
3. **No non-essential tracking before consent.** Analytics, ad pixels and session replay are optional processing under PDPL; pixels that send data abroad are transfers (`../compliance/data-protection.md`).
4. **Decide data residency before choosing hosting** (`../compliance/data-protection.md`): government, finance, health and critical-infrastructure clients usually need in-Kingdom hosting and NCA controls.
5. **WhatsApp is a primary support and notification channel;** SMS stays for OTP and critical alerts. Every channel has opt-in and opt-out.
6. **Prices, payments and invoices are local:** SAR VAT-inclusive with the riyal sign, mada and Apple Pay, ZATCA e-invoices where the seller is in scope (`../business/sales-ecommerce.md`, `../compliance/tax-einvoicing.md`).
7. **Claim integrations honestly.** "Integrated with Nafath/Absher/ZATCA" only when live; otherwise "designed against" (SKILL.md rule 7).

## Decision guide

| Building… | Read, in order |
|---|---|
| Consumer app or website | This checklist → `arabic-ui.md` → `forms-and-fields.md` → `../compliance/data-protection.md` → `search-and-discovery.md` |
| Online store | `../business/sales-ecommerce.md` → this checklist → `../compliance/tax-einvoicing.md` |
| SaaS for Saudi businesses | This checklist → `../compliance/tax-einvoicing.md` (your own invoices) → `../business/sales-ecommerce.md` (B2B sales) → `../compliance/data-protection.md` (processor duties) |
| Government portal or app | This checklist (government section) → `../language/communication-defaults.md` (government websites) → `../compliance/data-protection.md` |
| Fintech, health, insurance | Sector regulator first (SAMA, MOH/CHI, Insurance Authority) → `../compliance/data-protection.md` → `fields/sector-records.md` |
| Landing page or marketing site | `../business/marketing.md` (landing pages) → `search-and-discovery.md` → this checklist (tracking and consent) |

**Ask the user when:** the client is government, regulated finance or health (hosting, NCA, sector rules); users are consumers or businesses (VAT display, invoices); identity assurance is needed (Nafath vs phone OTP).

## Core knowledge

### Login and identity

- **Phone OTP:** Saudi mobiles only for SMS (`fields/contact-and-address.md`); sender ID registered with CST; code rules in `../language/communication-defaults.md`.
- **Social login:** on iOS, offering a third-party login (Google, Snapchat) also requires a privacy-focused login option; Sign in with Apple satisfies it (App Store guideline 4.8, **verify**). Google for Android-heavy audiences.
- **Nafath (النفاذ الوطني):** national single sign-on for identity-grade flows (financial onboarding, contracts, government services). Access is through a contracted integration; plan the onboarding time and never show a Nafath button that isn't wired (**verify** current onboarding route). Users know it: Absher recorded 448m transactions in 2025 and 500+ entities use Nafath (**secondary-only**), so identity steps are familiar and judged against government-app speed (**inferred**).
- **National ID or Iqama** collected only at the step that needs it, verified through the issuer (`forms-and-fields.md`, `fields/identity.md`).

### Messaging and notifications

- **WhatsApp Business Platform:** approved message templates for anything business-initiated, opt-in recorded per user, Arabic and English template variants, a route to a human (`../language/communication-defaults.md`).
- **SMS:** UCS-2 length limits (`../language/copywriting.md`), CST sender-ID types and quiet hours for promotional SMS (`../language/communication-defaults.md`).
- **Push:** marketing pushes avoid prayer times and follow `../business/marketing.md` Default 4 (pushes before 23:00); in Ramadan, shift to after iftar and late evening (`../core/calendar-time.md`). Transactional pushes go any time.
- **Email:** Arabic block first with `dir="rtl"`, plain-text fallback, unsubscribe in both languages.

### Tracking, cookies and consent

- Classify every tag: strictly necessary (session, security, cart) runs without consent; analytics, advertising pixels, heatmaps and session replay wait for consent (**inferred** from PDPL consent and purpose rules; SDAIA's consultation on marketing rules was open in 2026, **verify**).
- Consent banner in Arabic and English, with accept and reject equally easy and a settings link in the footer; record the consent version and time.
- Ad pixels (Snap, TikTok, Meta, Google) and analytics vendors usually process data outside the Kingdom: treat them as cross-border transfers and list them in the privacy notice (`../compliance/data-protection.md`). Prefer server-side conversion APIs with hashed, minimised fields.
- Keep personal data out of URLs, event names and analytics properties (`../compliance/data-protection.md` frontend rules).
- Measurement setup for campaigns: `../business/marketing.md` (performance marketing).

### Hosting and security

- Residency decision and cloud-region status: `../compliance/data-protection.md`.
- **NCA controls:** government entities and critical national infrastructure, and their vendors, follow NCA's Essential Cybersecurity Controls (ECC) and, for cloud, the Cloud Cybersecurity Controls (CCC); expect these in tenders and vendor questionnaires (**verify** which set the client applies).
- CDN and WAF in front of personal data: see the CDN note in `../compliance/data-protection.md`.

### Accessibility

- Target WCAG 2.1 AA (or 2.2) in both languages; test with VoiceOver and TalkBack in Arabic, where RTL reading order, mirrored icons and Arabic accessible names often fail.
- Government work follows DGA's standards and the national design system (`../language/communication-defaults.md`).
- Don't rely on colour alone (green/red) for state; Arabic fonts need larger sizes and line height than Latin (`arabic-ui.md` typography).

### Government clients

- `gov.sa` domain, DGA registration badge, Platforms Code (كود المنصات) design system, accessibility tools: `../language/communication-defaults.md`.
- In-Kingdom hosting and NCA controls as above; data classification per the client's data-management office.
- Procurement through Etimad and its rules: `../business/sales-ecommerce.md`.

### App stores and in-app payments

- Listing, keywords and screenshots: `search-and-discovery.md`.
- Digital goods and subscriptions sold in-app follow Apple and Google billing rules in the Saudi storefront; physical goods and services use local PSPs (mada, Apple Pay) (**verify** current store policy for KSA).
- Prices in the store are set in SAR, VAT-inclusive; check how each store handles Saudi VAT on your behalf (**verify**).
- Support and privacy URLs must have Arabic versions when the listing is Arabic.

### Privacy and social features

Reputational harm online is felt as a family matter, more heavily for women, and publishing people without consent can be a cybercrime (`../business/business-culture.md` Honour and face). Offer controls rather than assume either behaviour; defaults **inferred**, studies **secondary-only**:
- Profiles private or audience-selectable; avatar optional, non-face images allowed; editable display name, no public full name.
- No auto-tagging or location publishing; share cards carry no faces or family details by default; ask before showing a relative's name in invite flows.
- Reviews show first name and initial, or are anonymous.
- Leaderboards opt-in, among friends or teams, never public bottom ranks. Gamification itself is fine (one 2017 study found higher engagement in KSA).

### AI features

45% of internet users use AI tools, mostly as search (81%); women and under-30s lead, and global tools outrank local ones (CST 2025, **secondary-only**). Answer in Arabic with sources; route government-procedure questions to the official service; don't market "Saudi AI" as a benefit in itself (**inferred**). 2026 is the Year of AI (`../business/content-production.md`).

### Performance and devices

- Most traffic is mobile; mobile traffic is about iOS 51.6% / Android 48.4% (StatCounter, Sep 2026, **verify**): test both equally, on 4G and 5G.
- Subset and preload Arabic fonts; check that Arabic text doesn't flash or reflow on load.
- Probe `Intl` on real devices before relying on it (`arabic-ui.md`).

## Check before delivering

- [ ] Arabic and English both built and reviewed, with a language toggle on every screen; RTL layout and mirroring pass `arabic-ui.md`; iOS and Android tested equally.
- [ ] Profiles, reviews, leaderboards and share cards default to private, pseudonymous or opt-in.
- [ ] AI features answer in Arabic with sources and route government-procedure questions to official services.
- [ ] Login: phone OTP to Saudi mobiles; Nafath only if integrated; IDs collected late and verified with the issuer.
- [ ] No analytics, pixels or replay before consent; vendors listed as transfers; no personal data in URLs or events.
- [ ] Hosting matches the residency decision; NCA control set confirmed for government or critical clients.
- [ ] WhatsApp, SMS, push and email have opt-in, opt-out, Arabic templates and quiet hours for marketing.
- [ ] Prices SAR VAT-inclusive with the riyal sign; invoices per `../compliance/tax-einvoicing.md` where in scope.
- [ ] Accessibility tested with Arabic screen readers; government work uses the DGA design system.
- [ ] Store listings in Arabic with Arabic support and privacy pages.

## Sources

Telecom and messaging: CST. Cybersecurity: NCA. Government digital standards: DGA. Data protection: SDAIA. App-store billing: Apple and Google policy pages, which change often.

- NCA (ECC, CCC): https://nca.gov.sa
- DGA: https://dga.gov.sa ; Platforms Code design system: https://design.dga.gov.sa
- CST: https://www.cst.gov.sa
- Nafath: https://nafath.sa
- WhatsApp Business Platform policy: https://business.whatsapp.com/policy
- Apple App Store Review Guidelines (4.8 login services): https://developer.apple.com/app-store/review/guidelines/
- StatCounter KSA mobile OS: https://gs.statcounter.com/os-market-share/mobile/saudi-arabia ; SCOP eGaming 2025: https://scop.sa/wp-content/uploads/2026/01/eGaming-english-1-1.pdf
- Absher and Nafath 2025 (Saudi Gazette): https://saudigazette.com.sa/article/661351/saudi-arabia/ministry-of-interiors-absher-records-over-448-million-digital-transactions-in-2025
- AI use, CST 2025 (secondary): https://www.middleeastainews.com/p/45-of-saudi-internet-users-now-use
- Privacy and reputation studies: https://arxiv.org/pdf/1604.03626 ; https://onlinelibrary.wiley.com/doi/full/10.1002/isd2.12070 ; gamification (KSU 2017): https://skerg.ksu.edu.sa/ar/node/469
