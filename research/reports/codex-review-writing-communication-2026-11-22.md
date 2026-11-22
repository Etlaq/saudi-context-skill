# Codex review — writing, communication and documentation

Date: 22 November 2026. Repository: Saudi Context Skill. Scope: the requested language, localization, business and core references; every language/localization citation file, including `citations/localization/fields/`; and the 13 cards in `province-deep-research-2026-11-22.md`. Additionally inspected `business/official-documents.md`, the proposal outline in `business/sales-ecommerce.md`, and the native-review sheet to resolve cross-references.

**Verdict: REVISE before promoting the province draft into skill defaults.** The register framework is useful, but one purported Najran language is fictional, regional guidance conflicts across owners, and several form/document instructions exceed their evidence. No completed local-review sign-off is recorded in the inspected materials. This review does not certify native naturalness or every unrelated geographic, commercial or vendor claim.

Review only: this reviewer has not applied the required source edits below. Other workspace edits arrived during review; the final check identified the Hadraic claim already promoted into dialects.md. Line anchors describe the inspected snapshots; use quoted text if concurrent edits shift them. PASS means acceptable for this review's scope, not independent certification of every sentence. CONDITIONAL means usable only with its existing evidence/native-review qualifications. REVISE identifies concrete corrections.

## Required edits, in priority order

### 1. Remove fictional Hadraic material — high priority

`research/reports/province-deep-research-2026-11-22.md:104`, `:147`, and the proposed dialect-file change at `:167` introduce “Hadraic Najrani”, its suffix and a “Hadronic” orientation block. The discoverable source is a **constructed language**, not field research. Its author explicitly describes creating it; the same page invents Najrani and Sharori varieties. Remove the entire claim and proposed block, rather than retaining an UNVERIFIED label. A final workspace check found the same fictional material had also been added concurrently to `references/language/dialects.md:111`; remove that live reference block too. Do not substitute Hadramitic, Hadrami or a Modern South Arabian language by name association. [Creator's Hadraic page](https://conworkshop.com/view_language.php?l=HADR).

Replacement: **[MSA; regional research status]** «لم تُعتمد في هذه البطاقة أمثلة للهجات نجران. تُستخدم الفصحى أو الصياغة السعودية المحايدة إلى أن يراجع النص كاتب محلي من الجمهور المستهدف.»

### 2. Align the regional-copy rule and record actual review — high priority

`language/communication-defaults.md:48` says Eastern Province → “Gulf flavour”. Replace that with: **“Eastern Province: no single dialect; define the city/community and use a local writer or reviewer. Otherwise use plain MSA or the brand's neutral Saudi conversational voice.”** This resolves the contradiction with `dialects.md`, Regional dialects and the Eastern card. Adding «وايد» is not a localization method.

Apply the reviewer rule to Riyadh, Qassim, Hail, Makkah and Madinah too. Familiarity with Najdi/Hijazi does not establish province-wide wording. A qualified contracted reviewer satisfies the rule; the repository does not establish a requirement for a permanent local employee. No actual campaign with local staffing was supplied, so absence of staffing evidence is a launch gate, not proof someone has deployed imitation copy.

In each card record: target city/community, channel, register, author/reviewer, date, approved lines, and remaining concerns. Regional phonology is orientation, never an accent-generation recipe. Replace categorical “all Saudis/this province says” language with scoped observations. Urban Hijazi is not coextensive with the Makkah or Madinah administrative regions. A Jeddah qaf study supports the /g/ contrast in its sample, not every resident's pronunciation. [Primary Jeddah/Cairo study](https://www.scirp.net/journal/paperinformation?paperid=113618).

### 3. Restore the free-text contract where evidence is absent — high priority

`localization/fields/sector-records.md:25` accepts Istimara serials only at 8–10 digits while saying the length is not officially documented. Replace with trimmed issuer text, preserve leading zeros, and treat observed lengths as nonblocking hints. The GSL row also imposes an unsubstantiated alphanumeric suffix: retain only a source-supported prefix hint until the actual issuer specification is linked. Generic policy/MRN lengths must be labelled product limits; NPHIES `subscriberId` limits bind that interface, not every local medical identifier.

`forms-and-fields.md` groups formats, algorithms, mappings and naming conventions under “accept as free text”. Split these concepts: an unavailable checksum does not erase a documented identifier length; an unavailable bank-code map means accept an otherwise valid IBAN without deriving a name; unavailable address-letter semantics means do not decode; an undocumented identifier shape means trimmed issuer text with no invented regex.

`fields/identity.md:43` derives a generic passport-input rule from a specific MRZ layout. Scope it explicitly to the supported document standard and keep the visual/document value separate from MRZ filler/parsing. It is not an official Saudi passport-number specification. Preserve the existing four-part-name qualification: require those parts only where the issuer/API requires them, accept other legal structures and mononyms. [ICAO Doc 9303 Part 4](https://www.icao.int/sites/default/files/publications/DocSeries/9303_p4_cons_en.pdf).

### 4. Correct the HR certificate and distinguish conventions from requirements — high priority

`business/operations.md:123` omits **the final wage** from the experience/service certificate. Add it. The statutory certificate is supplied on request when employment ends, without charge, and must not contain material that harms reputation or employment prospects. A positive conduct line is optional, not a statutory requirement. The warning outline should cite the current notice/investigation and appeal provisions, rather than inventing a province-specific process. [HRSD, work relations, Arts. 64 and 69–72](https://www.hrsd.gov.sa/علاقات-العمل?trk=public_post_comment-text).

`operations.md:11,119–127`: dual dates, bilingual letterhead, salary in words, a stamp, and “without liability” are template/recipient practices unless a particular rule requires them. Require a VAT number only where applicable; do not invent one for a nonregistered employer. “Without liability” cannot replace accuracy or statutory duties. Bank KYC varies by entity and bank: use a scoped checklist, confirm the current bank requirements, and never infer account ownership from IBAN validity.

Employment Arabic precedence is supported by Labor Law Art. 9. Keep it for employment documents; do not generalize it to every B2B contract. A prevailing-language clause must fit the applicable law and buyer's terms. [HRSD, general provisions](https://www.hrsd.gov.sa/التعريفات/الأحكام-العامة).

### 5. Fix messaging scope and sender-registration inconsistency

The 2022 regulator text hosted by STC supports promotional `-AD`, explicit promotional consent, and promotional/awareness restrictions at 22:00–09:00, with Ramadan 01:00–12:00 as operationally interpreted. It literally uses «الثانية عشر مساءً»; keep the noon/provider caveat and verify the provider's current implementation. These are national rules, not province-specific ones. Do not use a service classification to hide an offer. The text also contains a sender-frequency provision; check it when making a complete compliance checklist. [Regulator text, §§4.3.10, 4.4.10, 4.6 and 5.2.4](https://www.stc.com.sa/content/dam/corporatesite/common/business/pdf/RegulationsforCurbingSPAMMessagesCallspdfAR.pdf).

`digital-product-launch.md:34` says sender ID is registered “with CST”; align it with `communication-defaults.md:67`: registration through the licensed SMS provider/operator under CST rules. Its push section calls quiet-hour sends “barred”; label applying the SMS window to push as a product policy unless a directly applicable rule is cited. `calendar-time.md`, Notifications needs the same distinction. Keep personal reminders, marketing and urgent transactional notices separate.

`digital-product-launch.md:41` requires approved templates for anything business-initiated. Replace with the actual Business Platform rule: free-form replies are allowed inside the 24-hour customer-service window opened/reset by a user message; outside it, use approved templates. Keep permission/opt-out records and an escalation route. Do not present this as a rule for ordinary personal WhatsApp chats. [WhatsApp Business Messaging Policy, updated 23 September 2026](https://business.whatsapp.com/policy).

### 6. Correct telephone evidence and address presentation

`fields/contact-and-address.md:26` says operator prefixes are not published by CST. This is false: CST's July 2026 communication published by ITU names allocations. Replace with “allocations are published, but number portability means a prefix does not prove the current operator.” Keep `+9665XXXXXXXX`, national significant number `5` + eight digits, and OTP as proof of current control only. [ITU publication of CST's Saudi numbering communication](https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000B70006PDFE.pdf).

The address table lists the short address alongside six underlying address components. Call the short address an alternative compact representation, not a seventh underlying component. Building and secondary/additional numbers are four digits; postcode five; street, district and city complete the six. Do not decode letters or block a city/postcode combination using the unofficial first-digit map. [SPL National Address](https://splonline.com.sa/en/national-address-1/).

### 7. Resolve copy and typography contradictions

- `copywriting.md:98`: replace “One register per screen” with “One register per sentence/string; a spoken headline may sit above MSA system labels.” This matches `dialects.md:13`.
- `copywriting.md:103`: replace “screenshots are RTL-mirrored” with “capture the actual localized RTL interface; mirror only directional elements.” Never flip logos, photos, maps, plates or the riyal sign.
- `dialects.md` checklist says religious formulae appear only in letters/occasion greetings, while its own service examples use «حيّاك الله» and «يعطيك العافية». Explicitly allow established service courtesies; keep sacred quotations and religious sales hooks excluded.
- `glossary.md` and `fields/lists.md` preserve fixed «هـ» forms while copywriting/UI ban tatweel. State the exception: no decorative U+0640 stretching in UI/body strings; preserve exact documentary abbreviations/codes where required. This is not permission for «اطــــلب».
- Treat the 2–6-word headline range, imperative CTA range and Western-digit choice as house defaults, not documented province preferences or legal limits. No identifiable “Nonuman” source or rule was found; do not add an attribution. If it refers to a supplied brand method, that source remains missing.
- «وش/ليش/وين/الحين/مرّة/أبغى/تبغى» are candidate brand-voice vocabulary, not a required bundle or proof of national neutrality. A Jeddah-only brief may use reviewed urban Hijazi; do not recommend Hijazi as the default for every western-region resident.

### 8. Upgrade legal and title citations without overstating them

The symbols restriction need no longer rely only on newspapers: Decision 136 is available in the official gazette. Keep Quran/hadith and Kaaba imagery out of advertising; distinguish the broad legal symbols restriction from conservative brand decisions such as omitting every crescent motif. [Decision 136](https://www.uqn.gov.sa/details?p=26763).

`dialects.md:76–85`: use the recipient office's published style as controlling. Genealogy is orientation for royal styles, never a reliable generator of a title from a surname; civil rank is distinct from royal address. The معالي/سعادة distinction should not imply that only deputy ministers can hold excellent rank. An official Commerce release attests «معالي» for a deputy minister at excellent rank. [Commerce title example](https://mc.gov.sa/ar/mediacenter/News/Pages/20-03-25-03.aspx). No evidence establishes a province-specific honorific system.

`poetry.md:93–98`: the gazette confirms the 2026 law, life-plus-50 economic rights for the relevant author category, and the listed maximum imprisonment/fine. Add Art. 7 for perpetual moral rights; clarify repeat-offence timing includes the sentence period and three years after execution/pardon. Do not infer quotation permission for ads from catalog access or a data licence. [Copyright Law, Arts. 7, 22, 27, 47–48 and 61](https://www.uqn.gov.sa/details?p=28845).

The request's “prison AQ vs AQM” has no defined expansion or matching rule in the inspected files. It is unresolved, not silently interpreted. If it means the poetry penalty, the primary source is Umm al-Qura as above; otherwise the intended acronym/document is needed.

## Province-by-province release verdict

All 13: official notices, binding documents, labels and identifier formats use the national MSA/issuer rules. None has evidence for its own numeral, SMS, IBAN, HR-letter or honorific regime. The postal digits in card headings must carry “unofficial postal-zone hint”, not look like ISO-code derivations.

| Card | Verdict for writing/localization | Required local-review item |
|---|---|---|
| SA-01 Riyadh | CONDITIONAL: Najdi orientation; national neutral is a product voice, not every resident's dialect | Review وش/وين/الحين and أبي versus أبغى for target audience; no universal youth-convergence claim without a study |
| SA-02 Makkah | REVISE: do not equate an entire province with urban Hijazi | Separate Jeddah, Makkah, Taif and other communities; review إيش/فين/دحين and future forms |
| SA-03 Madinah | CONDITIONAL: keep AlUla/Elawi lexicon unverified | Madinah, Yanbu and AlUla need distinct audience checks; no extrapolation from Jeddah |
| SA-04 Eastern | CONDITIONAL: card's diversity and anti-وايد rule are sound; fix conflicting owner | Select Dammam/Khobar, Al-Ahsa, Qatif or other target; local author/reviewer, not generic Gulf accent |
| SA-05 Qassim | CONDITIONAL: Qassimi orientation only | Review حنّا/الحين/مرّة in context; do not manufacture regional phonetic spelling |
| SA-06 Hail | CONDITIONAL: retain no invented Hail-only lexicon | Hail reviewer for any dialect script/VO; Shammar is not a script template |
| SA-07 Tabuk | CONDITIONAL: neutral/MSA fallback is correct | Scope any Bani Atiyah/Duba linguistic source to its actual sample; no suffix imitation |
| SA-08 Northern Borders | CONDITIONAL: specific lexicon remains unverified | Recruit from actual Arar/Rafha/Turaif audience; “Najdi base” is not approval for local copy |
| SA-09 Jazan | CONDITIONAL: no generated Jazani vocabulary | Source and scope the am- observation; reviewer from intended coastal/highland/island community |
| SA-10 Najran | REVISE — blocked for factual promotion by fictional Hadraic claim | Remove fiction; obtain real linguistic sources and a Najran reviewer before any localized dialect |
| SA-11 Al-Bahah | CONDITIONAL: Ghamdi/Zahrani orientation, no lexical authorization | Review actual community and placement; no automatic spelling imitation |
| SA-12 Al-Jawf | CONDITIONAL: retain phonology/lexicon uncertainty | Sakaka/Qurayyat/other locality review; classification alone does not license voice imitation |
| SA-14 Asir | CONDITIONAL: do not treat “southern” as one dialect | Review target highland/coastal/local community; source reported hal-hin/eish before promotion |

These verdicts verify whether the writing advice is appropriately constrained. They do not independently validate every phonological detail in the compact research cards, which lack inline passage-level linguistic references.

## Copy checks and corrected Arabic examples

All examples below are editorial drafts, **not native-approved regional copy**. Bracketed claims/dates require the actual business facts. The dialect tags state intended register, not certification.

| Use / tag | Suggested text | Review note |
|---|---|---|
| [Plain MSA; national UI] | «تسجيل الدخول» · «متابعة» · «إرسال» | Verbal-noun system labels; no full stops |
| [Neutral Saudi spoken; national marketing draft] | «اطلب الحين» · «شوف العروض» | Imperative marketing CTA; do not place in an official notice |
| [Neutral Saudi spoken; support draft] | «حيّاك الله، كيف أقدر أخدمك؟» | Service warmth; «أبشر» only when the action can be fulfilled |
| [Neutral Saudi spoken; support draft] | «يعطيك العافية. تم تحديث عنوان التوصيل.» | Separate courtesy and confirmed factual update |
| [Urban Hijazi; Jeddah-only draft] | «إيش تحتاج؟ شوف العروض.» | Target-city reviewer required; avoid adding dialect markers merely for display |
| [MSA; Eastern campaign fallback] | «توصيل إلى الخبر. تحقّق من الموعد المتاح.» | No manufactured “Eastern” وايد; delivery coverage must be real |
| [Administrative MSA; government notice] | «تنويه: تتوقف الخدمة يوم [اليوم والتاريخ] من الساعة 1:00 إلى الساعة 3:00 صباحًا لإجراء الصيانة.» | Replaces informal «بنوقف التطبيق» in government notices; compute weekday/date |
| [Administrative MSA; director letter] | «سعادة مدير عام [الجهة] المحترم، السلام عليكم ورحمة الله وبركاته، وبعد: نفيد سعادتكم بأن [المعلومة].» | Confirm actual recipient title; use معاليكم/سموكم only when attested |
| [MSA; salary certificate] | «نفيد بأن [الاسم كما في السجل] يعمل لدى [المنشأة] بوظيفة [المسمى] منذ [التاريخ]، ويتقاضى أجرًا شهريًا إجماليًا قدره [المبلغ] ريال سعودي، وفق التفصيل المرفق.» | Match payroll; add recipient-required identification and authentication |
| [MSA; service/experience certificate] | «تشهد [المنشأة] بأن [الاسم] عمل لديها في مهنة [المهنة] من [التاريخ] إلى [التاريخ]، وكان أجره الأخير [المبلغ] ريال سعودي. أُصدرت هذه الشهادة بناءً على طلبه دون مقابل.» | Use feminine agreement where appropriate; no disparagement |
| [MSA; employment bilingual clause draft] | «حُرّر هذا المستند بالعربية والإنجليزية، ويُعتمد النص العربي عند الاختلاف.» | Employment scope; qualified review before contractual use |
| [Neutral Saudi spoken; Ramadan greeting draft] | «مبارك عليكم الشهر» | Standalone greeting; no verse or discount-code pun |
| [MSA; seasonal labels] | «يوم التأسيس» · «اليوم الوطني السعودي» · «عروض الجمعة البيضاء» · «يوم الأم، 21 مارس» | Distinct occasions; no unsupported annual slogan |
| [MSA; validation] | «تعذّر تأكيد الرقم. يُرجى مراجعته كما يظهر في المستند.» | No claim that a checksum failure proves an invalid identity |

Headline length: 2–6 words is a flexible starting point. Distinguish non-human plural agreement («العروض متاحة»، not «العروض متاحون») from any named headline method. CTAs such as «اطلب الحين» are supported as repository examples, not a measured conversion claim.

Numbers and typography: Western 0–9 is the repository's digital default; Arabic-Indic is an explicit product/editorial choice, not a regional assignment. Accept both plus Persian digits on input. Use «،» and «؟», limited disambiguating tashkeel, and no decorative tatweel. Arabizi belongs only to deliberately playful youth/social contexts and search aliases, never government notices, financial disclosures or system UI. No province-specific numeral preference was established.

Seasonality: Founding Day is 22 February/1727 heritage; National Day is 23 September/1932 unification and has its own edition/identity. Mother's Day 21 March is a regional marketing occasion, not a statutory Saudi holiday. White Friday is the house copy choice, not an established legal ban on the phrase Black Friday. Keep Quran/hadith and Kaaba imagery out of sales creative. The existing calendar separates fixed observances and provisional religious dates; preserve that distinction. [Founding Day official site](https://www.foundingday.sa/), [Saudi National Day identity owner](https://www.gea.gov.sa/nd/). Mother's Day source supplied in the repository is [Google's regional marketing research](https://www.thinkwithgoogle.com/intl/en-145/consumer-insights/consumer-trends/mothers-day-2022-mena); it was not independently re-fetched in this review.

Communication: the inspected official maintenance example is MSA; **no informal government-notice example was found**. Consumer/support examples must stay visibly labelled. Official X posts follow government MSA even though consumer X replies may be conversational. Snap/TikTok tone is a creative default, not evidence of province-specific audience preference.

## Format and documentation findings retained

- Region identifiers match the 13-code ISO set: SA-01 through SA-12 plus SA-14; no SA-13. The live ISO OBP requires JavaScript; ISO's published full Saudi entry independently corroborates the mapping. [ISO newsletter, Saudi entry p. 62](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-3_2011-12-13.pdf).
- `fields/lists.md` correctly labels its city table as curated, not SPL-complete. Al-Ahsa can refer to a governorate/oasis rather than a specific city; distinguish entity types when moving to issuer city IDs. The draft proposes adding Khamis Mushait, which is already in the starter table. Do not replace SPL identifiers with internal slug assumptions.
- National ID/Iqama 10-digit structure and verification-digit existence are official; the Luhn formula remains community/de facto. Preserve override and issuer verification. Do not apply Luhn to visitor/pilgrim numbers without evidence. [SAMA Appendix C](https://rulebook.sama.gov.sa/en/node/2420).
- The UNN starting with 7 as primary/sole establishment identifier is supported. The repository's claim that its exact length is inferred must remain next to the default/regex, including at `business-and-money.md:7`; a claim later in the table does not cure an unconditional top-level instruction. [SAMA circular 106900951](https://rulebook.sama.gov.sa/en/node/10428).
- Saudi IBAN length/mod-97 and VAT shape must retain their issuer/standard provenance; validity is not ownership, tax status or KYC. Unknown bank mapping must never reject a valid IBAN. ZATCA XML v1.2 BR-KSA-40 and BR-KSA-44 confirm the applicable VAT number is 15 digits beginning and ending with 3. [ZATCA standard, p. 56](https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf). The direct SWIFT registry fetch failed in this review, so the exact registry structure remains a source-refresh item; no new bank codes are certified here.
- Official letter skeleton is an adaptable convention: letterhead, reference, date(s), attachments, subject, confirmed addressee/title, greeting, reference/context, action, close, signatory/authentication. Dual dating follows the issuer's template, not province. A local Node/ICU probe matched 19 October 2026 to 8 Jumada I 1448, as used in the HR example; this is a converter check, not an official announcement.
- The actual 12-section B2B outline exists in `business/sales-ecommerce.md:124–136`, not the three business files named in the reading list. Its sections are cover letter; executive summary; needs/scope; methodology; experience; team; relevant Vision alignment; local content/Saudization/knowledge transfer; timeline; commercial terms; legal terms; appendices. PASS as a suggested outline, subordinate to the RFP; not a national prescribed format. Omit inapplicable claims rather than inventing local-content or Vision evidence.

## Verdict per requested content file

Paths below are relative to `references/`, except the report row.

| File | Verdict | Required edit or retained qualification |
|---|---|---|
| language/dialects.md | REVISE — HIGH | Remove concurrently added fictional Hadronic/Hadraic block at line 111; title lookup before genealogy inference; clarify service-formula exception; require target-region review everywhere |
| language/copywriting.md | REVISE | Register/screenshot/tatweel consistency; label length/numerals/White Friday as house defaults; strengthen symbols citation |
| language/communication-defaults.md | REVISE | Remove Eastern “Gulf flavour”; keep verified SMS clauses and noon caveat; separate national law from platform/channel convention |
| language/transcreation.md | CONDITIONAL | Good brief/back-gloss/native-review workflow; termbase preferences are not official bans; approval must use actual payment state |
| language/glossary.md | REVISE | Fixed هـ exception; slogan dates require owner verification; no geographic exclusivity from vocabulary rows |
| language/arabic-slop.md | CONDITIONAL | Evidence labels/context rule are good; examples such as same-day/two-day delivery must be explicitly hypothetical and replaced by verified facts |
| language/poetry.md | REVISE | Add Art. 7 and accurate recidivism timing; region/form selection is editorial; poet and rights review remain required |
| language/religious-text.md | CONDITIONAL | No sacred text in ads; primary edition/grading required; connector availability is not authenticity or an obligation to install a tool |
| language/speech-technology.md | REVISE | Scope output-format/timestamp capabilities to exact model; “OpenAI can emit SRT/VTT” must not imply all GPT/Realtime models; dialect quality still needs local audio evaluation |
| localization/forms-and-fields.md | REVISE | Separate unknown shapes from unknown algorithms/mappings; carry qualifications into decision-table defaults |
| localization/fields/identity.md | CONDITIONAL | Retain document-based names and de facto Luhn override; scope passport rule to supported standard; fuzzy name matching must not prove identity or merge people automatically |
| localization/fields/contact-and-address.md | REVISE | Published operator allocations; six address components plus short form; retain unofficial postal hint |
| localization/fields/business-and-money.md | REVISE | Put inferred UNN length beside default; avoid absolute “SAMA publishes no list” without dated search; unknown bank accepted |
| localization/fields/sector-records.md | REVISE | Remove unsupported Istimara length gate; scope GSL and generic health/policy limits |
| localization/fields/lists.md | CONDITIONAL | ISO codes correct; city list curated; fixed documentary code exception; no invented regional fields |
| localization/lists.md | MISSING PATH | No such file; the requested lists material is `localization/fields/lists.md`, reviewed above |
| localization/arabic-ui.md | REVISE | Reconcile tatweel exceptions; source riyal-placement interpretation directly before treating it as mandatory; runtime observations stay dated |
| localization/digital-product-launch.md | REVISE | Correct SMS registration and WhatsApp window; mark push hours as policy; Arabic-first/OTP defaults are not provincial findings |
| localization/license-plates.md | CONDITIONAL | Mapping/reversal is explicitly secondary/photo-based; no province-specific alphabet; preserve documented type distinctions; confirm older/motorcycle claims before broad support |
| localization/search-and-discovery.md | CONDITIONAL | Good original-text preservation and scoped normalization; practitioner query hypotheses require logs, not invented regional SEO demand |
| business/content-production.md | REVISE | Keep target-region casting/native listen; align law versus conservative imagery/AI-disclosure policy; no province platform-performance claims |
| business/product-research.md | PASS | Separates observation, inference, recommendation and unknown; supplies appropriate gate for all cards |
| business/operations.md | REVISE | Final wage/service certificate; template versus statutory obligations; scoped KYC/Arabic precedence |
| core/calendar-time.md | REVISE | Preserve converter/provisional-date rules; identify push quiet hours as policy derived from SMS, separate from personal-reminder defaults |
| core/government-directory.md | REVISE | Remove inference from failed search that no ministry was created/merged; verify live office/title rather than freeze names |
| research/reports/province-deep-research-2026-11-22.md | REVISE | Remove fictional Hadraic; add per-card sources/reviewer gates; correct “CDST” to CST; keep postal hints unofficial; no promotion of §4 gaps as facts |

Additional cross-reference verdicts: `business/official-documents.md` CONDITIONAL (issuer/template and governing-language qualifications are useful; bank/stamp requirements stay scoped); `business/sales-ecommerce.md` proposal outline PASS as an adaptable editorial structure only. No broader legal/procurement audit is implied.

## Verdict per citation file

Paths relative to `references/citations/`. These verdicts assess evidence fit and traceability for this review. A listed URL is not proof it was successfully retrieved today.

| File | Verdict / required action |
|---|---|
| language/arabic-slop.md | CONDITIONAL: retain distinctions among criticism, vendor style guide, measured model behavior and reader preference |
| language/communication-defaults.md | REVISE: cite clauses in the retrieved regulator PDF; add current WhatsApp policy/window; root DGA URL alone does not prove every portal requirement |
| language/copywriting.md | REVISE: add gazette Decision 136 and primary Founding Day identity; do not present secondary Mother's Day/White Friday advice as statutory |
| language/dialects.md | REVISE: add primary linguistic studies by variety and official title examples; Wikipedia/vendor city-word pairings cannot certify 13 provinces |
| language/glossary.md | CONDITIONAL: usage attestations establish occurrence, not nationwide exclusivity; Arabizi source was previously inaccessible and remains native-review material |
| language/poetry.md | REVISE: gazette text retrieved; cite Art. 7 and precise Arts. 47–48; catalog metadata never settles reuse rights |
| language/religious-text.md | CONDITIONAL: suitable source routes; every quote still needs an actual edition and hadith grading, not a connector-name citation |
| language/speech-technology.md | REVISE: model/version-specific capability citations; vendor documentation is primary for its API, not independent quality evidence; current OpenAI page fetch did not expose SRT text |
| language/transcreation.md | CONDITIONAL: standards/CLDR/ICU support mechanics; termbase and brand preferences remain editorial |
| localization/arabic-ui.md | CONDITIONAL: SAMA symbol origin retrieved; guidelines PDF timed out twice; mandatory placement interpretation remains unresolved |
| localization/cloud-and-ai-providers.md | OUT OF SCOPE for deployment accuracy: read as requested wildcard; does not establish provincial writing preferences |
| localization/developer-resources.md | OUT OF SCOPE for vendor/version accuracy: read as requested wildcard; no dialect certification follows from a locale/library listing |
| localization/digital-product-launch.md | REVISE: cite WhatsApp's current customer-service-window rule; isolate platform rules from national law and product policy |
| localization/forms-and-fields.md | CONDITIONAL: official ID structure and community Luhn correctly distinguished; precise section links preferable to standard names alone |
| localization/license-plates.md | CONDITIONAL: transparent secondary-only mapping; regulations on a legal mirror are not an official-host retrieval; primary table remains unresolved |
| localization/search-and-discovery.md | CONDITIONAL: analyzer/SEO docs cover implementation, not regional search-demand claims |
| localization/fields/business-and-money.md | REVISE: SAMA circular retrieved; replace SWIFT mirror with current registry when accessible; inferred length stays explicit |
| localization/fields/contact-and-address.md | REVISE: ITU's CST update disproves unpublished-operator-allocation claim; SPL components corroborated |
| localization/fields/identity.md | CONDITIONAL: SAMA Appendix C retrieved; MRZ and four-part-name scopes must remain explicit |
| localization/fields/lists.md | REVISE: add accessible ISO Saudi-entry link; fetch issuer lookup datasets before claiming SPL coverage; no issue with current code set |
| localization/fields/sector-records.md | REVISE: link exact MOH GSL source/version and issuer specifications; unsupported length guesses must not become validators |

## Unresolved items and release evidence

1. **Native review:** no 13-province approval was completed here. Use `research/native-review-sheet.md` with city/community, channel, actual line, reviewer and date. Prioritize Najran, Tabuk, Eastern communities, Jazan, Asir and Al-Bahah; also review Najdi/Hijazi campaign examples. A blank sheet is not sign-off.
2. **Dialect evidence:** attach exact scholarly work and passage for Qassimi/Hail/Al-Jawf, Bani Atiyah/Duba, Jazani article/phonology, and Ghamdi/Zahrani/Asiri claims. No reliable province-wide lexicon or pronunciation guide is established by the compact cards. Delete the conlang evidence outright.
3. **Titles:** record an official recipient-office/SPA title immediately before issuing a real letter. “معالي”, “سعادة” and royal styles are not assigned from surname, occupation alone or province.
4. **Missing terminology:** “Nonuman” and “AQ vs AQM” lack sufficient definition/source. They are not verified frameworks or silently corrected facts.
5. **Retrieval limits:** ISO live OBP needed JavaScript (official published entry used instead); direct CST legacy URL was inaccessible (regulator PDF on STC used); SAMA symbol-guideline PDF timed out twice (overview loaded); direct SWIFT registry inaccessible; SAMA IBAN-checker page returned an application error. Founding Day and GEA identity pages returned 403, so the existing date/identity references were retained without claiming a newly fetched annual identity. No absent-source claim was upgraded to official certainty.
6. **Scope limits:** not every annually changing slogan, regional phonetic claim, speech vendor feature, plate-validity claim or legal checklist was freshly verified. Existing evidence tags stay until exact sources and reviewers resolve them. The report verifies the writing/localization consequences, not the unrelated economic/heritage assertions in the province cards.

Validation performed: cross-file rule comparison, official-source retrieval above, complete ISO code comparison against the available primary entry, and one local ICU date-pair probe. No production code was changed; application tests are not applicable to this report-only review.
