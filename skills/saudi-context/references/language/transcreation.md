# Transcreation, brand voice and terminology

When to transcreate, translate faithfully or skip English; 10-step workflow, brand voice template and machine drafts. Product termbase and ICU/CLDR UI string localisation: `references/language/termbase-and-ui-strings.md`. Register: `references/language/dialects.md`; channel tone: `references/language/communication-defaults.md`; lines: `references/language/copywriting.md`; tells: `references/language/arabic-slop.md`; RTL/bidi: `references/localization/arabic-ui.md`.

## Defaults

- Choose a mode for each asset. Preserve approved claims and binding conditions.
- Write campaign copy from a Saudi audience brief; supply a back-gloss when approvals need one.
- Reuse the approved brand voice and terminology. Keep **[verify]** flags until resolved.
- Use complete UI messages with documented placeholders and locale-aware plurals (`references/language/termbase-and-ui-strings.md`).
- Machine output is a draft. Route regulated wording (legal, finance, health, tax) to the qualified owner for approval.

## Decision guide

| Content | Mode | Why |
|---|---|---|
| Ads, slogans, social, push, OOH, video scripts | Transcreate | Feeling and action must land; words can change |
| Landing-page heroes, app-store subtitles, email subjects | Transcreate, keep keyword | Search terms and field limits still bind (`references/language/copywriting.md`) |
| T&Cs, privacy policy, contracts, refund policy, consent | Translate faithfully + legal review | Preserve clause by clause; official Arabic legal sources control (`references/core/sources.md`) |
| Tax invoices, receipts, statements | Faithful, fixed terms | Titles and fields are set (`references/compliance/tax-einvoicing.md`) |
| UI strings tied to a flow, help articles, error codes | Faithful in meaning, natural Arabic order | Must match screen and support scripts; no word-for-word order (`references/localization/arabic-ui.md`) |
| Ramadan, Eid, National Day, Saudi-only campaigns | Write Arabic first; skip English | Idea starts in Saudi culture; gloss later if needed |
| Regulated claims (health, finance, discounts) | Faithful to approved claim | Approved wording is the claim; licences in `references/business/marketing-channels-and-compliance.md` |

For a first draft without a voice guide, use the brief's audience and channel and flag for Saudi review. Ask the owner when a voice choice changes meaning, governing language is unclear, or termbase conflicts with the live product.

## Core knowledge

### Translation workflow

1. **Intake and source freeze.** Record owner, audience, region, channel, formats, limits, version and deadline; freeze source or brief.
2. **Prepare files and brief.** Extract complete messages with keys, placeholder types, screen context and screenshots. Pick mode per part; mark regulated wording, governing legal version, termbase, voice, numerals and calendars; separate exact vs fuzzy TM matches.
3. **Draft and check.** Translate operative terms faithfully; for creative work write for the action. Verify names, dates, offers and amounts against source; label machine drafts.
4. **Independent bilingual revision.** Second linguist compares both versions for omissions, additions, obligations, numbers and scope. For each action, compare who acts, eligibility, negation, amount and currency, cancellation and refund rights, and the last valid instant in the named zone. “Before 30 June” excludes the 30th while «حتى نهاية يوم 30 يونيو» includes it. Flag the affected line, ask for the approved cutoff and check both languages against it before release. Raw MT + post-editing falls outside ISO 17100:2015 ([ISO scope](https://www.iso.org/standard/59149.html)).
5. **Saudi language edit.** Read Arabic alone; check register, terms, gender and spoken rhythm; run `references/language/arabic-slop.md`; keep **[verify]** on unresolved lines.
6. **String QA.** Check missing keys, tags, variable names/types; exercise all six Arabic cardinal branches and supported gender branches (`references/language/termbase-and-ui-strings.md`).
7. **Layout and formats.** Render actual digits, SAR amounts, dates and dynamic values; isolate mixed-direction runs; preserve leading zeros; follow template calendar order, Umm al-Qura where specified, and label Hijri/Gregorian years.
8. **In-context review.** Capture RTL screenshots at minimum supported width and enlarged text across empty/error/success states, long values, punctuation beside Latin codes, plurals and gender variants.
9. **Sign-off.** Client approves Arabic version and screenshots; Saudi-qualified counsel signs binding legal text and governing-language clause; compliance/clinical owner approves regulated claims. Record approver, version, date and open issues.
10. **Delivery and reuse.** Deliver approved files, screenshots and release notes; store approved pairs in TM and termbase; keep drafts and open **[verify]** items separate.

### Brand voice guide template

Fill once per brand; store beside the termbase (`references/language/termbase-and-ui-strings.md`).

```
دليل أسلوب العلامة التجارية (Brand voice guide)
العلامة (Brand):                ……
الجمهور (Audience):              ……
المستوى اللغوي حسب القناة (Register per channel):
  الإعلانات والتواصل الاجتماعي:   ……   (neutral Saudi spoken / regional)
  الواجهة (UI labels, errors):    ……   (plain MSA by default)
  خدمة العملاء (Service):         ……
  النصوص النظامية والفواتير:      العربية الفصحى
صيغة المخاطبة (Address form):    أنتَ / أنتِ / أنتم
  التذكير والتأنيث:              صياغة محايدة أو صيغة تناسب المخاطَب
  ممنوع:                          «حضرتك» (references/language/dialects.md, references/language/communication-defaults.md)
درجة العامية (Dialect level):    none / light (headlines only) / full in social
الإيموجي (Emoji):                where allowed, max per post
العربيزي (Arabizi):              never / youth social only
الكلمات الأجنبية (Loanwords):    list allowed ones; default per references/language/copywriting.md
كلمات نستخدمها / نتجنبها:       …… / ……
الأرقام (Numerals):              Western 0-9 / Arabic-Indic, one per asset (references/localization/arabic-ui.md)
أمثلة لكل قناة (Sample lines):   ad / push / error / service reply / SMS
```

Filled mini-example (invented brand «بُنّ رمل», Bunn Raml, coffee subscription; sample lines **[verify]**):

```
الجمهور:            مستهلكون في المدن الكبرى، من 22 إلى 40 سنة، رجال ونساء
الإعلانات:          لهجة سعودية مفهومة لجمهور الحملة
الواجهة:            فصحى واضحة، مثل «حُفظت التغييرات»
صيغة المخاطبة:      أنتَ في الإعلانات؛ أسماء محايدة في الواجهة («التجديد تلقائي»)
ممنوع:              «حضرتك»، «عزيزي العميل»، «قم بـ»
العامية:            في العناوين والإشعارات فقط
الإيموجي:           إيموجي واحد على الأكثر في المنشور ☕، لا شيء في الواجهة
العربيزي:           لا
نستخدم / نتجنب:     محمصة، بنّ الشهر، باقة، توصيل / «بريميوم»، «تجربة فريدة»، «رحلة القهوة»
الأرقام:            غربية 0-9
إعلان:              «قهوتك محمّصة هالأسبوع، وتوصلك قبل ما يخلص كيسك»
إشعار:              «طلبك طلع للتوصيل ☕»
خطأ:                «تعذّر إتمام الدفع. أعد المحاولة.»
خدمة العملاء:       «حيّاك الله، نقدر نغيّر لك موعد التوصيل.»
```

### Machine translation and LLM drafts

- Allowed as a first draft for UI, help and internal text, and as options for marketing lines.
- Pass every draft through `references/language/arabic-slop.md`, termbase and voice guide, then a native Saudi check; label unreviewed machine Arabic (`references/localization/arabic-ui.md`).
- Obtain qualified human approval for legal, financial-disclosure, health and tax wording.
- Supply brief, voice guide and termbase with the English source; check numbers, prices, dates and names after every machine pass.

## Sources

[Sources for this guide](../citations/language/transcreation.md)
