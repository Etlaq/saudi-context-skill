# Arabic UI

Arabic-first and bilingual (`ar-SA` / `en-SA`) interfaces: direction, bidi, digits, riyal sign, typography and UI copy.

## Defaults

- **Support RTL from the first screen.**
- **Set `lang` and `dir` on `<html>` before first paint.** Arabic: `lang="ar-SA" dir="rtl"`; English: `lang="en-SA" dir="ltr"`. Apply a saved choice in a blocking `<head>` `<script>` before the bundle loads; setting it later flashes the wrong layout. Persist the choice; never infer language from IP or country.
- **Logical properties only**: `margin-inline-start`, `inset-inline-end`; in Tailwind, `ms- me- ps- pe- start- end- text-start text-end border-s border-e rounded-s rounded-e`. Keep DOM in reading order; never fix RTL with `flex-row-reverse`.
- **Western digits `0-9` in Arabic UI** via `ar-SA-u-nu-latn`. Arabic-Indic digits (`nu-arab`) are a deliberate product choice; if chosen, use them everywhere including charts. Always pin `-u-nu-` and `-u-ca-`.
- **Accept every digit set on input**: Western, Arabic-Indic `٠-٩` (U+0660–0669) and Persian `۰-۹` (U+06F0–06F9). Normalise to `0-9` in the parser/schema before validation, not by regex over rendered text.
- **Isolate known LTR values** (phone, email, URL, IBAN, VAT number, order ID, OTP, codes) with `<bdi dir="ltr">`; unknown-direction user text gets `dir="auto"`.
- **One component renders every SAR amount**: the SAMA SVG sign to the left of the number with a space; never U+FDFC `﷼`.
- **Keep Arabic at zero letter spacing, upright and in real weights**: emphasise with weight, size or colour.
- **Localise every state**: loading, empty, validation, error, offline, permission denied, success toast, 404, error boundary, `<title>`, meta description, accessible names.

## Decision guide

**Ask the user (or check the existing product) when:** the digit system isn't set or the brand prints Arabic-Indic; the locale strategy isn't set (static `dir`, saved choice, or `/ar` and `/en`); the riyal renderer isn't set (SVG default, verified self-hosted glyph font, or text); the copy register isn't set (`references/language/dialects.md`; UI chrome defaults to plain MSA).

**Depends on context:**
- **Mirroring:** mirror reading-direction icons (back/next arrows, chevrons, breadcrumbs, pagination, send, reply, undo/redo, steppers, sidebar collapse). Keep unmirrored: logos, payment marks (mada, Apple Pay, Visa), riyal sign, flags, media controls, clocks, timers, refresh, checkmarks, close, +/-, search, gear, charts/axes, maps, numbers, code, real-object photos. Full rules: [Arabic design](arabic-design.md).
- **Physical utilities:** use `rtl:`/`ltr:` or `:dir()` only for physical items: icon mirroring, light-source gradients/shadows, animation `x` offsets (`dir === "rtl" ? -1 : 1`). An `ltr` input in an RTL form may need `rtl:text-right` to align.
- **Drawers and sheets:** navigation opens from inline-start (right in RTL); filter/detail panels from inline-end. Set the component library's direction provider at the root so portals, popovers and arrow keys follow `dir`; pass `dir` to date pickers and `direction` to carousels ([RTL frameworks and testing](rtl-frameworks-and-testing.md)).

## Core knowledge

### What `Intl` actually does

JS `Intl` output from Bun 1.4.2 on 2026-10-19 (differs by runtime/CLDR; re-probe on supported targets):

| Call | Output | Consequence |
|---|---|---|
| `NumberFormat('ar-SA').format(1234.5)` | `١٬٢٣٤٫٥` | Bare `ar-SA` gives Arabic-Indic. Pin `nu-latn` or `nu-arab`. |
| `NumberFormat('ar-SA-u-nu-latn').format(1234.5)` | `1,234.5` | Western digits, `,` grouping, `.` decimal. |
| `…('ar-SA-u-nu-latn', {style:'currency', currency:'SAR'})` | RLM `1,234.50` NBSP `ر.س.` RLM | Adds bidi marks and dotted abbreviation. Format number and add unit yourself. |
| `…('en-SA', {style:'currency', currency:'SAR'})` | `SAR 1,234.50` | Probe did not emit U+20C1. Check deployed runtime. |
| `…('ar-SA-u-nu-latn', {style:'percent'}).format(0.15)` | `15٪` | Arabic percent sign; append `%` if desired. |
| `…('ar-SA-u-nu-latn').format(-1234.5)` | LRM `-1,234.5` | Negative numbers carry LRM. |
| `new Intl.Locale('ar-SA').getWeekInfo()` | `{ firstDay: 7, weekend: [5, 6] }` | Sunday first; Fri–Sat weekend. |

Tests comparing formatted strings strip U+200E, U+200F and U+061C and turn U+00A0 into a space first.

### Bidi

- Without isolation, `+966 50 123 4567` can render as `50 123 4567 966+`, and `INV-2026-0042` scrambles.
- In attributes (`title`, `placeholder`, `aria-label`) and plain text (`document.title`, notifications), wrap inserted values in FSI U+2068 … PDI U+2069 at presentation time. Store clean values without bidi controls; reject unexpected ones in identifiers as spoofing (`references/localization/forms-validation-and-ux.md`).
- LTR-valued inputs (phone, email, URL, IBAN, OTP, card) get `dir="ltr"` for caret/selection; labels and errors stay in page direction. Wrap an OTP group in `dir="ltr"` so digit 1 is on the left.
- Isolate each item in a mixed list (`iPhone 16، Galaxy S25`), or the Arabic comma jumps.
- **Ranges reverse in RTL:** `16:00–20:00` can display as `20:00–16:00`. Write ranges in words («من 16:00 إلى 20:00»، «من الأحد 20 إلى الخميس 24 سبتمبر») or isolate the whole range as LTR. Collapse 3+ consecutive days to «الأحد إلى الخميس» and compute weekdays from the date.
- **Signed numbers:** use U+2212 inside an LTR isolate with Arabic unit outside: «⁦−0.7⁩ كجم». Hyphen + LRM still drifts.
- **Latin names inside Arabic** (stores, brands): isolate with LRI…PDI and join with NBSP: «⁦App Store⁩».
- **Compound values** ("P 44 · C 68 · F 18"): use separate labelled cells in logical order. A stepper (`− value +`) stays one LTR group with accessible names «زيادة» / «إنقاص».

### Saudi riyal sign

- Approved 20 Feb 2025; published by SAMA as SVG/PNG/EPS; encoded as U+20C1 SAUDI RIYAL SIGN in Unicode 17.0 (Sep 2025). U+FDFC `﷼` is a generic "rial" ligature, not the Saudi sign.
- SAMA usage rules: place **to the left of the number in every language, with a space**; keep proportions, clear space of one-third of the symbol height and adequate contrast; never redraw, distort or mirror. "Align with text direction" means glyph placement, not mirroring or repositioning relative to the number.
- Font support is thin: common Arabic web subsets end before U+20C1, while some current system fonts include it. Bundled artwork: [saudi-riyal-symbol.svg](../assets/saudi-riyal-symbol.svg).

| Context | Render |
|---|---|
| Prices, totals, cards, tables | SAMA SVG inline in `currentColor`, SR text, `white-space: nowrap` |
| Verified self-hosted font with U+20C1 | Glyph via `@font-face` limited to `unicode-range: U+20C1`, first in stack, with fallback |
| Plain text (SMS, email subject, push, CSV, `<title>`, clipboard) | Arabic `1,234.50 ر.س`; English `SAR 1,234.50` (logical order: visual left in RTL, unmirrored) |
| Data and APIs | ISO `SAR` + amount; halalas for minor units (`references/localization/fields/business-and-money.md`) |
| Accessible name | `ريال سعودي` / `Saudi riyals` |

Pick `ر.س` or CLDR's `ر.س.` consistently per product; formal/financial docs use that form or `SAR`, never bare "SR".

### Typography

Font choice, licences, subsetting, kashida, truncation and PDF embedding: [Arabic typography](arabic-typography.md).

- Body >=16px, line height 1.6–1.8; headings 1.3–1.4; measure 50–75 chars. Tight line heights (`leading-none`, `leading-tight`) clip dots and tails.
- Keep `letter-spacing: 0` on Arabic via an unlayered `:lang(ar) { letter-spacing: 0 }` (base layers lose to utilities). Set `font-synthesis: none`, load real weights, and never use `uppercase`, `italic`, `small-caps`, tatweel stretching or `text-justify` in UI text. Use `tabular-nums` for prices, tables, counters and OTPs.

### UI copy mechanics

Tone/register: `references/language/dialects.md`, `references/language/communication-defaults.md`, `references/language/copywriting.md`.

- Write from meaning, not English order: "Your order has been placed" → `تم استلام طلبك`.
- Buttons/menus take the verbal noun (مصدر): `حفظ`, `إلغاء`, `متابعة`, `إرسال`; one verb per action across a flow. Impersonal helper text: `يُرجى إدخال رقم الجوال`.
- Validation names error and fix: `رقم الجوال غير صحيح. مثال: 0501234567`, not `خطأ!` or `إدخال غير صالح`.
- Arabic punctuation: `،` U+060C, `؛` U+061B, `؟` U+061F; no full stop on buttons, labels or titles.
- Common UI vocabulary (**product default**): رقم الجوال (not المحمول/الموبايل), رمز التحقق (OTP), تسجيل الدخول, السلة, إتمام الطلب, العنوان الوطني, الرقم الضريبي.
- **Plurals:** six CLDR categories (`zero` 0, `one` 1, `two` 2, `few` n%100 in 3–10, `many` n%100 in 11–99, `other` 100–102… and decimals). Use `Intl.PluralRules("ar")` / ICU plurals with a full message per form (`references/language/termbase-and-ui-strings.md`). **Traps:** 3–10 takes plural («بعد 3 ساعات»), 11–99 accusative singular («بعد 23 ساعة»، «23 تقييمًا»); test every form for «بعد 23 ساعات», «3 كوب», «1 نجوم» and missing keys.
- **One catalog key per sentence** with placeholders (never concatenated fragments); same keys in `ar` and `en`. Disable native validation (`novalidate` / `noValidate`).
- **Units:** metric throughout (كم، م، سم، كجم، جم، لتر، °م، م²); isolated number before unit (`<bdi>120</bdi> م²`). Sort with `Intl.Collator('ar')`. Review strings per `references/language/dialects.md`; mark MT Arabic unreviewed.
- **Status/dialog & gender** (**product default**): confirmation «تم + مصدر» («تم الحفظ»), progress «جارٍ + مصدر» («جارٍ الحفظ»), dialog title as مصدر + «؟» («إيقاف التجديد؟»), explicit action button («أوقف تذكيرات هذا الجهاز») not «موافق». Errors: «لم يُحفظ. لم يتغير شيء. أعد المحاولة.» Generic masculine for 2nd person only; 1st person neutral; named 3rd person carries masc/fem variants (يأكل/تأكل، انضمّ/انضمّت).
- **Separators, traps, leaks:** use «،» and words in prose (not `·` or dashes). "left" (remaining) = «الباقي / باقي» not «يسار»; "under" (<) = «أقل». Test outputs for leaked U+0660–0669 when Western digits are configured, and never emit raw ISO dates in server notifications.

### Honest states and mobile

- Only a backend/provider confirmation marks payment, booking, OTP or ID check as succeeded; until then show "pending confirmation", even if return URL says `status=paid`.
- **Native switch:** show a branded splash on restart or switch in place. Probe `Intl` numbering, calendar and hour cycle on real Android/iOS devices. Bilingual SEO/hreflang: `references/localization/search-and-discovery.md`.

### Pre-delivery browser checks

Test real browsers at 320/375/768/1280/1440 px (RTL) and 390/1440 px (LTR), keyboard-only and 200% zoom: first paint honours saved English choice with cache off; overlays open on inline side with `dir` arrow keys; bidi fixtures (`+966 50 123 4567`, `name.surname@example.sa`, `INV-2026-0042`, `SA03 8000 0000 6080 1016 7519`, `300000000000003`, mixed lists, `-15%`, `10–20`) render cleanly; invalid submit focuses first error in page language; `CSS.getPlatformFontsForNode` confirms riyal font and blocking falls back to SVG/text without tofu; zero console/network errors; invoice print preview keeps RTL, font, digits and riyal sign.

## Sources

[Sources for this guide](../citations/localization/arabic-ui.md)
