# Arabic interface checks at desktop browser zoom

17 December 2026 · Follow-up to the [AGY review](agy-review-2026-12-17.md) · S4 and S9

**Resize the window and change the browser zoom separately.** At the same 640 CSS px
viewport width, WebKitGTK kept the illustration beside the story at normal zoom and moved
it above the story at 200%. Both versions were usable. A test that only resizes the window
would miss the second layout.

## Page zoom and reflow

We ran Chrome for Testing 160.0.8195.19 and WebKitGTK 2.54.2 in isolated desktop sessions
on Fedora 45. We used Chrome’s tab zoom and WebKit’s WebView zoom level. The illustration
and text were laid out with the [example CSS](../../skills/saudi-context/references/localization/responsive-layout.md#web-implementation)
and its 22rem container query. The root stayed at the browser default.

| Starting width | Page zoom | Reported inner width | Chrome | WebKitGTK |
|---|---|---|---|---|
| 1280 | 100% | 1280 | Two columns | Two columns |
| 1280 | 200% | 640 | Two columns | Stacked |
| 1280 | 400% | 320 | Stacked | Stacked |
| 640 | 100% | 640 | Not repeated | Two columns |

Each run had six rows, Arabic and English with a direct image, a picture element and no
thumbnail. We measured the text and media rectangles. The text-only row occupied the full
grid in every run. Neither direction caused horizontal page overflow. Chrome reserved some
width for the scrollbar, so the comparison used the actual grid width. The table documents
these two builds. The reason for the difference at 200% remains open.

In the standalone [website study](arabic-web-design-2026-12-17.md) gallery, both engines
showed 42 entries. Searching for «مَنْـزِل» found one. At all three zoom levels the comparison
opened with focus on Close, fit without horizontal scrolling and returned focus to the
original preview. Chrome used Enter and Escape. WebKit used scripted focus and clicks,
including a switch to the phone preview.

## What reached the screen reader

We used the [riyal SVG](../../skills/saudi-context/references/assets/saudi-riyal-symbol.svg)
inside an isolated price on a test payment button. The SVG had `aria-hidden="true"`.
The [currency name](../../skills/saudi-context/references/localization/arabic-ui.md#saudi-riyal-sign)
was visually hidden text after the amount. In both engines the sign remained to the left of
the number with a gap. The four character positions in the separate `-15%` control increased
from left to right inside both Arabic and English sections.

On Chrome we read button names from AT-SPI and checked the text Orca 51.1 sent to Speech
Dispatcher 0.12.1 when we focused each button individually. The strings agreed.

| Control | Text sent before the button role |
|---|---|
| Arabic payment | `الدفع 1,234.50 ريال سعودي` |
| English payment | `Pay 1,234.50 Saudi riyals` |
| Signed percentage in either direction | `-15%` |

Each focused payment button produced a single amount and currency name. Automatic page
reading on startup produced repeated messages, so this result applies only to individual
focus events. We used a silent audio sink. The logs establish the text sent to speech
synthesis. They cannot establish pronunciation of the minus sign, decimal or currency.

No connected test phone was visible over USB. Native iOS and Android layouts, Safari,
VoiceOver, TalkBack and listening with an Arabic speaker remain untested. On a device,
check whether the listener can repeat the exact amount, currency and sign without viewing
the screen. Repeat at large text sizes and verify that the focused action stays visible.
