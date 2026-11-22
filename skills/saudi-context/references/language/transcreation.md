# Transcreation, brand voice and terminology

When to transcreate, translate faithfully or skip English; brand voice guide, termbase, UI string catalogs, machine drafts. Register: `references/language/dialects.md`; channel tone: `references/language/communication-defaults.md`; lines and formulas: `references/language/copywriting.md`; tells: `references/language/arabic-slop.md`; RTL, digits and bidi: `references/localization/arabic-ui.md`.

## Defaults

- Choose a mode for each asset. Preserve approved claims and binding conditions.
- Write campaign copy from a Saudi audience brief. Supply a back-gloss when the approval team needs one.
- Reuse the approved brand voice and terminology. Keep native review flags until the reviewer resolves them.
- Use complete UI messages with documented placeholders and locale-aware plurals.
- Machine output is a draft. Route regulated wording to the qualified owner for approval.

## Decision guide

| Content | Mode | Why |
|---|---|---|
| Ads, slogans, social, push, OOH, video scripts | Transcreate | The feeling and the action must land; the words can change |
| Landing-page heroes, app-store subtitles, email subjects | Transcreate, keep the keyword | Search terms and field limits still bind (`references/language/copywriting.md`) |
| T&Cs, privacy policy, contracts, refund policy, consent text | Translate faithfully, then legal review | Preserve meaning clause by clause. Confirm the governing version for the document; official Arabic legal sources control over their unofficial translations (`references/core/sources.md`) |
| Tax invoices, receipts, statements | Faithful, fixed terms | Titles and fields are set (`references/compliance/tax-einvoicing.md`) |
| UI strings tied to a flow, help articles, error codes | Faithful in meaning, natural Arabic order | Must match the screen and support scripts; still no word-for-word order (`references/localization/arabic-ui.md`) |
| Ramadan, Eid, National Day, local promos, community replies, Saudi-only campaigns | Write Arabic first; skip English | The idea starts in Saudi culture; write the English gloss afterwards if a reviewer needs it |
| Regulated claims (health, finance, discounts) | Faithful to the approved claim | The approved wording is the claim; licences in `references/business/marketing.md` |

For a first draft without a voice guide, use the audience and channel in the brief and flag the wording for Saudi review. Ask the owner when a voice choice changes the message, the governing language is unclear or the termbase conflicts with the live product.

## Core knowledge

### Translation workflow

For a single line, draft it in context and flag what needs review. For a release, use the steps that apply to the assets being delivered. String and layout checks apply to software.

1. **Intake and source freeze.** Record the owner, audience, region, channel, formats, limits, release version and deadline. Freeze the source, or the approved creative brief for Arabic-first work. Record later changes against that version.
2. **Prepare files and brief.** Extract complete messages with keys, placeholder types, screen context and screenshots. Select faithful translation, transcreation or Arabic-first writing for each part. Mark regulated wording and the governing legal version. Agree the termbase, voice, numerals and calendars. Separate exact translation-memory matches from fuzzy matches and review both in context.
3. **Draft and check.** Translate operative terms faithfully. For creative work, write for the intended action and give alternatives where useful. Check names, dates, offer conditions and amounts against the approved source. Label machine drafts.
4. **Independent bilingual revision.** A second linguist compares both versions for omissions, additions, obligations, numbers and scope. Resolve queries with the source owner. This procedure alone does not establish ISO conformity. Raw machine translation plus post-editing falls outside ISO 17100:2015. [ISO scope](https://www.iso.org/standard/59149.html)
5. **Saudi language edit.** Read the Arabic on its own. Check register, terms, gender agreement and spoken rhythm against the channel and intended community. Apply `references/language/arabic-slop.md`. Keep [verify] on unresolved lines.
6. **String QA.** Parse the catalog. Check missing keys, tags, variable names and types against the source. Exercise all six Arabic cardinal branches and every supported gender branch, including the neutral fallback. Use the test values and examples below.
7. **Layout and formats.** Render the actual digit set, SAR amounts, dates and dynamic names or codes. Isolate mixed-direction values in context. Preserve leading zeros and source identifiers. Follow the issuing template for calendar order. Use Umm al-Qura where specified and label Hijri and Gregorian years. Reconcile converted dates with the approved source.
8. **In-context review.** Capture RTL screenshots at the smallest supported width and with enlarged text. Include empty, error and success states, long values, punctuation beside Latin codes, plurals and gender variants. Correct the strings or layout and review the new build.
9. **Sign-off.** The client approves the identified Arabic version and its screenshots. Saudi-qualified counsel signs off the final binding text and governing-language clause. The responsible compliance or clinical owner approves any regulated claims in scope. Record approver, version, date and unresolved issues. Reopen affected approvals after a change.
10. **Delivery and reuse.** Deliver approved files, screenshots and release notes. Record approved translations in the translation memory and terms in the termbase. Retain context, locale, version, rejected variants and open [verify] items separately. Keep drafts out of the approved translation memory.

### Brand voice guide template

Fill once per brand; store beside the termbase.

```
دليل أسلوب العلامة التجارية (Brand voice guide)
العلامة (Brand):                ……
الجمهور (Audience):              ……
المستوى اللغوي حسب القناة (Register per channel):
  الإعلانات والتواصل الاجتماعي:   ……   (neutral Saudi spoken / regional)
  الواجهة (UI labels, errors):    ……   (plain MSA by default)
  خدمة العملاء (Service):         ……
  النصوص النظامية والفواتير:      العربية الفصحى
صيغة المخاطبة (Address form):    أنتَ / أنتِ / أنتم (اختر الصيغة المناسبة للجمهور)
  التذكير والتأنيث:              صياغة محايدة أو صيغة تناسب المخاطَب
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

Filled mini-example (invented brand «بُنّ رمل», Bunn Raml, a coffee-bean subscription; sample lines **[verify]**):

```
الجمهور:            مستهلكون في المدن الكبرى، من 22 إلى 40 سنة، رجال ونساء
الإعلانات:          لهجة سعودية مفهومة لجمهور الحملة
الواجهة:            فصحى واضحة، مثل «حُفظت التغييرات»
صيغة المخاطبة:      أنتَ في الإعلانات؛ أسماء محايدة في الواجهة («التجديد تلقائي»)
ممنوع:              «حضرتك»، «عزيزي العميل»، «قم بـ»
العامية:            في العناوين والإشعارات فقط
الإيموجي:           إيموجي واحد على الأكثر في المنشور ☕، لا شيء في الواجهة
العربيزي:           لا
نستخدم:             محمصة، بنّ الشهر، باقة، توصيل
نتجنب:              «بريميوم»، «تجربة فريدة»، «رحلة القهوة»
الأرقام:            غربية 0-9
إعلان:              «قهوتك محمّصة هالأسبوع، وتوصلك قبل ما يخلص كيسك»
إشعار:              «طلبك طلع للتوصيل ☕»
خطأ:                «تعذّر إتمام الدفع. أعد المحاولة.»
خدمة العملاء:       «حيّاك الله، نقدر نغيّر لك موعد التوصيل.»
```

### Termbase

"Avoid" lists calques, loanwords and non-Saudi forms for UI and written copy; some are fine in speech. **[verify]** marks a term for native review. Where `references/localization/arabic-ui.md` (Saudi UI vocabulary) covers a term, that file wins.

| English | Saudi product Arabic | Avoid | Note |
|---|---|---|---|
| Cart | السلة / سلة التسوق | الكارت، العربة | العربة appears on some Gulf sites; Saudi apps use السلة |
| Add to cart | إضافة إلى السلة | ضيف للعربة | Button rule is مصدر (`references/language/dialects.md`); many Saudi stores ship «أضف إلى السلة» **[verify]** |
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
| OTP | رمز التحقق | كلمة المرور لمرة واحدة، OTP in Arabic text | Message shape: `references/language/communication-defaults.md` |
| Mobile number | رقم الجوال | المحمول، الموبايل | |
| Profile | الملف الشخصي / حسابي | البروفايل | |
| Settings | الإعدادات | التهيئة | |
| Notification | إشعار / الإشعارات | نوتيفيكيشن، إخطار | إخطار reads legal |
| Dashboard | لوحة التحكم | الداشبورد، لوحة القيادة | |
| Subscription | الاشتراك | السبسكربشن | |
| Plan | الباقة | البلان | خطة in SaaS pricing pages **[verify]** |
| Free trial | تجربة مجانية | ترايل | |
| Renew / cancel | تجديد / إلغاء الاشتراك | | Dialog: «إيقاف التجديد؟» (`references/localization/arabic-ui.md`) |
| Refund | استرداد المبلغ | ريفاند، إرجاع الفلوس | Promise no timing (`references/language/copywriting.md`) |
| Return / exchange | إرجاع / استبدال | ريترن | |
| Invoice | فاتورة | إنفويس | Tax titles: فاتورة ضريبية / فاتورة ضريبية مبسطة (`references/compliance/tax-einvoicing.md`) |
| Receipt | إيصال | ريسيت | Not a tax invoice |
| VAT | ضريبة القيمة المضافة | الفات | «الإجمالي شامل الضريبة» |
| VAT number | الرقم الضريبي | | |
| Balance | الرصيد | البالانس | |
| Wallet | المحفظة | الواليت | |
| Transfer | تحويل | | Banks also say حوالة (e.g. international) |
| Beneficiary | المستفيد | | Also the government word for the user |
| IBAN | رقم الآيبان | | Formal: رقم الحساب المصرفي الدولي (IBAN) **[verify]** |
| Card | البطاقة | الكارت، فيزا for any card | «البطاقة المنتهية بـ» (`references/language/copywriting.md`) |
| Pay later / instalments | ادفع لاحقًا / التقسيط | | Timing, not savings (`references/language/copywriting.md`) |
| Transaction | عملية دفع / معاملة بنكية | | Match the bank or payment provider’s field label [verify]. |
| Download / upload | تنزيل / رفع | داونلود | «حمّل التطبيق» is the usual store CTA; some style guides use تحميل for upload; pick one pair per product **[verify]** |
| Filter / sort | تصفية / ترتيب | فلتر | فلترة acceptable in casual UI |
| Address | العنوان / العنوان الوطني | | |
| Customer support | خدمة العملاء / الدعم | السبورت | |
| Terms / privacy | الشروط والأحكام / سياسة الخصوصية | | |

### UI string localisation

Rules for plurals, one key per sentence, bidi isolation and digit pinning live in `references/localization/arabic-ui.md`. This section shows the catalog form.

Plurals. One key, all six branches, one register (plain MSA for UI). Examples are wrapped here; in a JSON catalog the value is one line (or uses `\n`).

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

- Test values: 0 zero, 1 one, 2 two, 3 and 10 few, 11 and 99 many, 100–102 other, 103 few, 111 many, 1.5 other. Few and many follow `n % 100`, not a ceiling at 99 (CLDR).
- Prefer «منتج واحد» and «منتجان» in full sentences. Compact numeric labels need their own grammar and screen review. Don't use one number-plus-singular template for every count.
- An explicit `=0 {…}` branch overrides `zero`; use one or the other.
- Keep the count numeric for plural selection. Pin the numbering system explicitly, for example `ar-SA-u-nu-latn`, and test the rendered `#` in the shipping runtime.

Gender. In order of preference:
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
4. Generic masculine for second-person CTAs (`references/language/dialects.md`, `references/localization/arabic-ui.md` gender default). Avoid slash forms («عزيزي/عزيزتي»، «سجّل/ي») in consumer copy.

No concatenation. `"Delivered by " + name + " on " + date` can't agree in Arabic and may need a different order. Write one key with `{name}` and `{date}` so the translator can move them. Keep each plural or gender-dependent message whole.

Placeholders. Named, not positional (`{name}`, not `%s`); describe each one in the key's note. LTR values inside Arabic (codes, emails, order IDs, Latin brand names) need isolation at render time: `references/localization/arabic-ui.md` (Bidi).

Length. Budget extra width (`references/language/copywriting.md`, "Space"); put character limits for buttons, tabs and push titles in the key note.

Keys and context notes. Keys name the place and purpose (`checkout.payButton`, `orders.empty.title`). Each key carries a note for the translator:
```
checkout.payButton  "Pay {amount}"
  note: button, max 18 chars; {amount} is a preformatted SAR price with the riyal sign; imperative or مصدر per voice guide
```

Screenshots for review. Approve strings on RTL screens at the smallest supported width, with every plural branch and both genders rendered. A spreadsheet misses truncation, bidi and agreement errors.

### Machine translation and LLM drafts

- Allowed as a first draft for UI, help content and internal text, and as a source of options for marketing lines.
- Every draft passes `references/language/arabic-slop.md`, the termbase and the voice guide, then a native Saudi check. Label unreviewed machine Arabic as such (`references/localization/arabic-ui.md`, Review).
- Obtain qualified human approval for legal, financial-disclosure, health and tax wording, including machine-assisted drafts.
- Feed the model the brief, the voice guide and the termbase, not only the English line; ask for options, not one "translation".
- After every machine pass, check numbers, prices, dates and names against the source. Models drop or invent them.

## Check before delivering

- [ ] Each asset has a mode matching the Decision guide; legal and invoice text is faithful and reviewed.
- [ ] Transcreated lines come from an intent brief; each carries a back-gloss and a "what changed" note.
- [ ] The brand voice guide exists and the copy follows its register, address form, dialect level, emoji, Arabizi and numeral rules; no «حضرتك»; machine drafts passed `references/language/arabic-slop.md` and native review.
- [ ] Terms match the termbase; any [verify] term was checked by a native reviewer or stays flagged.
- [ ] Every count string has all six plural branches in one register, tested at 0, 1, 2, 3, 11, 100, 103, 111; `#` prints the product's digit set.
- [ ] No concatenated sentences; placeholders named and noted; LTR values isolated.
- [ ] Gender handled by neutral wording or `select` with a neutral `other`.
- [ ] Strings reviewed on RTL screenshots, within each field's length limit.

## Sources

[Sources for this guide](../citations/language/transcreation.md)
