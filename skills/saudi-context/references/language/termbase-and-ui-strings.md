# Product termbase and UI string localisation

Saudi product termbase and ICU/CLDR catalog patterns for Arabic UI strings. Translation workflow, brand voice template and machine drafts: `references/language/transcreation.md`. Plural, bidi and digit-pinning rules: `references/localization/arabic-ui.md`.

## Defaults

1. Termbase rows are **de facto** Saudi product usage (except invoice/VAT rows per `references/compliance/tax-einvoicing.md`); confirm against the client's live product and a native reviewer. Where `references/localization/arabic-ui.md` covers a term, that file wins.
2. Implement all six Arabic CLDR plural branches (`zero`, `one`, `two`, `few`, `many`, `other`) in one key, and pin digits explicitly (e.g. `ar-SA-u-nu-latn`).
3. Never concatenate translated fragments; use named placeholders (`{name}`, not `%s`) and verify on RTL screenshots at minimum width.

## Core knowledge

### Termbase

"Avoid" lists calques, loanwords and non-Saudi forms for UI and written copy (some are fine in speech). **[verify]** marks a term for native review.

| English | Saudi product Arabic | Avoid | Note |
|---|---|---|---|
| Cart | السلة / سلة التسوق | الكارت، العربة | العربة appears on some Gulf sites; Saudi apps use السلة |
| Add to cart | إضافة إلى السلة | ضيف للعربة | Button rule is مصدر (`references/language/dialects.md`); many stores ship «أضف إلى السلة» **[verify]** |
| Checkout | إتمام الطلب (button) / الدفع (step) | الخروج، تشيك أوت | "Check out" is not «خروج» |
| Order / Track order | الطلب، طلباتي / تتبّع الطلب | الأوردر / تراك | |
| Delivery / Cash on delivery | التوصيل / الدفع عند الاستلام | الديليفري / كاش أون ديليفري | Inter-city shipping: الشحن |
| Promo code | كود الخصم / رمز الخصم | الرمز الترويجي | كوبون also common; pick one **[verify]** |
| Discount / sale | خصم / تخفيضات | سيل، أوف | "50% off" → «خصم 50%» |
| Out of stock | نفدت الكمية / غير متوفر | خلص | Spelling: نفدت, not نفذت |
| Wishlist | المفضلة | قائمة الأمنيات | **[verify]** |
| Sign in / Sign up / Sign out | تسجيل الدخول / إنشاء حساب / تسجيل الخروج | الولوج، ساين إن، اشترك | الولوج reads Maghrebi; اشترك = subscribe |
| Password | كلمة المرور | الباسورد | كلمة السر fine in speech |
| OTP | رمز التحقق | كلمة المرور لمرة واحدة، OTP in Arabic | Shape: `references/language/communication-defaults.md` |
| Mobile number | رقم الجوال | المحمول، الموبايل | |
| Profile / Settings | الملف الشخصي، حسابي / الإعدادات | البروفايل / التهيئة | |
| Notification | إشعار / الإشعارات | نوتيفيكيشن، إخطار | إخطار reads legal |
| Dashboard | لوحة التحكم | الداشبورد، لوحة القيادة | |
| Subscription / Plan / Free trial | الاشتراك / الباقة / تجربة مجانية | السبسكربشن / البلان / ترايل | خطة in SaaS pricing **[verify]** |
| Renew / cancel | تجديد / إلغاء الاشتراك | | Dialog: «إيقاف التجديد؟» (`references/localization/arabic-ui.md`) |
| Refund / Return / exchange | استرداد المبلغ / إرجاع، استبدال | ريفاند، إرجاع الفلوس / ريترن | Promise no timing (`references/language/copywriting-formulas.md`) |
| Invoice / Receipt | فاتورة / إيصال | إنفويس / ريسيت | Tax titles: فاتورة ضريبية (مبسطة) (`references/compliance/tax-einvoicing.md`) |
| VAT / VAT number | ضريبة القيمة المضافة / الرقم الضريبي | الفات | «الإجمالي شامل الضريبة» |
| Balance / Wallet | الرصيد / المحفظة | البالانس / الواليت | |
| Transfer / Beneficiary | تحويل / المستفيد | | Banks also say حوالة; المستفيد = user in gov |
| IBAN | رقم الآيبان | | Formal: رقم الحساب المصرفي الدولي (IBAN) **[verify]** |
| Card | البطاقة | الكارت، فيزا for any card | «البطاقة المنتهية بـ» (`references/language/copywriting.md`) |
| Pay later / instalments | ادفع لاحقًا / التقسيط | | Timing, not savings (`references/language/copywriting-formulas.md`) |
| Transaction | عملية دفع / معاملة بنكية | | Match bank/PSP label **[verify]** |
| Download / upload | تنزيل / رفع | داونلود | «حمّل التطبيق» in store CTA; pick one pair **[verify]** |
| Filter / sort | تصفية / ترتيب | فلتر | فلترة OK in casual UI |
| Address / Customer support | العنوان، العنوان الوطني / خدمة العملاء، الدعم | السبورت | |
| Terms / privacy | الشروط والأحكام / سياسة الخصوصية | | |

### When the customer switches language

Carry over the same case ID, requested action, amount, deadline and consent. If the user switches from Arabic to English during a refund, continue in English, preserve the original reference and distinguish a refund request from an initiated refund and a bank posting. Ask for context when «مراجعة الطلب» could mean checking the request or following up. Avoid asking again for sensitive details (**inferred**).

### UI string localisation

Plurals: one key, all six branches, plain MSA for UI (JSON values sit on one line or use `\n`):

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

- Test values: 0 zero, 1 one, 2 two, 3 and 10 few, 11 and 99 many, 100–102 other, 103 few, 111 many, 1.5 other (`n % 100`, not a ceiling at 99 per CLDR).
- Prefer «منتج واحد» and «منتجان» in full sentences. Explicit `=0 {…}` overrides `zero`; pick one.
- Keep count numeric for plural selection, pin numbering (e.g. `ar-SA-u-nu-latn`), and test `#` in runtime.

Gender (in order of preference): (1) verbal/neutral nouns («التسجيل مجاني»، «تم حفظ التغييرات»); (2) impersonal/brand plural («يُرجى إدخال…»، «نرسل لك رمز التحقق»); (3) `select` on declared gender with neutral `other`; (4) generic masculine for second-person CTAs (`references/language/dialects.md`, `references/localization/arabic-ui.md`). Avoid slash forms («عزيزي/عزيزتي»، «سجّل/ي»).

```
"welcome": "{gender, select,
  male   {أهلًا {name}، أنت جاهز للبدء}
  female {أهلًا {name}، أنتِ جاهزة للبدء}
  other  {أهلًا {name}، حسابك جاهز}
}"
```

No concatenation (`"Delivered by " + name + " on " + date` breaks agreement/order); keep each message whole with named placeholders (`{name}`, not `%s`), isolate LTR values (`references/localization/arabic-ui.md`), budget ~20–30% extra width (`references/language/copywriting.md`), and document limits in key notes (e.g. `checkout.payButton "Pay {amount}" — button, max 18 chars`). Verify on RTL screenshots at minimum width.

## Sources

[Sources for this guide](../citations/language/termbase-and-ui-strings.md)
