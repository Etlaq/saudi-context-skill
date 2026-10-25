# Communication by channel

Tone and conventions per channel: government, B2B, consumer, social, service, transactional, one-to-one.

## Defaults

- **Arabic first for Saudi consumer and government content.** Give English readers the same information when an English version is provided. Identify the governing language for each legal document from its applicable rules and approved language clause; do not assume every bilingual document has the same rule.
- Government tone: formal, impersonal, calm, factual; plain words with no emoji, slang, puns or superlatives. The user is «المستفيد».
- Consumer tone: use familiar language and situations that fit the audience; keep humour light.
- Service tone: return greetings («وعليكم السلام»), explain the next step and respond promptly. Mirror the customer's language and register; use their name and title when known.
- Transactional messages: short neutral MSA (or bilingual), state the purpose, Western digits for codes.
- Humour stays observational, aimed at everyday life, and national feeling comes from green and heritage cues. Off-limits topics, plus the flag, emblem and leaders' images: `../business/business-culture.md`. Humour mechanics: `copywriting.md`.
- Respect the rhythm (`../core/calendar-time.md`): send outside Friday midday prayer and Maghrib/iftar; shift sends later in Ramadan.

## Decision guide

| Context | Language | Register | Tone | Dates |
|---|---|---|---|---|
| Government portal / notice | Arabic default, English toggle | Administrative MSA | Formal, reassuring | Hijri + Gregorian on official notices; Gregorian in service UI |
| Corporate / B2B | Bilingual; English-first acceptable for B2B tech/finance | MSA or plain professional English | Confident, measured | Gregorian |
| Consumer marketing | Arabic first | Neutral Saudi spoken; local dialect when targeting a region | Warm, playful | Gregorian; occasions by name |
| Customer service | Customer's language | Polite neutral Saudi spoken Arabic with MSA anchors | Hospitable | As the customer writes them |
| Transactional SMS / OTP / push | Arabic or bilingual | Short MSA | Neutral, explicit | Gregorian |
| Marketing push / SMS | Arabic first | Neutral Saudi spoken (`copywriting.md`) | Warm, brief | Gregorian; occasions by name |

Use MSA for notices and obligations, with active or passive voice as the sentence needs. Conversational campaigns can use dialect. In service recovery, acknowledge the problem, act and confirm the outcome in writing.

**Ask the user when:** brand voice is unknown; audience region, gender or nationality mix is unknown; the piece is for a government entity; content involves a promotion, influencer, health/financial/property claim, or SMS marketing; leaders, state symbols or official entities would appear.

## Core knowledge

### Government websites and portals
- `lang="ar" dir="rtl"` by default; English toggle in the header.
- Impersonal phrasing: «يُمكن للمستفيد…»، «تُقدَّم الخدمة عبر…». Use established Arabic terms («منصة», not «بورتال»).
- A service page usually covers: وصف الخدمة، المتطلبات، خطوات الخدمة، مدة الإنجاز، رسوم الخدمة، الأسئلة الشائعة، ابدأ الخدمة.
- Expected elements on registered portals: a `gov.sa` domain, the Digital Government Authority (DGA) registration banner/badge, accessibility tools and a skip link, privacy notice and personal-data rights pages, contact/complaints channels, and a cookie banner with a reject option.
- Label external links that leave `gov.sa`; use one digit system per page, Western or Arabic-Indic (`../localization/arabic-ui.md`).
- Prefer the DGA national design system (Platforms Code, كود المنصات) for government work; target at least WCAG 2.1 AA with RTL screen-reader testing.
- Name the state in full on first mention («المملكة العربية السعودية» / "the Kingdom of Saudi Arabia"), then «المملكة» / "the Kingdom". Use current official entity names; entities get renamed. Leader titles: `dialects.md`.

### Corporate and B2B
- Arabic-first for consumer-facing firms and government bidders.
- Show trust signals: CR/Unified Number, VAT number, registered address, a Saudi office and `+966` number, relevant licences/certifications.
- Use titles in bios («المهندس»، «الدكتور»), order by seniority. Link to Vision 2030 only where genuine.
- Claim only what is evidenced: government endorsement only when given, government logos only with approval, "No. 1 in the Kingdom" only when verifiable.

### Consumer marketing
- Dialect by target region (`dialects.md`): national campaigns → neutral Saudi spoken Arabic; Jeddah/Makkah → Hijazi; Eastern Province → Gulf flavour, each reviewed by a local.
- Seasonal tone and lines (Ramadan without party framing), including keeping Founding Day (22 Feb) and National Day (23 Sep) distinct: `copywriting.md`.
- Imagery: contemporary Saudi people and places, women in competent visible roles; taboos in `../business/business-culture.md`.
- Regulated areas: ad labelling («إعلان») and the Mawthooq licence, the MoC discount licence and genuine before/after prices, e-commerce disclosures, sector claim approval: the regulatory map in `../business/marketing.md`, required disclosures in `../business/sales-ecommerce.md`.
- Substantiate superlatives, keep urgency genuine, disclose any conditions on "free", certify any «حلال» claim, and compete without disparaging competitors.

### Social media
- X: news, announcements, public complaints. Official accounts post MSA with a label («#تنويه») and a link; acknowledge complaints publicly once, then move to DM. X reach is declining; formal consumer complaints go to MoC («بلاغ تجاري», 1900) (**secondary-only**).
- Snapchat, TikTok: dialect, face-to-camera, fast hooks, native creators; Snapchat reaches more women than men (88% vs 80%). Instagram: polished visuals, Arabic-first captions, used by ~41% of internet users (CST 2025, **verify**; figures in `../business/marketing.md`). LinkedIn: professional MSA or English. WhatsApp: default messaging; marketing is opt-in only.
- Arabic hashtags use underscores (#اليوم_الوطني_السعودي). Pause promotional content during national mourning.

### Customer service
- WhatsApp Business is the expected channel; IVR is Arabic-first. Bots must offer a route to a human («التحدث مع موظف»).
- Phrases: open «حيّاك الله في [العلامة]، معك [الاسم]، كيف أقدر أخدمك؟»; acknowledge «أبشر»; wait «لحظات من وقتك لو سمحت»; apologise «نعتذر لك عن الإزعاج، وحقك علينا»; close «فيه شي ثاني أقدر أخدمك فيه؟» / «في أمان الله».
- Address by name and title («أستاذ خالد» / «أستاذة نورة») in place of Egyptian «حضرتك» (`dialects.md`); use neutral phrasing when gender is unknown.
- Resolve before any regulator escalation, keep disagreement out of public view, compensate discreetly, and leave customers free to use regulator complaint channels (`../business/sales-ecommerce.md` Complaints).

### Transactional messaging
- SMS is regulated by CST's rules on curbing spam (Oct 2022 version; **verify**). Five message types: promotional «دعائية», service «خدمية», awareness «توعوية», warning «تحذيرية», personal «شخصية». Private companies may send promotional, awareness and service messages; government bodies awareness, service and warning; messages from outside the Kingdom only service or personal.
- Every promotional sender name carries the suffix `-AD`. Sender names are registered through the SMS provider and operator, not a public CST self-service page; allow lead time.
- Promotional and awareness messages (and calls) are barred 22:00–09:00 Saudi time; in Ramadan 01:00–12:00 (the text says «الثانية عشر مساءً»; provider guides read it as noon). Some providers stop earlier (Unifonic's guide: 21:45). The hours do not apply to service, warning or OTP messages.
- A registered sender ID does not replace consent: promotional SMS needs the recipient's explicit opt-in, consent buried in a privacy policy or service contract does not count, and the sender carries the burden of proving consent. Opt-out must work at any time, by traditional and electronic channels.
- An OTP message carries the purpose, the validity period and a do-not-share warning:
```
رمز دخول [الخدمة]: 482913
صالح 5 دقائق. لا تشاركه مع أحد.
```
Keep the Arabic message within one UCS-2 segment (70 characters; `copywriting.md`); send the English version separately to English-language users rather than both in one message.
- Payment OTPs name the amount and merchant. Emails: Arabic block first (`dir="rtl"`), subject in the user's language. Apply SMS-style quiet hours to marketing pushes too.
- OTP (**product default** from a Saudi app's specification or UX review): 6 digits, stored hashed, 5-minute expiry, 5 attempts, 3 sends per 15 minutes, through a Saudi SMS provider with the sender name registered before launch.
- Errors from the backend carry a code; the app renders the message in the user's language.

### One-to-one business communication
- Email: open «السلام عليكم ورحمة الله وبركاته،» then «أرجو أن تكونوا بخير.»; use titles and the respectful plural; ask softly («نأمل التكرم بـ…»); close «وتقبلوا خالص التحية والتقدير». In English, "Dear Eng. Khalid," and "Kindly…" are common conventions.
- WhatsApp: greet in full and identify yourself before the ask (a bare "Hi" reads as abrupt); business hours; text by default (in a 2025 scenario study of 485 Saudi WhatsApp users, text was chosen ~60% of the time and voice in under 10% of non-emotional situations); use voice notes when the other person accepts them, add a text summary, and confirm decisions in writing (rule **inferred**).
- Saying no: explain the constraint and offer an alternative («نعتذر منكم، يصعب علينا الالتزام بهذا الموعد، ونقترح…»). Read «نشوف» / «إن شاء الله خير» as "not yet" and ask for a concrete next step. Send recaps as documentation (`../business/business-culture.md` Meetings).

### Timing
- Post on weekday evenings and Friday; peak hours and the push cut-off: `../business/marketing.md` Default 4 (working week: `../core/calendar-time.md`).
- In Ramadan, move activity and support shifts later; content and viewing peak at night. Product notifications follow the Ramadan quiet hours and no-catch-up rule in `../core/calendar-time.md`.
- Push and lock-screen text that reveals fasting or prayer (suhoor, iftar, prayer reminders) gets an optional neutral cover, e.g. «عندك تذكير في [اسم التطبيق]».
- Service messages (order status, security, OTP) can go any time.

### Same message, three contexts
Scheduled maintenance, Sunday 01:00–03:00:
- Official: «#تنويه | تُجرى أعمال صيانة مجدولة على منصة [الاسم] يوم الأحد [التاريخ الهجري] الموافق [التاريخ الميلادي]، من الساعة 1:00 حتى 3:00 صباحًا. شاكرين تفهمكم.»
- Consumer banner: «الليلة من 1 إلى 3 صباحًا بنوقف التطبيق للصيانة. نرجع الساعة 3.» **[verify]** Use the full date on the screen, and promise the restart time only when operations can confirm it.
- Customer service: «حيّاك الله أستاذ محمد، حبينا نبلغك إن التطبيق بيكون تحت الصيانة الليلة من 1 إلى 3. لو احتجت أي شي، أبشر، إحنا موجودين.»

## Check before delivering

- [ ] Arabic-first, natively written; conversational vocabulary passes the `dialects.md` checks.
- [ ] Each channel matches its Defaults tone: ads warm, government and legal text free of dialect, emoji and jokes.
- [ ] Idioms recreated in Arabic; openers are full greetings, not "Hi [Name]!"; the November sale is «الجمعة البيضاء», not "Black Friday".
- [ ] Honorifics, acronyms and entity names are real and current.
- [ ] Every discount, influencer post and promotional SMS notes its licence or consent requirement.
- [ ] Every printed fee, hotline number and URL is checked against its source.
- [ ] Marketing sends miss Friday prayer and iftar and follow Ramadan quiet hours.
- [ ] Decisions are confirmed in writing; a voice note is hard to authenticate and quote, so it isn't the confirmation (threshold for signed documents: `../business/business-culture.md` Contracts).

## Sources

Before shipping, check advertising, discount, influencer, SMS, e-commerce and government-web rules with the regulator (MoC, GAMR, CST, DGA, SAMA, SFDA, REGA) or a licensed SMS provider's current compliance guide. Confirm leader titles and entity names against official media.

- DGA (Digital Government Authority): https://dga.gov.sa
- Ministry of Commerce: https://mc.gov.sa
- CST telecom complaints and regulation: https://www.cst.gov.sa
- CST, Regulations for Curbing Spam Messages and Calls «تنظيمات الحد من الرسائل والمكالمات الاقتحامية»: https://www.cst.gov.sa/ar/RulesandSystems/RegulatoryDocuments/ReductionofSPAM/Pages/default.aspx ; regulator text hosted by STC (read 25 Oct 2026; sections 4.3.10, 4.4.10, 4.6.6, 4.6.8, 4.6.11, 5.2.4): https://www.stc.com.sa/content/dam/corporatesite/common/business/pdf/RegulationsforCurbingSPAMMessagesCallspdfAR.pdf
- Provider guides: Taqnyat compliance https://taqnyat.sa/assets/download/compliance-en.pdf ; Unifonic sender ID https://docs.unifonic.com/articles/products-documentation/sms-06-sender-id-registration
- Mawthooq influencer licence overview: https://saudipedia.com/en/what-is-the-mawthooq-license
- E-Commerce Law summary: https://www.globalcompliancenews.com/2020/03/16/saudi-arabia-regulates-e-commerce/
- WhatsApp mode choice (Alsakaker, JLTR 2025): https://doi.org/10.17507/jltr.1603.15
- CST *Saudi Internet 2025*: https://www.cst.gov.sa/en/knowledge-center/reports/saudi-internet-25 ; MoC complaints Q3 2026, via Sabq: https://sabq.org/article/7omswt4
