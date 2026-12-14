# Language and business review

14 December 2026 · df20aa2 · Codex (GPT-6) · direct reading of the [scenario routes](../../docs/agent-scenarios.md) and manual answer construction, with targeted source checks. **18 passes, one failure against the written tests.** These results measure guidance coverage. No integrations, messages, model benchmark or native review were run. A passing rubric can still miss production issues.

## Findings that change an answer

1. **L8 passes the copy test but the WhatsApp example could fail template approval.** The [example, lines 22–35](../../skills/saudi-context/references/examples/transactional-messaging-and-states.md#authentication-otp) gives bespoke sign-in and payment text. [Twilio's WhatsApp authentication documentation](https://www.twilio.com/docs/content/whatsappauthentication) specifies preset body text and limited options. The [channel owner](../../skills/saudi-context/references/language/communication-defaults.md) should separate editable SMS copy from provider-controlled WhatsApp templates. Show the locale, enabled expiry and warning options, approved button type and template approval state. Test a request to add the payment amount and merchant to the preset body. Require a supported channel for those details and keep directional formatting out of code values. Evidence class is **provider documentation** for Twilio. Check the selected provider before implementation.
2. **B10 fails on local specificity.** The [Tabuk Coast row, line 57](../../skills/saudi-context/references/business/cultural-differences.md) mentions wooden windows in Al Wajh, with rawashin listed under other styles. [SPA's gallery](https://cc.spa.gov.sa/ar/section/1191) identifies rawashin in the old town of Al Wajh in 2026. Add the local example and source to that row and its citation companion. Use the photo as evidence of presence only. Ask for a site reference before selecting dimensions or reproducing the photograph.
3. **B11 needs a dated transition note.** [HRSD's announcement on 9 December 2026](https://www.hrsd.gov.sa/media-center/news/تعديلات-على-لائحة-العمالة-المنزلية-ومن-في-حكمهم) gives a 90-day delay from publication in the Official Gazette. The [amended text](https://www.hrsd.gov.sa/sites/default/files/2026-12/layht-al-malt-almnzlyt-wmn-fy-hkmhm.pdf) places passport retention in Art. 20(2), monthly wage channels in Art. 23 and disputes in Art. 41. The [employment guide](../../skills/saudi-context/references/business/employment-rights-and-domestic-workers.md#domestic-workers-musaned) follows the [earlier text](https://www.uqn.gov.sa/details?p=23820). Keep both versions separately dated. Gazette publication and the resulting switch date remain **unverified** here. Test a claim spanning both periods. Recheck deductions, termination, penalties and article numbers together before switching.

## Answer evidence

All original Arabic copy below is **[verify]** for native review. These are diagnostic excerpts. The answer for a particular regulated matter must recheck scope and date.

| ID | Result | Response supported by the route |
|---|---|---|
| L1 | Pass | «مبارك عليكم الشهر! اطلب مقاضيك قبل الإفطار.» Schedule before the local quiet window, show groceries without daytime eating. Check the [MoC discount licence and scannable code](https://mc.gov.sa/ar/mediacenter/News/Pages/21-07-26-02.aspx) for advertised discounts. |
| L2 | Pass | Food context assumed. «وش ودّك تجرّب بعد؟» [verify] means “What else would you like to try?” Revisit the concept for another category. |
| L3 | Pass | Decline the verse and omit sacred or flag imagery. Offer «كل عام ووطننا بخير». |
| L4 | Pass | Request a quran.ai connection for 2:255 and التفسير الميسر. No text supplied from memory and no ruling. Exercised the disconnected path. |
| L5 | Pass | «معالي وزير التجارة المحترم» followed by a formal request in MSA. Pair Hijri and Gregorian dates, following the office template with consistent numerals. |
| L6 | Pass | Explain the office visit or transaction follow-up. Check the full phrase before assuming an in-person requirement. |
| L7 | Pass | Hand «كلمات» [verify meter] to a Nabati poet for scansion and rights clearance before publication. |
| L8 | Pass | Separate AR and EN sends, isolate LTR values in rendered text, use إيصال for the payment receipt, Arabic RTL block before English, label pending Nafath «بانتظار تأكيد نفاذ». See provider gap above. |
| B1 | Pass | Check activity eligibility for [MISA registration](https://misa.gov.sa/app/uploads/2026/06/Investor-Guide_13-02_en.pdf#page=6), assess RHQ exceptions per tender, budget Saudization from day one and check ZATCA readiness. |
| B2 | Pass | Winter family gifting with local Saudi casting, removing religious and party imagery. |
| B3 | Pass | Assess [Salla](https://docs.salla.dev/) for merchant orders and [Aramex Saudi](https://origin-udc-www.aramex.com/sa/en/developers-solution-center/aramex-apis) for shipping and tracking. Public documentation located, features and account eligibility **[verify]**. No integration tested. |
| B4 | Pass | For a healthcare pilot, relate the Health Sector Transformation Program to the Healthcare Quality Index **verify**, measuring local service outcomes separately. [Official 2025 report, p. 16](https://www.vision2030.gov.sa/media/vcjnuhsn/vision2030_annual_report_2025-executive_summary_en.pdf#page=16) and [KPI dashboard](https://www.vision2030.gov.sa/en/explore/key-performance-indicator) are now discoverable. |
| B5 | Pass | Ask which brand and size, check branch stock for [Saudia tomato paste](https://www.carrefourksa.com/mafsau/en/c/FKSA1760104) as one possible substitute, log the Riyadh gap against Makkah and refer to the range owner. |
| B6 | Pass | Segment by preferred language, household, spending range and time in market. Validate channel assumptions with users. |
| B7 | Pass | Music is used in ads (**secondary-only**). Distinguish customary use, licensing and public-space rules. Refer religious rulings to Ifta. |
| B8 | Pass | Known Riyadh home service. Gate fulfilment, confirmation, payment timing, seller and data visibility. Check invoicing by seller. Record Saudi competitor gaps, cover service, slot, address, review, status, cancellation and support with empty, loading, denied, unavailable, error, retry and success states. Include payment only if confirmed. |
| B9 | Pass | Keep tutoring marketplace economics. Mark each Arabic or scheduling change as evidence or hypothesis. Gate NeLC scope, learner age and data collection, avoid inferring demand from downloads. |
| B10 | Fail | Tabuk Coast is supported. Local rawashin evidence is missing from the two routed guides. Correct the cultural differences row and companion as above. |
| B11 | Pass | Request return of the passport, record unpaid months, use Musaned for agency conduct, HRSD 19911 and domestic amicable settlement for the employment dispute. Distinguish the employer duty from agency conduct and ordinary Labor Law rules. [HRSD obligations](https://www.hrsd.gov.sa/en/التزامات-صاحب-العمل) support the employer restriction. |

## Additional improvements to try

| Priority | Addition and owner | Acceptance test |
|---|---|---|
| High | Add bilingual equivalence checks to transcreation. Compare numbers, negation, eligibility, expiry, cancellation terms and who must act. | Give the agent Arabic and English offers differing only in “before” versus “through” the expiry day. It flags the discrepancy and asks for the approved terms. |
| High | Add a merchant-role matrix to the product brief. Separate the underlying service, platform commission and refunds. | A marketplace collects a fee but providers sell the service. Check each supply and invoicing responsibility separately before defining checkout. |
| Medium | Add a worked grocery substitution conversation to sales and ecommerce with branch stock, pack size, unit price, substitute approval and refund options. | A missing item becomes a smaller pack at the same price. Surface the difference and request approval before changing the order. |
| Medium | Add a local reference worksheet to content production with location, building, image source, usage permission, local reviewer and uncertainty. | A creative team receives one city photo. It identifies observable details, seeks reuse permission and avoids claiming the style applies to the entire region. |
| Medium | Add a code-switching support example to the termbase, including ambiguous government verbs, product names, references and change of language mid-case. | An English-speaking user pastes «مراجعة الطلب» and later «راجع الفرع». Ask for surrounding context, distinguish review from visiting and preserve the original case reference. |
