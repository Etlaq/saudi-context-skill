# Arabic UI

Arabic-first, bilingual (`ar-SA` / `en-SA`) interfaces: direction, bidi, digits, riyal sign, typography, UI copy.

## Defaults

- **Build RTL in from the first screen.**
- **Set `lang` and `dir` on `<html>` before first paint.** Arabic: `lang="ar-SA" dir="rtl"`; English: `lang="en-SA" dir="ltr"`. For a bilingual app, apply a saved choice in a tiny blocking `<script>` in `<head>` before the bundle loads, so the first render already has its final direction (setting it later, for example in a client-side effect, flashes the wrong layout). Persist the user's choice and take the language from it, not from IP or country.
- **Lay out with logical properties only**: `margin-inline-start`, `inset-inline-end`; in utility-class frameworks such as Tailwind, `ms- me- ps- pe- start- end- text-start text-end border-s border-e rounded-s rounded-e`. Keep the DOM in reading order and let `dir` reverse it, rather than "fixing" RTL with `flex-row-reverse`.
- **Western digits `0-9` in Arabic UI** by default, via `ar-SA-u-nu-latn`. Arabic-Indic digits are a deliberate product choice (more common in formal or government print); if chosen, use `nu-arab` everywhere, including charts. One digit system per product or asset. Always pin `-u-nu-` and `-u-ca-` explicitly.
- **Accept every digit set on input**: Western, Arabic-Indic `٠-٩` (U+0660–0669) and Persian `۰-۹` (U+06F0–06F9). Normalize to `0-9` in the parser or schema, before validation, not by regex over rendered text.
- **Isolate known LTR values** (phone, email, URL, IBAN, VAT number, order ID, OTP, codes) with `<bdi dir="ltr">`. Unknown-direction user text gets `dir="auto"`.
- **One component renders every SAR amount**: the SAMA SVG sign to the left of the number with a space; never U+FDFC `﷼`.
- **Keep Arabic at zero letter spacing, upright and in real weights**: emphasise with weight, size or colour.
- **Localise every state**: loading, empty, validation, error, offline, permission denied, success toast, 404, error boundary, `<title>`, meta description, accessible names.

## Decision guide

**Ask the user (or check the existing product) when:**
- the digit system isn't set, or the brand prints Arabic-Indic digits;
- the locale strategy isn't set: static `dir`, a saved choice, or `/ar` and `/en` routes;
- the riyal renderer isn't set: SVG (default), a verified self-hosted glyph font, or text;
- the copy register isn't set (`../language/dialects.md`); UI chrome defaults to plain MSA.

**Depends on context:**
- **Mirroring:** mirror what points along the reading direction (back and next arrows, chevrons, breadcrumbs, pagination, send, reply, undo and redo, progress and steppers, sidebar collapse). Keep these unmirrored: logos and payment marks (mada, Apple Pay, Visa), the riyal sign, flags, media controls, clocks, timers, refresh, checkmarks, close, plus and minus, search, the settings gear, charts and axes, maps, numbers, code and photos of real objects. The test: does the icon point "forward in reading"?
- **Physical utilities:** use direction variants (`rtl:` and `ltr:` in Tailwind, or CSS `:dir()` selectors) only for what is physical by nature: icon mirroring, light-source gradients and shadows, animation `x` offsets (multiply by `dir === "rtl" ? -1 : 1`). An `ltr` input inside an RTL form may need a direction variant (`rtl:text-right` in Tailwind) to line up with the other fields.
- **Drawers and sheets:** navigation opens from inline-start (the right in RTL); filter or detail panels from inline-end. If the component library has a direction provider or setting, set it at the root so portals, popovers and arrow keys follow `dir`. Pass `dir` to date pickers and `direction` to carousels.

## Core knowledge

### What `Intl` actually does

CLDR/ICU behaviour, shown through JavaScript `Intl` and measured with Bun 1.4.2 on 2026-10-19. Chromium ships the same CLDR data with minor drift; other ICU- or CLDR-based libraries vary by runtime and CLDR version.

| Call | Output | Consequence |
|---|---|---|
| `NumberFormat('ar-SA').format(1234.5)` | `١٬٢٣٤٫٥` | Bare `ar-SA` gives Arabic-Indic digits. Pin `nu-latn` or `nu-arab`. |
| `NumberFormat('ar-SA-u-nu-latn').format(1234.5)` | `1,234.5` | Western digits, `,` grouping, `.` decimal. |
| `…('ar-SA-u-nu-latn', {style:'currency', currency:'SAR'})` | RLM `1,234.50` NBSP `ر.س.` RLM | Adds bidi marks and a dotted abbreviation. Format the number and add the unit yourself. |
| `…('en-SA', {style:'currency', currency:'SAR'})` | `SAR 1,234.50` | No runtime emits U+20C1 yet. |
| `…('ar-SA-u-nu-latn', {style:'percent'}).format(0.15)` | `15٪` | Arabic percent sign; append `%` yourself if the design wants it. |
| `…('ar-SA-u-nu-latn').format(-1234.5)` | LRM `-1,234.5` | Negative numbers carry an LRM. |
| `new Intl.Locale('ar-SA').getWeekInfo()` | `{ firstDay: 7, weekend: [5, 6] }` | Sunday first; Friday–Saturday weekend. |

Tests that compare formatted strings strip U+200E, U+200F and U+061C and turn U+00A0 into a space first.

### Bidi

- Without isolation, `+966 50 123 4567` can render as `50 123 4567 966+`, and `INV-2026-0042` can scramble.
- In attributes (`title`, `placeholder`, `aria-label`) and plain text (`document.title`, notifications), wrap the inserted value in FSI U+2068 … PDI U+2069 at presentation time. Store values clean, without bidi controls; treat unexpected ones in identifiers as spoofing.
- LTR-valued inputs (phone, email, URL, IBAN, OTP, card) get `dir="ltr"` so the caret and selection behave; the label and error stay in the page direction. Wrap an OTP group in `dir="ltr"` so digit 1 is on the left in both languages.
- Isolate each item in a mixed list (`iPhone 16، Galaxy S25`), or the Arabic comma jumps.
- **Ranges reverse in RTL:** `16:00–20:00` can display as `20:00–16:00` inside Arabic. Write ranges in words («من 16:00 إلى 20:00»، «من الأحد 20 إلى الخميس 24 سبتمبر») or isolate the whole range as one LTR run. Collapse three or more consecutive days to «الأحد إلى الخميس», and compute weekday labels from the date rather than copying them from a design.
- **Signed numbers:** write the minus as U+2212 inside an LTR isolate and keep the Arabic unit outside it: «⁦−0.7⁩ كجم». A hyphen with an LRM still drifts next to Arabic.
- **Latin names inside Arabic** (store names, brands): isolate them with LRI…PDI and join with a no-break space: «⁦App Store⁩».
- **Compound values** such as "P 44 · C 68 · F 18" go in separate labelled cells in logical order, not one string. A stepper (`− value +`) stays one LTR group in both languages, with accessible names «زيادة» / «إنقاص».

### Saudi Riyal sign

- Approved 20 February 2025; designed and published by SAMA as SVG, PNG and EPS. Encoded as U+20C1 SAUDI RIYAL SIGN in Unicode 17.0 (September 2025).
- SAMA's usage rules as widely reported: the sign sits **to the left of the number in every language, with a space**; keep its proportions, clear space and contrast, and use the artwork as published, without redrawing, distorting or mirroring it. SAMA's guidelines also say to align the sign with the text direction; read that as placement of the glyph, not as mirroring or repositioning it relative to the number.
- U+FDFC `﷼` is a generic "rial" ligature, not the Saudi sign.
- Font support is thin: common Arabic web-font subsets end their `unicode-range` before U+20C1, while some current full system fonts include it. A developer machine may show the glyph while users see tofu, so confirm support on the fonts users actually get.
- The bundled artwork is [saudi-riyal-symbol.svg](../assets/saudi-riyal-symbol.svg), a copy of SAMA's download.

| Context | Render |
|---|---|
| Prices, totals, cards, tables | The SAMA SVG inline in `currentColor`, with screen-reader text and no line break between sign and number (`white-space: nowrap`) |
| A verified self-hosted font that contains U+20C1 | The glyph, from an `@font-face` limited to `unicode-range: U+20C1`, first in the stack, with a fallback |
| Plain text: SMS, email subject, push, CSV, PDF without embedded font, `<title>`, clipboard | Arabic `1,234.50 ر.س`; English `SAR 1,234.50` (logical order: the sign renders on the visual left in RTL and stays unmirrored) |
| Data and APIs | ISO `SAR` plus the amount; halalas where the provider wants minor units |
| Accessible name | `ريال سعودي` / `Saudi riyals` |

`ر.س` versus CLDR's `ر.س.`: pick one form per product. Formal or financial documents use that form or `SAR`, not a bare "SR". Money storage (integer halalas): `fields/business-and-money.md`.

### Typography

- Use one Arabic family with good Latin glyphs (for example IBM Plex Sans Arabic, Noto Naskh Arabic, Noto Kufi Arabic, Tajawal), so mixed lines share baselines. Kufi or geometric faces suit display; Naskh suits long reading. Self-host fonts where privacy or performance matters, and import only the weights you render.
- Body text at least 16px, line height 1.6–1.8; headings 1.3–1.4. `leading-none`, `leading-tight` or any equivalent tight line height clips dots and tails. Measure about 50–75 characters.
- Keep `letter-spacing` at 0 on Arabic (spacing breaks the joins). A base-layer `letter-spacing: normal` loses to utility classes, so add an unlayered `:lang(ar) { letter-spacing: 0 }`. Set `font-synthesis: none` and load every bold weight you use.
- Emphasise Arabic with weight, size or colour, not `uppercase`, `italic` or `small-caps`. Set UI text without tatweel stretching or `text-justify`.
- Use `tabular-nums` for prices, tables, counters and OTP fields.
- Arabic web-font subsets often omit Latin letters and digits, so pair the Arabic face with a Latin face. A build check that every character on each page is covered by a shipped font subset also catches a missing riyal glyph.

### UI copy mechanics

Tone and register: `../language/dialects.md`, `../language/communication-defaults.md`, `../language/copywriting.md`.

- Write Arabic from the meaning, not English word order: "Your order has been placed" → `تم استلام طلبك`.
- Buttons and menu items take the verbal noun (مصدر), which is short and gender-neutral: `حفظ`, `إلغاء`, `متابعة`, `إرسال`. Keep one verb per action across a flow.
- Helper text uses impersonal forms where possible: `يُرجى إدخال رقم الجوال`.
- Validation says what is wrong and how to fix it: `رقم الجوال غير صحيح. مثال: 0501234567`, not a bare `خطأ!` or `إدخال غير صالح`.
- Arabic punctuation: `،` U+060C, `؛` U+061B, `؟` U+061F. Buttons, labels and titles end without a full stop.
- Saudi UI vocabulary, as common usage: رقم الجوال (not المحمول or الموبايل), رمز التحقق (OTP), تسجيل الدخول, السلة, إتمام الطلب, العنوان الوطني, الرقم الضريبي.
- **Plurals:** Arabic has six CLDR categories: `zero` (0), `one` (1), `two` (2), `few` (n % 100 in 3–10: 3–10, 103–110…), `many` (n % 100 in 11–99: 11–99, 111…), `other` (100–102, 200–202…, and decimals). Worked ICU example: `../language/transcreation.md`. Use CLDR plural rules (`Intl.PluralRules("ar")` in JS, or your i18n library's ICU plural support) with a full message per form, rather than one `${n} منتج` for every n.
- **One catalog key per sentence**, with placeholders, instead of concatenated fragments: gender and agreement change. Same keys in `ar` and `en`, parity checked in a test.
- Turn off native form validation (the `novalidate` attribute; `noValidate` in JSX) and render your own messages; native bubbles follow the browser language, not the page.
- **Units:** metric throughout. Arabic labels: كم، م، سم، كجم، جم، لتر، °م، م². Put the number, isolated, before the unit: `<bdi>120</bdi> م²`.
- Sort with an Arabic collator (`Intl.Collator('ar')` in JS, or ICU collation for `ar` elsewhere), not code-point order.
- **Review** (`../language/dialects.md`): without a fluent Saudi reviewer, say so, list the strings that most need one (legal, payment, error, dialect) and label machine-translated Arabic unreviewed.
- **Status and dialog patterns** (**product default** from a Saudi app's specification or UX review): confirmation «تم + verbal noun» (e.g. «تم الحفظ»), progress «جارٍ + verbal noun» (e.g. «جارٍ الحفظ»), dialog titles as a verbal noun with «؟» («إيقاف التجديد؟»). Buttons on sensitive confirmations name the exact effect («أوقف تذكيرات هذا الجهاز») rather than «موافق». Errors say what happened, what didn't change and what to do: «لم يُحفظ. لم يتغير شيء. أعد المحاولة.»
- **Gender in UI strings** (**product default** from a Saudi app's specification or UX review): generic masculine is acceptable for second-person address only. First-person strings are written neutrally; strings about a named third person carry masculine and feminine variants (يأكل / تأكل، انضمّ / انضمّت) chosen by that person's declared gender.
- **Separators:** in Arabic running text, use «،» and words; "·" and dash-separated lists read as untranslated layout.
- **Plural traps:** 3–10 takes the plural («بعد 3 ساعات»), 11–99 the accusative singular («بعد 23 ساعة»، «23 تقييمًا»). Audits commonly find «بعد 23 ساعات», «3 كوب» and «1 نجوم», and raw message keys where a plural form is missing: test every form.
- **Translation traps:** "left" meaning remaining is «الباقي / باقي», not «يسار»; "under" meaning less than is «أقل».
- **Leaks:** when the product uses Western digits, test that no output string contains U+0660–0669; server-built notification text formats dates in the user's language, never raw ISO.

### Honest states

Only a backend or provider confirmation marks a payment, booking, OTP or identity check as succeeded. Until it arrives, show "pending confirmation", not "paid" or "verified", even if the return URL says `status=paid`.

### Mobile apps and websites

- **Native language switch:** a switch that restarts the app into a blank spinner reads as a crash. Restart into a branded splash, or switch language in place.
- **On-device `Intl`:** some mobile JS engines ship partial `Intl` data. Probe the numbering system, calendar and hour cycle on real devices, especially Android, before relying on them.
- **Bilingual websites:** Arabic at `/` and English at `/en/` (or the reverse, chosen deliberately); reciprocal hreflang for each language plus `x-default` in the head and the sitemap; `og:locale` `ar_SA` for Arabic; an Arabic `alternateName` in structured data; a bilingual 404 marked `noindex`.

## Check before delivering

Test in a real browser, not by reading the source: Arabic RTL at 320, 375, 768 and 1440 px, English LTR at 390 and 1440 px, keyboard-only and at 200% zoom.

- [ ] First paint: reloaded with a saved English choice and the cache disabled, the first paint is already LTR. A language switch changes `lang`, `dir`, `<title>`, meta description, every string, formats and accessible names, and keeps route and form state.
- [ ] Layout uses logical properties only: no physical `left`/`right`, `ml-`/`mr-` or `text-left`, and no `flex-row-reverse` hacks.
- [ ] Back and next arrows mirror; logos, the riyal sign, play buttons, clocks, checkmarks and charts stay unmirrored. Overlay components (in component-library terms: Dialog, DropdownMenu, Select, Popover, Sheet and Toast) open on the correct side and arrow keys move the right way.
- [ ] Digits and calendar come from pinned `-u-nu-` and `-u-ca-` tags, not bare `ar-SA`; the UI uses one digit system.
- [ ] Bidi fixtures read correctly in RTL: `+966 50 123 4567`, `name.surname@example.sa`, `INV-2026-0042`, `SA03 8000 0000 6080 1016 7519`, `300000000000003`, a Latin name in an Arabic list and the reverse, negative and zero amounts, `15%`, `10–20`.
- [ ] Forms: text inputs, not `type="number"` (`forms-and-fields.md`). `٠٥٠١٢٣٤٥٦٧`, `0501234567`, `+966501234567` and `501234567` all store as `+966501234567`; the first invalid field takes focus; errors are in the page language and announced.
- [ ] Riyal: the SAMA shape (never U+FDFC `﷼`) sits left of the number with a space in both languages, stays on one line with the number, and reads as `ريال سعودي` / `Saudi riyals`; `style:'currency'` output is reformatted, not pasted into the UI. In glyph mode, confirm which font painted the sign (Chromium DevTools Protocol `CSS.getPlatformFontsForNode`) and that blocking the font file falls back to the SVG or text, not tofu.
- [ ] Arabic has zero letter spacing, no uppercase, italic or faux bold; body line height 1.6–1.8 and headings 1.3–1.4, never `leading-none` or `leading-tight`; headings show complete dots and marks.
- [ ] Ranges are written in words or isolated as one run; no Arabic-Indic digit leaks into a Western-digit product.
- [ ] Plurals use every CLDR form (no `${n} items`), and each sentence is one catalog key.
- [ ] Arabic screens are fully Arabic: custom validation messages instead of native bubbles, no raw catalog keys, every error state translated. The console and network are clean.
- [ ] Print preview of an invoice keeps RTL, the Arabic font, the chosen digits and the riyal sign.

## Sources

Re-read SAMA's guidelines PDF before a brand-sensitive release and check the bundled SVG against SAMA's current file before any release. Re-check U+20C1 support in the fonts users get, and re-probe the `Intl` table after runtime or CLDR upgrades. Accessed 2026-10-19 unless noted.

- SAMA, riyal symbol: https://www.sama.gov.sa/en-US/Currency/SRS/Pages/default.aspx ; guidelines PDF: https://www.sama.gov.sa/ar-sa/Currency/SRS/Documents/Guidelines.pdf ; SVG: https://www.sama.gov.sa/ar-sa/Currency/Documents/Saudi_Riyal_Symbol-2.svg
- Unicode 17.0 UnicodeData (U+20C1, U+FDFC): https://www.unicode.org/Public/17.0.0/ucd/UnicodeData.txt ; riyal announcement: https://blog.unicode.org/2025/03/support-for-new-saudi-riyal-currency.html ; UAX #9: https://www.unicode.org/reports/tr9/
- CLDR: https://cldr.unicode.org/ ; W3C, direction in HTML: https://www.w3.org/International/techniques/authoring-html#direction ; Arabic layout requirements (ALReq): https://www.w3.org/TR/alreq/
- `Intl` probe: Bun 1.4.2 and Chromium, 2026-10-19.
- Unverified: how often Saudi apps use Western digits (an observation, not a survey); per-platform system-font support for U+20C1. Cross-source notes: `research/sources-and-research.md`.
