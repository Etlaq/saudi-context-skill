# Transcreation, Brand Voice and Termbase

Turning English source into Saudi Arabic: when to transcreate, when to translate faithfully, when to skip English; the brand voice guide, the termbase, UI string catalogs and machine drafts. Register: `dialects.md`; channel tone: `communication-defaults.md`; lines and formulas: `copywriting.md`; tells: `arabic-slop.md`; RTL, digits and bidi: `../localization/arabic-ui.md`.

## Defaults

- **Pick the mode before writing:** transcreate, translate faithfully, or write Arabic first (Decision guide). One asset can mix modes: a transcreated ad over a faithfully translated offer condition.
- **Transcreate from a brief, not from the English sentence.** The writer gets audience, register and the one feeling or action; the English line is reference only.
- **Every Arabic deliverable ships with a back-gloss** for non-Arabic reviewers, and native Saudi review before launch (`dialects.md`).
- **Fill the brand voice guide and the termbase once per brand,** before the first batch of copy; every later string follows them.
- **UI strings are one catalog key per sentence** with ICU plurals and placeholders (`../localization/arabic-ui.md`).
- **Machine and LLM output is a first draft only.** It passes `arabic-slop.md` and a native check; legal text never ships from it without qualified review.

## Decision guide

| Content | Mode | Why |
|---|---|---|
| Ads, slogans, social, push, OOH, video scripts | **Transcreate** | The feeling and the action must land; the words can change |
| Landing-page heroes, app-store subtitles, email subjects | **Transcreate**, keep the keyword | Search terms and field limits still bind (`copywriting.md`) |
| T&Cs, privacy policy, contracts, refund policy, consent text | **Translate faithfully**, then legal review | Meaning must match clause by clause; which version controls: `communication-defaults.md` (Arabic authoritative) and `../core/sources.md` (official Arabic controls) |
| Tax invoices, receipts, statements | **Faithful**, fixed terms | Titles and fields are set (`../compliance/tax-einvoicing.md`) |
| UI strings tied to a flow, help articles, error codes | **Faithful in meaning**, natural Arabic order | Must match the screen and support scripts; still no word-for-word order (`../localization/arabic-ui.md`) |
| Ramadan, Eid, National Day, local promos, community replies, Saudi-only campaigns | **Write Arabic first; skip English** | The idea starts in Saudi culture; write the English gloss afterwards if a reviewer needs it |
| Regulated claims (health, finance, discounts) | **Faithful to the approved claim** | The approved wording is the claim; licences in `../business/marketing.md` |

**Ask the user when:** no brand voice guide exists and the copy is customer-facing; the legal owner of a bilingual document is unclear (which language governs); the termbase conflicts with a term the client already uses in its live product.

## Core knowledge

### Workflow

1. **English source**, frozen and versioned. Mark lines that are legal, regulated or UI-bound: they leave the transcreation track.
2. **Intent brief**, one per asset:
   ```
   Audience:        who, region, gender skew, age
   Register:        MSA / neutral Saudi spoken / regional (dialects.md)
   One feeling:     what the reader should feel
   One action:      what the reader should do (CTA)
   Must keep:       brand name, offer, price, dates, legal line, keyword
   Must not:        claims we can't substantiate, banned words from the voice guide
   Limits:          characters per field, seconds of VO
   ```
3. **Arabic written fresh** from the brief, two or three options per headline. Apply the brand voice guide and termbase; run the `arabic-slop.md` pass.
4. **Back-gloss** for non-Arabic reviewers: per line, a literal English gloss, then a note on what changed and why («سفرتك جاهزة قبل الأذان» → *Your table is ready before the call to prayer* — note: "dinner" became iftar timing; the offer is unchanged). A back-gloss explains; it is not a second translation to approve word by word.
5. **Native review** by a Saudi writer from the target region: naturalness, register, gender, the [verify] lines, then a screenshot or layout check. Without a reviewer, say so and list the lines that most need one.

### Brand voice guide template

Fill once per brand; store it beside the termbase.

```
دليل صوت العلامة — Brand voice guide
العلامة (Brand):                ……
الجمهور (Audience):              ……
المستوى اللغوي حسب القناة (Register per channel):
  الإعلانات والتواصل الاجتماعي:   ……   (neutral Saudi spoken / regional)
  الواجهة (UI labels, errors):    ……   (plain MSA by default)
  خدمة العملاء (Service):         ……
  القانوني والفواتير (Legal):     MSA فقط
صيغة المخاطبة (Address form):    أنتَ / أنتِ / أنتم — default and when to switch
  استراتيجية الجنس (Gender):      generic masculine / feminine brand / neutral nouns / select by declared gender
  ممنوع:                          «حضرتك» (dialects.md, communication-defaults.md)
درجة العامية (Dialect level):    none / light (headlines only) / full in social
الإيموجي (Emoji):                where allowed, max per post
العربيزي (Arabizi):              never / youth social only
الكلمات الأجنبية (Loanwords):    list allowed ones; default per copywriting.md
كلمات نستخدمها (Words we use):   ……
كلمات نتجنبها (Words we avoid):  ……
الأرقام (Numerals):              Western 0-9 / Arabic-Indic, one per asset (arabic-ui.md)
أمثلة لكل قناة (Sample lines):   ad / push / error / service reply / SMS
```

**Filled mini-example** (invented brand «بُنّ رمل», Bunn Raml, a coffee-bean subscription; sample lines **[verify]**):

```
الجمهور:            مستهلكون في المدن الكبرى، من 22 إلى 40 سنة، رجال ونساء
الإعلانات:          سعودية محكية محايدة، خفيفة
الواجهة:            فصحى بسيطة؛ التأكيدات «تم + مصدر»
صيغة المخاطبة:      أنتَ في الإعلانات؛ أسماء محايدة في الواجهة («التجديد تلقائي»)
ممنوع:              «حضرتك»، «عزيزي العميل»، «قم بـ»
العامية:            في العناوين والإشعارات فقط
الإيموجي:           إيموجي واحد على الأكثر في المنشور ☕، لا شيء في الواجهة
العربيزي:           لا
نستخدم:             محمصة، حصة الشهر، باقة، توصيل
نتجنب:              «بريميوم»، «تجربة فريدة»، «رحلة القهوة»
الأرقام:            غربية 0-9
إعلان:              «قهوتك محمّصة هالأسبوع، وتوصلك قبل ما يخلص كيسك»
إشعار:              «حصتك من البن طلعت للتوصيل ☕»
خطأ:                «لم يكتمل الدفع ولم يُخصم أي مبلغ. أعد المحاولة»
خدمة العملاء:       «حيّاك الله، أبشر بنعدّل موعد التوصيل لك»
```

### Termbase

Columns: English, Saudi product Arabic, avoid, note. "Avoid" lists calques, loanwords and non-Saudi forms for UI and written copy; some are fine in speech. **[verify]** here marks a term choice for native review. Terms shared with `../localization/arabic-ui.md` (Saudi UI vocabulary) follow that file.

| English | Saudi product Arabic | Avoid | Note |
|---|---|---|---|
| Cart | السلة / سلة التسوق | الكارت، العربة | العربة appears on some Gulf sites; Saudi apps use السلة |
| Add to cart | إضافة إلى السلة | ضيف للعربة | Button rule is مصدر (`dialects.md`); many Saudi stores ship «أضف إلى السلة» **[verify]** |
| Checkout | إتمام الطلب (button) / الدفع (step) | الخروج، تشيك أوت | "Check out" is not «خروج» |
| Order | الطلب / طلباتي | الأوردر | |
| Track order | تتبّع الطلب | تراك | |
| Delivery | التوصيل | الديليفري | Shipping between cities: الشحن |
| Cash on delivery | الدفع عند الاستلام | كاش أون ديليفري | |
| Promo code | كود الخصم / رمز الخصم | الرمز الترويجي | كوبون also common; pick one per product **[verify]** |
| Discount / sale | خصم / تخفيضات | سيل، أوف | "50% off" → «خصم 50%» |
| Out of stock | نفدت الكمية / غير متوفر | خلص | Spelling: نفدت, not نفذت |
| Wishlist | المفضلة | قائمة الأمنيات | **[verify]** |
| Sign in | تسجيل الدخول | الولوج، ساين إن | الولوج reads Maghrebi |
| Sign up | إنشاء حساب | اشترك (that is subscribe) | |
| Sign out | تسجيل الخروج | | |
| Password | كلمة المرور | الباسورد | كلمة السر is fine in speech |
| OTP | رمز التحقق | كلمة المرور لمرة واحدة، OTP in Arabic text | Message shape: `communication-defaults.md` |
| Mobile number | رقم الجوال | المحمول، الموبايل | |
| Profile | الملف الشخصي / حسابي | البروفايل | |
| Settings | الإعدادات | التهيئة | |
| Notification | إشعار / الإشعارات | نوتيفيكيشن، إخطار | إخطار reads legal |
| Dashboard | لوحة التحكم | الداشبورد، لوحة القيادة | |
| Subscription | الاشتراك | السبسكربشن | |
| Plan | الباقة | البلان | خطة in SaaS pricing pages **[verify]** |
| Free trial | تجربة مجانية | ترايل | |
| Renew / cancel | تجديد / إلغاء الاشتراك | | Dialog: «إيقاف التجديد؟» (`../localization/arabic-ui.md`) |
| Refund | استرداد المبلغ | ريفاند، إرجاع الفلوس | Promise no timing (`copywriting.md`) |
| Return / exchange | إرجاع / استبدال | ريترن | |
| Invoice | فاتورة | إنفويس | Tax titles: فاتورة ضريبية / فاتورة ضريبية مبسطة (`../compliance/tax-einvoicing.md`) |
| Receipt | إيصال | ريسيت | Not a tax invoice |
| VAT | ضريبة القيمة المضافة | الفات | «الإجمالي شامل الضريبة» |
| VAT number | الرقم الضريبي | | |
| Balance | الرصيد | البالانس | |
| Wallet | المحفظة | الواليت | |
| Transfer | تحويل | | Banks also say حوالة (e.g. international) |
| Beneficiary | المستفيد | | Also the government word for the user |
| IBAN | رقم الآيبان | | Formal: رقم الحساب الدولي (IBAN) **[verify]** |
| Card | البطاقة | الكارت، فيزا for any card | «البطاقة المنتهية بـ» (`copywriting.md`) |
| Pay later / instalments | ادفع لاحقًا / التقسيط | | Timing, not savings (`copywriting.md`) |
| Transaction | العملية / العمليات | المعاملة | معاملة is a government transaction **[verify]** |
| Download / upload | تنزيل / رفع | داونلود | «حمّل التطبيق» is the usual store CTA; some style guides use تحميل for upload; pick one pair per product **[verify]** |
| Filter / sort | تصفية / ترتيب | فلتر | فلترة acceptable in casual UI |
| Address | العنوان / العنوان الوطني | | |
| Customer support | خدمة العملاء / الدعم | السبورت | |
| Terms / privacy | الشروط والأحكام / سياسة الخصوصية | | |

### UI string localisation

Plural categories and traps, one key per sentence, bidi isolation and digit pinning are owned by `../localization/arabic-ui.md`; this is the worked catalog form.

**Plurals.** One key, all six branches, one register (plain MSA for UI). Examples are shown wrapped; in a JSON catalog the value is one line (or uses `\n`).

```
"cart.itemCount": "{count, plural,
  zero  {سلة التسوق فارغة}
  one   {في السلة منتج واحد}
  two   {في السلة منتجان}
  few   {في السلة # منتجات}
  many  {في السلة # منتجًا}
  other {في السلة # منتج}
}"
```

- Test values: 0 zero, 1 one, 2 two, 3 and 10 few, 11 and 99 many, 100–102 other, **103 few, 111 many**, 1.5 other. Few and many follow `n % 100`, not a ceiling at 99 (CLDR; checked with `Intl.PluralRules("ar")`, Bun, 2026-10-24).
- `one` and `two` drop the digit: «منتج واحد»، «منتجان», never «1 منتج» or «2 منتج».
- An explicit `=0 {…}` branch overrides `zero`; use one or the other.
- `#` formats with the locale's numbering system: bare `ar` or `ar-SA` prints ٣. Construct the formatter with `ar-SA-u-nu-latn` or pass a preformatted string (digit default: `../localization/arabic-ui.md`).

**Gender.** In order of preference:
1. Verbal nouns and neutral nouns: «التسجيل مجاني»، «تم حفظ التغييرات».
2. Impersonal or brand-voice plural: «يُرجى إدخال…»، «نرسل لك رمز التحقق».
3. `select` on declared gender, with `other` as the neutral phrasing, not the masculine one:
   ```
   "welcome": "{gender, select,
     male   {أهلًا {name}، أنت جاهز للبدء}
     female {أهلًا {name}، أنتِ جاهزة للبدء}
     other  {أهلًا {name}، حسابك جاهز}
   }"
   ```
4. Generic masculine for second-person CTAs (`dialects.md`, `../localization/arabic-ui.md` gender default). Avoid slash forms («عزيزي/عزيزتي»، «سجّل/ي») in consumer copy.

**No concatenation.** `"Delivered by " + name + " on " + date` cannot agree in Arabic and may need a different order; write one key with `{name}` and `{date}` and let the translator move them. Never build plurals or gender from fragments.

**Placeholders.** Named, not positional (`{name}`, not `%s`); describe each one in the key's note. LTR values inside Arabic (codes, emails, order IDs, Latin brand names) need isolation at render time: `../localization/arabic-ui.md` (Bidi).

**Length.** Budget extra width for Arabic (`copywriting.md`, "Space"); give translators the character limit for buttons, tabs and push titles in the key note.

**Keys and context notes.** Keys name the place and purpose (`checkout.payButton`, `orders.empty.title`). Each key carries a note for the translator:
```
checkout.payButton  "Pay {amount}"
  note: button, max 18 chars; {amount} is a preformatted SAR price with the riyal sign; imperative or مصدر per voice guide
```

**Screenshots for review.** The reviewer approves strings on screens, in RTL, at the smallest supported width, with every plural branch and both genders rendered; reading a spreadsheet misses truncation, bidi and agreement errors.

### Machine translation and LLM drafts

- Allowed as a first draft for UI, help content and internal text, and as a source of options for marketing lines.
- Every draft passes the `arabic-slop.md` pass, the termbase and the voice guide, then a native Saudi check. Label unreviewed machine Arabic as such (`../localization/arabic-ui.md`, Review).
- Never ship legal, financial-disclosure, health or tax text from a machine draft without qualified human review; this skill is orientation, not legal advice.
- Feed the model the brief, the voice guide and the termbase, not only the English line; ask for options, not one "translation".
- Check numbers, prices, dates and names against the source after every machine pass: models drop or invent them.

## Check before delivering

- [ ] Each asset has a mode (transcreate, faithful, Arabic first) that matches the Decision guide; legal and invoice text is faithful and reviewed.
- [ ] Transcreated lines come from an intent brief; each carries a back-gloss and a "what changed" note.
- [ ] The brand voice guide exists and the copy follows its register, address form, dialect level, emoji, Arabizi and numeral rules; no «حضرتك».
- [ ] Terms match the termbase; any [verify] term was checked by a native reviewer or stays flagged.
- [ ] Every count string has all six plural branches in one register, tested at 0, 1, 2, 3, 11, 100, 103, 111; `#` prints the product's digit set.
- [ ] No concatenated sentences; placeholders named and noted; LTR values isolated.
- [ ] Gender handled by neutral wording or `select` with a neutral `other`.
- [ ] Machine drafts passed `arabic-slop.md` and native review; none shipped as legal text unreviewed.
- [ ] Strings reviewed on RTL screenshots, within each field's length limit.

## Sources

Re-check the CLDR plural chart after runtime or CLDR upgrades and your i18n library's ICU support (formatjs, ICU4J, ICU4C differ on `#` formatting and `=0`). Termbase rows are **de facto** Saudi product usage (except invoice and VAT rows, which follow `../compliance/tax-einvoicing.md`), not an official glossary; confirm against the client's live product and a native reviewer.

- CLDR language plural rules (Arabic): https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html
- ICU User Guide, Formatting Messages: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- FormatJS, ICU message syntax: https://formatjs.github.io/docs/core-concepts/icu-syntax/
- ISO 17100:2015, translation services (revision by a second linguist): https://www.iso.org/standard/59149.html (blocked automated fetch on 2026-10-24)
- Transcreation for the Gulf: [Campaign ME](https://campaignme.com/how-transcreation-fixes-what-translation-breaks-in-global-campaigns/)
- Microsoft Arabic (Saudi Arabia) Style Guide (terminology conventions): https://download.microsoft.com/download/5/6/d/56d1774f-ac3f-4ad9-80af-a6dfd5df419d/ara-sau-StyleGuide.pdf
