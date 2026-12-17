# Arabic UI

Start with the language the person chose. Set the page direction before it appears, keep
mixed values readable and check what changes when the user switches languages.

## First paint

- Set `lang` and `dir` on `<html>`. Use `lang="ar-SA" dir="rtl"` for Arabic and `lang="en-SA" dir="ltr"` for English. Respect the product’s routing strategy, including `/ar` and `/en`. Persist the choice. Never infer language from IP or country.
- Render the chosen locale on the server when available. If the preference is only on the client, read it in a blocking `<head>` `<script>` before the bundle runs. A late switch makes the page jump from one direction to the other.
- Localise loading, empty, validation, error, offline, permission denied, success, 404 and error boundary states. Include accessible names, `<title>` and the meta description.

## Layout and navigation

Keep DOM order aligned with reading order. Never use `flex-row-reverse` to compensate for RTL.
Use logical properties such as `margin-inline-start` and `inset-inline-end`. Tailwind equivalents
include `ms- me- ps- pe- start- end- text-start text-end border-s border-e rounded-s rounded-e`.

| Element | Arabic layout |
|---|---|
| Back, next, chevrons, breadcrumbs, pagination, send, reply, undo/redo, steppers, sidebar collapse | Mirror icons that follow reading direction. Back points right. |
| Logos, payment marks (mada, Apple Pay, Visa), riyal sign, flags, photos, maps, numbers, code | Keep their original orientation. |
| Media controls, clocks, timers, refresh, checkmarks, close, +/-, search, gear | Keep the symbol as drawn. |
| Charts and axes | Choose an axis rule in [Arabic design](arabic-design.md). Never flip the graphic. |
| Navigation and filters | Open navigation from inline-start (right in RTL) and filters or detail panels from inline-end. |

Reserve `rtl:`/`ltr:` or `:dir()` for physical adjustments such as arrows, shadows, gradients and
animation offsets (`dir === "rtl" ? -1 : 1`). Set alignment on the field itself. A field with `dir="ltr"` may miss an RTL variant.
Set the library direction at the root. Check portals, popovers and arrow keys. Pass `dir` to
date pickers and `direction` to carousels as supported by [the library](rtl-frameworks-and-testing.md).

## Formatting and mixed text

Default to Western digits `0-9` in digital UI via `ar-SA-u-nu-latn`. If the product chooses
Arabic-Indic (`nu-arab`), use them consistently, including charts. Accept Western, Arabic-Indic
`٠-٩` (U+0660–0669) and Persian `۰-۹` (U+06F0–06F9) on input. Follow the
[shared parser](forms-validation-and-ux.md) before validation. Never rewrite displayed text with a regex.
Pin the numbering system and, for dates, the [calendar](../core/calendar-time.md) explicitly.

### Check the formatter

Bun 1.4.2 produced these results on 2026-10-19. Repeat the probe on each supported runtime and CLDR version.

| Call | Output | Consequence |
|---|---|---|
| `NumberFormat('ar-SA').format(1234.5)` | `١٬٢٣٤٫٥` | Bare `ar-SA` gives Arabic-Indic. Pin `nu-latn` or `nu-arab`. |
| `NumberFormat('ar-SA-u-nu-latn').format(1234.5)` | `1,234.5` | Western digits, `,` grouping, `.` decimal. |
| `…('ar-SA-u-nu-latn', {style:'currency', currency:'SAR'})` | RLM `1,234.50` NBSP `ر.س.` RLM | Adds bidi marks and dotted abbreviation. Format number and add unit yourself. |
| `…('en-SA', {style:'currency', currency:'SAR'})` | `SAR 1,234.50` | Probe did not emit U+20C1. Check deployed runtime. |
| `…('ar-SA-u-nu-latn', {style:'percent'}).format(0.15)` | `15٪` | If the design calls for `%`, replace the percent sign once. |
| `…('ar-SA-u-nu-latn').format(-1234.5)` | LRM `-1,234.5` | Negative numbers carry LRM. |
| `new Intl.Locale('ar-SA').getWeekInfo()` | `{ firstDay: 7, weekend: [5, 6] }` | The week starts Sunday. Friday and Saturday are the weekend. |

For value comparisons only, strip U+200E, U+200F and U+061C and turn U+00A0 into a space first.

### Bidi

A phone number can appear as `50 123 4567 966+` when the surrounding line is RTL.
Isolate each inserted value and leave the sentence in its own direction.

```html
<p lang="ar-SA" dir="rtl">
  رقم الطلب <bdi dir="ltr">INV-2026-0042</bdi>، رقم الجوال <bdi dir="ltr">+966 50 123 4567</bdi>
</p>
```

- Use `<bdi dir="ltr">` for phone numbers, email, URLs, IBANs, VAT numbers, order IDs, OTPs, codes and signed percentages such as `-15%`. Use `dir="auto"` for unknown-direction text. In `iPhone 16، Galaxy S25`, isolate each item and keep the comma outside.
- For `title`, `placeholder`, `aria-label`, `document.title` and notifications, use LRI U+2066 for known LTR content or FSI U+2068 for unknown direction. Close each with PDI U+2069. Add these only for display. Store clean values and apply the [input rules](forms-validation-and-ux.md) for rejecting overrides and removing presentation marks.
- Set `dir="ltr"` on phone, email, URL, IBAN, OTP and card inputs so selection and the caret follow the value. Keep labels and errors in the page direction. Put the first OTP box on the left by grouping all boxes in one LTR container.
- A range such as `16:00–20:00` can appear as `20:00–16:00`. Isolate the whole range as LTR or write «من 16:00 إلى 20:00» or «من الأحد 20 إلى الخميس 24 سبتمبر». For 3+ consecutive days, derive weekdays from the dates and shorten to «الأحد إلى الخميس».
- Put U+2212 inside the LTR isolate and the Arabic unit outside, as in «⁦−0.7⁩ كجم». Keep Latin brands together with NBSP inside LRI…PDI, as in «⁦App Store⁩».
- Split compound values ("P 44 · C 68 · F 18") into labelled cells in reading order. Keep a stepper (`− value +`) in one LTR group with accessible names «زيادة» / «إنقاص».

### Saudi riyal sign

- Approved 20 Feb 2025; published by SAMA as SVG/PNG/EPS; encoded as U+20C1 SAUDI RIYAL SIGN in Unicode 17.0 (Sep 2025). U+FDFC `﷼` is a generic "rial" ligature, not the Saudi sign.
- SAMA usage rules: place **to the left of the number in every language, with a space**. Keep its proportions, allow clear space of one-third of the symbol height and check contrast. Never redraw, distort or mirror it. "Align with text direction" means glyph placement, not mirroring or repositioning relative to the number.
- Check the installed font and its web subset for U+20C1. Coverage varies. Use the bundled [saudi-riyal-symbol.svg](../assets/saudi-riyal-symbol.svg).

| Context | Render |
|---|---|
| Prices, totals, cards, tables | Wrap the SAMA SVG, a space and the amount in `<bdi dir="ltr">` with `white-space: nowrap`. Use `currentColor` |
| Verified self-hosted font with U+20C1 | Glyph via `@font-face` limited to `unicode-range: U+20C1`, first in stack, with fallback |
| Plain text (SMS, email subject, push, CSV, `<title>`, clipboard) | Arabic `1,234.50 ر.س`; English `SAR 1,234.50` (logical order). In mixed display text isolate the whole Arabic price with RLI U+2067 and PDI, English with LRI and PDI. Keep exports clean |
| Data and APIs | ISO `SAR` + amount; halalas for minor units (`references/localization/fields/business-and-money.md`) |
| Accessible name | Announce the amount and currency once. Hide the SVG if using hidden text for «ريال سعودي» or “Saudi riyals”. |

Pick `ر.س` or CLDR's `ر.س.` consistently per product; formal/financial docs use that form or `SAR`, never bare "SR".

### Typography

Font choice, licences, subsetting, kashida, truncation and PDF embedding: [Arabic typography](arabic-typography.md).

- Start with 16px or larger for web prose at default zoom. Try a line height of 1.6–1.8 for paragraphs and 1.3–1.4 for headings (**inferred**). Check joins and marks across widths. Let [reading measure and hierarchy](interface-design.md) vary by role and device.
- Keep `letter-spacing: 0` on Arabic via an unlayered `:lang(ar) { letter-spacing: 0 }` (base layers lose to utilities). Set `font-synthesis: none`, load real weights, and never use `uppercase`, `italic`, `small-caps`, tatweel stretching or `text-justify` in UI text. Use `tabular-nums` for prices, tables, counters and OTPs.

## Labels and messages

Use plain MSA for controls. For a campaign headline or service conversation, check
[copywriting](../language/copywriting.md), [dialects](../language/dialects.md) and
[communication defaults](../language/communication-defaults.md).

| Situation | Wording to test (**product default**) |
|---|---|
| Order received | «تم استلام طلبك» once receipt is confirmed. |
| Routine actions | Use a consistent verbal noun (مصدر) such as `حفظ`, `إلغاء`, `متابعة` or `إرسال`. |
| A decision with consequences | Name the effect. Pair «إيقاف التجديد؟» with a specific action. Avoid «موافق» alone. |
| Help and validation | Prompt with `يُرجى إدخال رقم الجوال`. Give the fix on error, as in `رقم الجوال غير صحيح. مثال: 0501234567`. |
| Save | Use «جارٍ الحفظ» during the operation and «تم الحفظ» after confirmation. Use «تعذّر حفظ التغييرات. يُرجى إعادة المحاولة.» only after a confirmed failure and when retry is safe **[verify]**. |

- Keep terms consistent across screens. Common choices (**product default**) include رقم الجوال، رمز التحقق (OTP)، تسجيل الدخول، السلة، إتمام الطلب، العنوان الوطني and الرقم الضريبي. For an explicit command use «أوقف تذكيرات هذا الجهاز» when that is the action.
- Use Arabic punctuation `،` U+060C, `؛` U+061B and `؟` U+061F. Omit the final full stop on buttons, labels and titles. Prefer words and «،» to `·` or dashes in prose.
- Translate by meaning. Remaining means «الباقي / باقي». Directional left is «يسار». Use «أقل» for a comparison with "under". Keep first person neutral. Use generic masculine for second person only and supply named third-person variants (يأكل/تأكل، انضمّ/انضمّت).
- Give each sentence one catalog key with placeholders in both `ar` and `en`. Use `Intl.PluralRules("ar")` or ICU. Supply a complete message for each of the [six forms](../language/termbase-and-ui-strings.md) (`zero`, `one`, `two`, `few`, `many`, `other`). Test «بعد 3 ساعات» and «بعد 23 ساعة» and catch errors such as «3 كوب» or «1 نجوم».
- Use metric units (كم، م، سم، كجم، جم، لتر، °م، م²) after the isolated number (`<bdi>120</bdi> م²`).
- Sort with `Intl.Collator('ar')`. Mark machine translations for review. Use `novalidate` / `noValidate` when replacing browser messages with [localized validation](forms-validation-and-ux.md).

### Pending results and language changes

Only backend or provider confirmation establishes that a payment, booking, OTP or ID check
succeeded. If the return URL says `status=paid` but the server has no result yet, show a pending state.
Check the original transaction before inviting another attempt. Localise the recovery action.
If confirmation is missing, say so. Name a cause such as a lost connection only if known.

Switch languages in place or show a branded splash during restart. Check digits, calendar and
hour cycle on real iOS and Android devices. See [native layouts](responsive-layout.md) for
keyboards and overlays and [search](search-and-discovery.md) for bilingual SEO and hreflang.

### Pre-delivery browser checks

1. Test RTL at 320, 375, 768, 1280 and 1440 px, and LTR at 390 and 1440 px. Repeat with
   keyboard only and at 200% zoom. Disable cache and reload with English saved.
2. Check panel edges and arrow keys. Submit invalid data and confirm focus reaches the first
   error in the page language.
3. Check the bidi examples above, `name.surname@example.sa`, `SA03 8000 0000 6080 1016 7519`,
   `300000000000003`, `-15%` and `10–20`. With Western digits selected, check notifications
   for stray U+0660–0669 and raw ISO dates.
4. For a riyal glyph, check `CSS.getPlatformFontsForNode`. Block the font and look for the SVG
   or text fallback. Verify direction, fonts, digits and currency in invoice print preview.
5. Check the normal run for console and network errors. Report any untested states.

## Sources

[Sources for this guide](../citations/localization/arabic-ui.md)
