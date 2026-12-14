# Example: sign-up flow (mobile + OTP first)

Home-services sign-up: phone first, address when a visit is booked, ID when a provider needs verification. Labels, errors, OTP text, consent and an Arabic privacy-notice summary.

> **Pattern: adapt, don't copy.** «دبّرها» (Dabbirha), the domain `dabbirha.example` and every identifier are invented. Basis, retention and transfer rows are product decisions for counsel to confirm. Nafath, Yakeen and SPL are "designed against"; claim an integration only once it is live.

**Rules applied**
- Field shapes, attributes, dynamic input, ask late: [../localization/forms-and-fields.md](../localization/forms-and-fields.md), [../localization/forms-validation-and-ux.md](../localization/forms-validation-and-ux.md), [../localization/fields/contact-and-address.md](../localization/fields/contact-and-address.md), [../localization/fields/identity.md](../localization/fields/identity.md)
- Phone + OTP login, consent before tracking: [../localization/digital-product-launch.md](../localization/digital-product-launch.md)
- OTP message and limits: [../language/communication-defaults.md](../language/communication-defaults.md) (Transactional messaging)
- Labels as verbal nouns, impersonal helper text, validation wording, bidi: [../localization/arabic-ui.md](../localization/arabic-ui.md)
- Consent, lawful basis per purpose, rights, transfers, no ID copies: [../compliance/data-protection.md](../compliance/data-protection.md)
- Register (UI MSA, warm microcopy may be spoken): [../language/dialects.md](../language/dialects.md); slop pass: [../language/arabic-slop.md](../language/arabic-slop.md)

## Flow

| Step | Shown when | Collects | Lawful basis |
|---|---|---|---|
| 1 Mobile | Always | Mobile (E.164) | Agreement (terms) |
| 2 OTP | Always | One-time code; this login OTP is the phone verification | Agreement |
| 3 Name | First sign-in | Display name `{text, script}` + optional offers and analytics | Agreement and separate opt-ins |
| 4 National Address | First booking that needs a visit | SPL components or short address | Agreement |
| 5 National ID / Iqama | Only when the user registers as a service provider, before the first payout | ID number (no photo) | Agreement + provider verification duty (**verify** with counsel) |

Welcome line on step 1 (warm microcopy, neutral Saudi spoken): «حيّاك الله! سجّل برقم جوالك، وبنرسل لك رمز التحقق.»

## Fields

| Field | Label AR / EN | Placeholder | Attributes |
|---|---|---|---|
| Mobile | رقم الجوال / Mobile number | `05X XXX XXXX` | `type="tel"` `dir="ltr"` `inputMode="tel"` `autoComplete="tel"`; no `maxLength`; accepts `05…`, `5…`, `966…`, `+966…`, `00966…`, Arabic-Indic digits |
| OTP | رمز التحقق / Verification code | none (6 boxes in one `dir="ltr"` group) | `inputMode="numeric"` `autoComplete="one-time-code"`, `tabular-nums` |
| Name | الاسم / Name | «الاسم كما تحب أن نناديك» / "What should we call you?" | `type="text"` `dir="auto"`; up to 100 chars; stored as typed with its script |
| Short address | العنوان المختصر / Short address | `ABCD1234` | `dir="ltr"` `autoCapitalize="characters"` `spellCheck={false}` |
| Building no. | رقم المبنى / Building number | `1234` | `type="text"` `dir="ltr"` `inputMode="numeric"` |
| Street | اسم الشارع / Street | none | `dir="auto"`, as typed |
| Additional no. | الرقم الإضافي / Additional number | `1234` | as building number; its own field, never "address line 2" |
| District | الحي / District | none | SPL id from a list, or text as typed |
| City | المدينة / City | «اختر المدينة» / "Select city" | combobox storing a city id |
| Postal code | الرمز البريدي / Postal code | `12345` | `type="text"` `dir="ltr"` `inputMode="numeric"` |
| ID / Iqama | رقم الهوية / الإقامة / National ID / Iqama number | none | `type="text"` `dir="ltr"` `inputMode="numeric"` `autoComplete="off"`; shows «مواطن / Citizen» or «مقيم / Resident» from the first digit |

Buttons: «متابعة» / Continue, «إعادة إرسال الرمز» / Resend code, «تغيير الرقم» / Change number, «حفظ العنوان» / Save address, «تحقق» / Verify. Forms use `novalidate`; validators return keys; errors show on blur and submit, never for a valid partial value.

## Error messages

| Key | Arabic | English |
|---|---|---|
| `phone.required` | يُرجى إدخال رقم الجوال. | Enter your mobile number. |
| `phone.format` | رقم الجوال غير صحيح. مثال: 0501234567 | That mobile number isn't valid. Example: 0501234567 |
| `phone.incomplete` | رقم الجوال ناقص. مثال: 0501234567 | That mobile number is incomplete. Example: 0501234567 |
| `phone.too_long` | رقم الجوال أطول من اللازم. مثال: 0501234567 | That mobile number is too long. Example: 0501234567 |
| `phone.country` | رمز الدولة غير مدعوم. نقبل أرقام الجوال السعودية فقط. | That country code isn't supported. We accept Saudi mobile numbers only. |
| `phone.not_mobile` | نرسل رمز التحقق برسالة نصية، لذا نقبل أرقام الجوال السعودية فقط. | We send the code by SMS, so we accept Saudi mobile numbers only. |
| `otp.incomplete` | أدخل الرمز المكوّن من 6 أرقام. | Enter the 6-digit code. |
| `otp.wrong` | الرمز غير صحيح. تحقّق منه وأعد إدخاله. | That code isn't right. Check it and try again. |
| `otp.expired` | انتهت صلاحية الرمز. اطلب رمزًا جديدًا. | This code has expired. Request a new one. |
| `otp.locked` | تجاوزت عدد المحاولات المسموح بها. يمكنك طلب رمز جديد الساعة {time}. | Too many attempts. You can request a new code at {time}. |
| `otp.resend_limit` | طلبت الرمز 3 مرات. يمكنك طلبه مجددًا الساعة {time}. | You've requested the code 3 times. Try again at {time}. |
| `name.required` | يُرجى إدخال اسمك. | Enter your name. |
| `name.too_long` | يجب ألا يزيد الاسم على 100 حرف. | Names can be up to 100 characters. |
| `address.short_invalid` | العنوان المختصر 4 حروف إنجليزية ثم 4 أرقام، مثل RRRD2929. | A short address is 4 letters then 4 digits, like RRRD2929. |
| `address.building` | رقم المبنى 4 أرقام. | The building number has 4 digits. |
| `address.additional` | الرقم الإضافي 4 أرقام. | The additional number has 4 digits. |
| `address.postal` | الرمز البريدي 5 أرقام. | The postal code has 5 digits. |
| `address.city` | اختر المدينة من القائمة. | Select a city from the list. |
| `id.required` | يُرجى إدخال رقم الهوية أو الإقامة. | Enter your National ID or Iqama number. |
| `id.format` | رقم الهوية أو الإقامة 10 أرقام. | A National ID or Iqama number has 10 digits. |
| `id.kind` | رقم الهوية يبدأ بـ 1، ورقم الإقامة يبدأ بـ 2. | A National ID starts with 1 and an Iqama number with 2. |
| `id.checksum` | تأكد من الأرقام المدخلة. إن كان الرقم صحيحًا، اضغط «متابعة» وسنتحقق منه. | Please check the digits. If the number is correct, tap Continue and we'll verify it. |
| `id.issuer_mismatch` | لم تتطابق البيانات مع سجلات الجهة المصدرة. تأكد من الرقم وأعد المحاولة. | The details didn't match the issuer's records. Check the number and try again. |
| `network` | تعذّر الاتصال. تحقّق من الإنترنت وأعد المحاولة. | Couldn't connect. Check your internet and try again. |

- `phone.*` and the shape-level `id.*` keys (`id.required`, `id.format`, `id.kind`, `id.checksum`) implement the field-validation rules in [../localization/forms-validation-and-ux.md](../localization/forms-validation-and-ux.md) (Dynamic inputs, Wiring), [../localization/fields/contact-and-address.md](../localization/fields/contact-and-address.md) and [../localization/fields/identity.md](../localization/fields/identity.md) (`phone.incomplete` is held until blur; `id.citizen_only` is unused, since residents can be providers). `otp.*`, `name.*`, `address.*`, `network` and `id.issuer_mismatch` are app or server keys.
- `id.checksum` is the **de facto** Luhn check: calm wording; the user confirms and continues, and the record is flagged for issuer verification, never a hard block.
- Remaining-attempt counts use CLDR plural keys, one full sentence per form («تبقّت محاولتان»، «تبقّت 3 محاولات»), not `${n}` in one string.
- `{time}` is formatted in Asia/Riyadh with Western digits (`ar-SA-u-nu-latn`).

## OTP SMS

```
دبّرها: رمز التحقق للدخول 482913، صالح 5 دقائق. لا تشاركه مع أحد.
```
65 characters, one UCS-2 segment, with purpose, validity and the do-not-share warning. Send in the user's chosen language; English variant: `Dabbirha login code: 482913. Valid 5 min. Don't share it.` (A bilingual message runs to two segments.) OTP **product default**: 6 digits, hashed, 5-minute expiry, 5 attempts, 3 sends per 15 minutes; registered sender ID; codes never logged.

## Consent text

Under the step 1 button (terms acceptance; privacy notice acknowledged, not "consented to"):
> بالمتابعة توافق على [الشروط والأحكام]، وتقرّ بأنك اطّلعت على [إشعار الخصوصية]. [verify]
> By continuing, you agree to the [Terms] and confirm you've read the [Privacy notice].

Step 3, independent optional choices, both off by default:
> ☐ أوافق على استلام عروض دبّرها عبر الرسائل النصية والإشعارات، ويمكنني إلغاء الموافقة في أي وقت من «الإعدادات».
> ☐ I agree to receive Dabbirha offers by SMS and notifications, and can withdraw at any time in Settings.

> ☐ أوافق على تحليل استخدامي للتطبيق لتحسين الخدمة. يمكنني سحب موافقتي من الإعدادات في أي وقت.
> ☐ I agree to app usage analytics to improve the service. I can withdraw in Settings at any time.

Step 5, above the ID field:
> نطلب رقم الهوية أو الإقامة للتحقق من هويتك قبل أول تحويل لمستحقاتك. لا نطلب صورة الهوية، ونعرض الرقم مخفيًا إلا لك.
> We ask for your ID or Iqama number to verify you before your first payout. We never ask for a photo of it, and we show it masked to everyone but you.

Keep a versioned record of terms acceptance and privacy-notice acknowledgement. Record marketing and analytics consent separately: user ID, text version, language, timestamp, channel. Allow signup if declined. Start analytics only on opt-in and stop on withdrawal. Neither choice enables ad pixels.

## Privacy-notice summary (Arabic, MSA)

> **ملخص إشعار الخصوصية في تطبيق دبّرها**
> **جهة التحكم (المسؤول عن بياناتك):** شركة دبّرها للخدمات المنزلية، الرقم الموحد 7000000000 (مثال)، للتواصل: privacy@dabbirha.example
> **الأغراض:** إنشاء حسابك وتسجيل دخولك، وتنفيذ طلبات الخدمة في عنوانك، والتحقق من هوية مقدّمي الخدمة قبل تحويل مستحقاتهم، وإرسال العروض لمن وافق عليها، وتحليل استخدام التطبيق لتحسين الخدمة لمن وافق على التحليلات.
> **الأساس النظامي:** تنفيذ الاتفاقية بيننا (الشروط والأحكام) للحساب والطلبات والتحقق، وموافقتك للعروض التسويقية والتحليلات.
> **مدة الاحتفاظ:** نحتفظ ببيانات الحساب ما دام حسابك قائمًا، ونحذفها خلال [fill] يومًا من إغلاقه، ونحتفظ بالفواتير 6 سنوات على الأقل وفق متطلبات هيئة الزكاة والضريبة والجمارك.
> **النقل خارج المملكة:** تُحفظ بيانات الحساب في [موقع الاستضافة]. وبعد موافقتك على التحليلات، تُنقل [فئات البيانات المحددة] إلى [اسم المزوّد، الدولة] لغرض [الغرض المحدد]. يستند النقل إلى [المسار النظامي الذي تحققت منه الجهة، مع بيان الضمانات الواجبة].
> **حقوقك:** العلم، والوصول إلى بياناتك، والحصول على نسخة منها، وتصحيحها، وإتلافها، وسحب موافقتك في أي وقت. نرد على طلبك خلال 30 يومًا من «الإعدادات ← الخصوصية»، ويحق لك تقديم شكوى إلى الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا).
> [إشعار الخصوصية كاملًا]

The transfer paragraph is a placeholder. Analytics consent plus signed standard clauses do not meet every transfer condition on their own. Before filling it, confirm the transfer route, any Article 4 exemption, safeguards and risk-assessment duties under `references/compliance/data-protection.md`.

English mirrors it section for section. Retention, hosting and the sub-processor list are `[fill]` from the real data map (**verify** the 30-day response, invoice retention and the SDAIA complaint route).

## Slop and register pass

- UI labels are verbal nouns or plain nouns; helper and errors are MSA; only the welcome line is spoken Saudi.
- No «الخاص بك», «قم بـ», «بشكل», «يتم» in prose; «تقرّ بأنك اطّلعت» and «إتلافها» are standard legal MSA.
- [verify] «الاسم كما تحب أن نناديك» (placeholder warmth in MSA; a Saudi reviewer may prefer «وش نناديك؟» for a casual brand).
