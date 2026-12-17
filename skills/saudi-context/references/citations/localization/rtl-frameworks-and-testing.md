# Sources: RTL frameworks and testing

Open these sources only to verify or cite a claim in `references/localization/rtl-frameworks-and-testing.md`. Fetched 26 Nov 2026 unless noted. Research record:
(repository only, `research/notes/agent-developer-design-resources-2026-11-26.md`).

## Fetched pages (read from the page)

- Tailwind RTL variants (docs showed v4.3): https://tailwindcss.com/docs/hover-focus-and-other-states ;
  margin utilities compile to `margin-inline-start/end`: https://tailwindcss.com/docs/margin
- shadcn/ui RTL: https://ui.shadcn.com/docs/rtl (`rtl: true`, `migrate rtl`, `add direction`,
  icon flip `rtl:rotate-180`, manual-migration list). Skills: https://ui.shadcn.com/docs/skills
- Radix Direction Provider (v1.1.5): https://www.radix-ui.com/primitives/docs/utilities/direction-provider
- Material UI RTL: https://mui.com/material-ui/customization/right-to-left/
- Ant Design ConfigProvider `direction`: https://ant.design/components/config-provider/
- Android RTL and autoMirrored:
  https://developer.android.com/training/basics/supporting-devices/languages
- Flutter: https://api.flutter.dev/flutter/widgets/Directionality-class.html ;
  https://docs.flutter.dev/ui/internationalization (only existence of direction handling read)
- React Native RTL post (2016): https://reactnative.dev/blog/2016/08/19/right-to-left-support-for-react-native-apps
- Playwright locale and timezone emulation: https://playwright.dev/docs/emulation
- WCAG overview (ISO/IEC 40500:2025, EN 301 549 note): https://www.w3.org/WAI/standards-guidelines/wcag/
- `dir="auto"` and `<bdi>`: https://www.w3.org/International/questions/qa-html-dir

## Runtime probe (verified fact for that runtime only)

Node v22.23.1, ICU 78.2, CLDR 48.0, Unicode 17.0, 26 Nov 2026: `Intl.DateTimeFormat` and
`Intl.NumberFormat` `resolvedOptions()` for `ar-SA`, `ar-EG`, `ar-AE`, `ar`, `en-SA`;
`Intl.PluralRules('ar')` categories and `select` for 0, 1, 2, 3, 11, 100, 101;
`Intl.ListFormat('ar')`; `Intl.Locale('ar-SA').maximize()`. Not run on browsers, Bun, Deno,
Hermes or mobile system ICU.

## Pages that returned no usable text (unverified)

- Apple `layoutDirection`: https://developer.apple.com/documentation/swiftui/environmentvalues/layoutdirection
- Apple HIG RTL: https://developer.apple.com/design/human-interface-guidelines/right-to-left
- Compose `LayoutDirection`:
  https://developer.android.com/reference/kotlin/androidx/compose/ui/unit/LayoutDirection

## secondary-only

- Skills and MCP landscape: GitHub repository search API, 26 Nov 2026 (names, descriptions,
  stars, push dates). Code not read. Repositories: Maryeus/rtl-skill, jubyuhanna-create/arabic-ready,
  muhmoosa/claude-arabic-docs, EngDawood/awesome-arabic-claude-skills, S17S17/arabic-mcp-server,
  arnizamani/arabic-dict-mcp, opin22/turath-mcp.
- VoiceOver and TalkBack Arabic behaviour: only vendor-blog summaries from web search; no primary
  source; left unverified in the guide.
- Radix keyboard and popper behaviour without the provider: **inferred** from the docs' purpose
  statement, not tested.
- Ant Design Arabic locale existence: not checked (**unverified**).

For Arabic plural forms see [UI string evidence](../language/termbase-and-ui-strings.md).

## Layout follow-up, 17 December 2026

Choosing the current stack and checking the licence before subsetting are **inferred** workflow decisions.
See [platform evidence](responsive-layout.md) and [type references](arabic-typography.md).

17 Dec 2026. **Inferred** checks for generated components. The direction provider, icon library or component may already mirror the icon.
