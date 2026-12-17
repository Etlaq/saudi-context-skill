# RTL frameworks and testing

Start with [Arabic UI](arabic-ui.md) for layout, mixed text, digits and the riyal sign.
The library settings below were checked against vendor docs and Node 22 on 26 Nov 2026.
Confirm the option names in your installed version.

## Defaults

1. **Set direction twice: on the document and in the library.** `dir` on `<html>` drives CSS;
   direction providers drive JS (arrow keys, popper placement, animation offsets).
2. **Open a dialog or date picker.** Menus, tooltips and toasts may also render outside the
   app root. Check the direction on the element that actually appears.
3. **Pin locale, digits and calendar in every `Intl` call.** Never rely on bare `ar`, `ar-SA` or
   `ar-AE` (see "Locale defaults").
4. **Add only Arabic skills and MCP servers you have read.** Those found are small and unreviewed.
5. **Test in Arabic.** Set the emulator locale, device language and screen reader voice separately.

## Decision guide

| Building | Read |
|---|---|
| React + Tailwind + shadcn/ui | Web table below, then [arabic-ui](arabic-ui.md) |
| React + MUI or Ant Design | Web table below |
| Flutter, Android, iOS, React Native | Native table below |
| Any `Intl` formatting | "Locale defaults" below |
| Plural strings | [UI strings](../language/termbase-and-ui-strings.md) (all six categories) |
| Fixtures, personas, fake IDs | [arabic-nlp-and-test-data](arabic-nlp-and-test-data.md) (Synthetic test data) |
| Screen readers | "Accessibility" below, then [digital-product-launch](digital-product-launch.md) |

Use the project’s stack. For layout changes see [web and native layouts](responsive-layout.md).
Ask only if the choice changes the deliverable and project context leaves it unresolved.

## Web libraries

Read from vendor pages on 26 Nov 2026 (sources in the companion file). Keep the DOM in reading
order; never fix mirroring with `flex-row-reverse` or container flips ([arabic-ui](arabic-ui.md)).

| Library | Direction setup | Watch for |
|---|---|---|
| Tailwind (v4.3 docs) | `rtl:` / `ltr:` variants; `ms- me- ps- pe-` set logical margins and padding. | Use `rtl:` only for physical items: icons, gradients, animation offsets. |
| shadcn/ui | `rtl: true` in `components.json` rewrites physical classes on add; `migrate rtl [path]` converts existing files; `add direction` adds provider; check which icons already flip. Mirror a directional glyph once. Reserve `rtl:rotate-180` for arrows symmetric about the shaft. | CLI skips some components (listed on page) and limits auto-transform by setup. |
| Radix Primitives | `Direction.Provider` at root inherits reading direction (v1.1.5). | Without it, arrow keys and popper side stay LTR in RTL (**inferred**, test it). |
| Material UI | `dir="rtl"` on root/subtree, theme `direction: 'rtl'`, and Emotion RTL `CacheProvider`. | Emotion RTL cache is easy to miss; subtree `dir` is supported. |
| Ant Design | `ConfigProvider` takes `direction` prop. | Shipped `ar_SA` locale not checked (**unverified**). |

## Native and cross-platform

| Platform | Vendor page note | Status |
|---|---|---|
| Android views | Declare `supportsRtl` and use start/end; bidi automatic from API 17; `android:autoMirrored="true"` on drawables. | Fetched |
| Flutter | `Directionality` sets ambient direction; localization delegates select from locale. | Fetched; widget quirks **unverified** |
| React Native | RTL blog post describes start/end styles instead of left/right. | Fetched (2016 post; check current docs) |
| SwiftUI / Compose | `layoutDirection` / `LayoutDirection` exist; pages script-rendered. | **unverified**: read in browser |

## Locale defaults

Node v22.23.1 (ICU 78.2, CLDR 48.0, Unicode 17.0), 26 Nov 2026. Re-run on every target runtime.

| Locale | Calendar | Digits | `dateStyle:'long'`, 26 Nov 2026 UTC |
|---|---|---|---|
| `ar-SA` | gregory | arab | ٢٦ نوفمبر ٢٠٢٦ |
| `ar-EG` | gregory | arab | ٢٦ نوفمبر ٢٠٢٦ |
| `ar-AE` | gregory | latn | 26 نوفمبر 2026 |
| `ar` | gregory | latn | 26 نوفمبر 2026 |
| `en-SA` | gregory | latn | November 26, 2026 |

- **Digit flip:** `ar-SA` and `ar-EG` default to Arabic-Indic; `ar` and `ar-AE` default to Western.
  Fallback from `ar-SA` to `ar` flips digits silently. Pin `-u-nu-latn` or `-u-nu-arab`
  ([arabic-ui](arabic-ui.md)).
- **`ar-SA` is not Umm al-Qura here:** resolved to `gregory`. Pin `-u-ca-islamic-umalqura` for
  Hijri ([calendar-time](../core/calendar-time.md)).
- **Currency strings** for SAR add bidi marks and `ر.س.`; riyal rule: [arabic-ui](arabic-ui.md).
- **Plural categories:** `Intl.PluralRules('ar')` has six: `zero`, `one`, `two`, `few`, `many`,
  `other` (0 zero, 1 one, 2 two, 3 few, 11 many, 100/101 other). Supply all six
  ([UI strings](../language/termbase-and-ui-strings.md)).
- **Lists & `Intl.Locale`:** `Intl.ListFormat('ar')` attaches و to the last item ("أ وب وج",
  Arabic grammar). `maximize()` gave `ar-Arab-SA`; `getCalendars`/`getNumberingSystems` were
  undefined on Node 22, so feature-detect them.

## Test setup

- Set browser `locale` (`ar-SA`) and `timezoneId` (`Asia/Riyadh`); Playwright documents both. Run
  flows in `ar-SA` and `en-SA`; screenshot at 375 px and 1280 px, once with Arabic web fonts
  blocked.
- Test bidi fixtures ([arabic-ui](arabic-ui.md) Bidi) and synthetic IDs/personas
  ([arabic-nlp-and-test-data](arabic-nlp-and-test-data.md)). Latin-only checkers miss Arabic copy.
- **Check the delivered font.** Only subset when [licensed](arabic-typography.md). Inspect supported code points
  and OpenType shaping (`fc-query` for coverage, `hb-shape` for joining/ligatures, `pyftsubset` to
  keep Arabic Presentation Forms `U+FB50–U+FDFF`, `U+FE70–U+FEFF` and `U+20C1`; **inferred**).
- Compare structure (digit set, calendar, direction) across ICU updates; strip U+200E, U+200F and
  U+061C first. Pseudo-localisation: [arabic-nlp-and-test-data](arabic-nlp-and-test-data.md) (QA
  checklist).

### Accessibility & screen-reader test script

- WCAG 2.2 is the W3C Recommendation; ISO/IEC 40500:2025 matches the Oct 2023 text. Saudi
  regulator/client level was not checked; ask and see
  [government-directory](../core/government-directory.md) for DGA. Use `dir="auto"` or `<bdi>` for
  unknown-direction text (W3C i18n).
- **VoiceOver (iOS) / TalkBack (Android) manual script:** behaviour has **no primary source** here
  (**secondary-only**); test on real devices with OS language set to Arabic (English OS falls back
  to wrong voice) alongside [digital-product-launch](digital-product-launch.md):
  1. **OTPs, phones & IDs:** verify digit-by-digit reading, not one large integer.
  2. **SAR amounts:** listen for one amount and currency name. Check for duplicate SVG announcements.
  3. **Dates & mixed bidi:** verify slash dates are not read as fractions and LTR brand/order IDs
     read in order without skipping words.
  4. **Focus & arrows:** verify swipe/focus order moves right-to-left and tabs/carousels match.

### Agent skills and MCP servers for Arabic

GitHub search on 26 Nov 2026 (**secondary-only**: snapshot, code unread): `Maryeus/rtl-skill`
(4 stars, 28 Mar 2026, RTL web apps), `jubyuhanna-create/arabic-ready` (14, 19 Oct 2026,
shaping/bidi/fonts), `muhmoosa/claude-arabic-docs` (6, 25 Nov 2026, Word/PDF/Docs),
`EngDawood/awesome-arabic-claude-skills` (5, 23 Nov 2026, list), and `S17S17/arabic-mcp-server`,
`arnizamani/arabic-dict-mcp`, `opin22/turath-mcp` (0–7 stars). Read the code, pin a commit and
prefer narrow tools ([tools](../core/tools.md)). No font-coverage or accessibility MCP appeared;
verify font coverage on the shipped file ([developer-resources](developer-resources.md)). shadcn
publishes an official skill (`skills add shadcn/ui`, component use only).

## Sources

[Sources for this guide](../citations/localization/rtl-frameworks-and-testing.md)
