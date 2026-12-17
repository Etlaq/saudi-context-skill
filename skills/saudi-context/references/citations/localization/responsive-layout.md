# Sources for responsive layout

Checked 17 December 2026. These are platform capabilities, web criteria and design advice.
No inference about Saudi legal applicability or compliance of any sampled site.

- **Verified** web criteria. W3C WCAG 2.2 [contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [text resizing](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), [focus not obscured](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) and [minimum target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). Follow definitions and exceptions for the element in question.
- **Verified** guidance. W3C [modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) describes focus containment and return, including exceptions when the trigger is gone or workflow advances.
- **Secondary-only** implementation references. MDN on [container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries), [minimum inline size](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-inline-size) and [responsive art direction](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture).
- **Verified** platform descriptions. Apple [custom relative font](https://developer.apple.com/documentation/swiftui/font/custom%28_%3Asize%3Arelativeto%3A%29) and [ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits), read through Apple’s documentation JSON. Android [nonlinear text scaling](https://developer.android.com/about/versions/14/features), [adaptive display sizes](https://developer.android.com/develop/ui/compose/layouts/adaptive/support-different-display-sizes) and [window insets](https://developer.android.com/develop/ui/compose/system/insets).
- **Verified** API support in Apple’s [vertical safe area inset](https://developer.apple.com/documentation/swiftui/view/safeareainset%28edge%3Aalignment%3Aspacing%3Acontent%3A%29-4s51l.md) and Android’s [Material 3 inset guidance](https://developer.android.com/develop/ui/compose/system/material-insets). Their use for a player is **inferred**.
- **Inferred** decision table, CSS dimensions, layout techniques and device exercises informed by [the page sample](interface-design.md). Native device outcomes and cross-framework parity remain **unverified**.

17 Dec 2026. Interruption tests are **inferred** design checks. See the [motion and critique comparisons](interface-design.md#design-skill-comparison).

## Follow-up checks on 17 December 2026

- **Verified** the [Android 14 guidance on line height](https://developer.android.com/about/versions/14/features) for TextView. The advice on sp applies to both text size and line height. Inspect marks at large text sizes in each toolkit.
- **Inferred** keeping the list stable when playback changes. Confirm scroll position on device.
- **Verified** the example in Chromium with a direct image, a picture containing an image and a text div alone. The text-only rule spans the explicit grid. The markup assumptions matter.

17 Dec 2026. **Verified** in Chrome for Testing 160 and WebKitGTK 2.54.2 on Linux with 100%, 200% and 400% page zoom. Only WebKitGTK was also tested at a 640px starting width. The reason for the layout difference is unresolved. The check covers desktop engines only.
