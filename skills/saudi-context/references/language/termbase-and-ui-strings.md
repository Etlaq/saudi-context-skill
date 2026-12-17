# Product termbase and UI string localisation

Use the table to choose Arabic UI terms, then test the complete message with real counts and names. For translation workflow, brand voice and machine drafts, see `references/language/transcreation.md`. For bidi and digit selection, see `references/localization/arabic-ui.md`.

## Defaults

1. These terms reflect **de facto** Saudi product usage. Invoice and VAT terms follow `references/compliance/tax-einvoicing.md`. Check the client's live product and consult a native reviewer. Where `references/localization/arabic-ui.md` covers a term, follow that guide.
2. Implement all six Arabic CLDR plural branches (`zero`, `one`, `two`, `few`, `many`, `other`) in one key, and pin digits explicitly (e.g. `ar-SA-u-nu-latn`).
3. Never concatenate translated fragments; use named placeholders (`{name}`, not `%s`) and verify on RTL screenshots at minimum width.

## Arabic terms and complete UI messages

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

Keep the case ID, requested action, amount, deadline and consent unchanged. If a customer switches to English during a refund, reply in English using the original reference. Distinguish a refund request from an initiated refund and a bank posting. Ask what «مراجعة الطلب» means if it could refer to checking the request or following up. Avoid asking again for sensitive details (**inferred**).

### UI string localisation

Use one key with six plural branches in plain MSA. For Arabic integers, `few` covers remainders 3–10 and `many` covers 11–99 after division by 100. Let ICU choose the branch. In JSON, keep the value on one line or escape line breaks with `\n`.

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

For gender agreement, try these options in order. Avoid slash forms («عزيزي/عزيزتي»، «سجّل/ي»).

1. Use verbal or neutral nouns («التسجيل مجاني»، «تم حفظ التغييرات»).
2. Try an impersonal phrase or speak for the brand in the plural («يُرجى إدخال…»، «نرسل لك رمز التحقق»).
3. Use `select` on declared gender with a neutral `other`.
4. Use the generic masculine for second-person CTAs (`references/language/dialects.md`, `references/localization/arabic-ui.md`).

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
