# Arabic layouts on the web and in native apps

Use with [art direction](interface-design.md). Direction, mixed values and digits belong to
[Arabic UI](arabic-ui.md). For library setup and screen readers use [RTL testing](rtl-frameworks-and-testing.md).
Layout decisions are **inferred** unless a platform or standard is named.

## Plan what changes with space

Design the smallest useful state of each component. Decide which information must stay visible,
the part that can move and the condition that triggers the change. Check the actual container,
including a side panel, split view, dialog or translated label. Choose a breakpoint where the
content would collide or become ambiguous. A phone model is a poor proxy for that width.

| Component | Preserve | Adapt first |
|---|---|---|
| Story row | Title, destination, credit and relationship to art | Shrink the thumbnail, wrap the metadata, then stack the image. Give a long headline room. |
| Service lookup | Label, entered district, outcome and next step | Stack the button under the field. Move decoration below the result. Keep retry beside the failure. |
| Offer | Amount and unit, eligibility, deadline and action | Move the image or badge. Give the price group a separate line. Check [payment UX](payment-ux-and-integration.md). |
| Choice list | Comparable values, selected option and edit affordance | Put the secondary property on a new line. Announce selection in words. Keep position after return. |
| Audio player | Episode name, play state and accessible controls | Collapse secondary actions into a labeled menu. Reserve room under the last row for the player. |

## Web implementation

For a story row, keep a meaningful source order, an intrinsic thumbnail and a flexible text
track. An example starting point for a linked title with a decorative thumbnail follows.
Use a wrapping parent for the query. Keep the title link separate from author or audio actions.

```css
.feed { container-type: inline-size; }
.story {
  display: grid;
  grid-template-columns: 5rem minmax(0, 1fr);
  gap: 1rem;
  align-items: start;
  padding-block: 1rem;
}
.story img { display: block; inline-size: 100%; aspect-ratio: 1; block-size: auto; object-fit: cover; }
.story > div:only-child { grid-column: 1 / -1; }
.story > div { min-inline-size: 0; }
.story h2, .story p { margin: 0; }
.story p { margin-block-start: .5rem; }
.story .meta { display: flex; flex-wrap: wrap; gap: .25rem .75rem; }
.story bdi { overflow-wrap: anywhere; }
@container (inline-size < 22rem) {
  .story { grid-template-columns: minmax(0, 1fr); }
  .story img { inline-size: min(100%, 9rem); }
}
```

- Put the text in a div. If available, put an image or picture before it. Omit the media
  element entirely when there is no thumbnail. The text then spans both tracks. Keep the
  image noninteractive when the title already provides the destination. Give informative
  art a useful alternative. For long unbroken references allow wrapping inside the isolated
  value. Keep the original string available for copying. Avoid breaking every Arabic word.
- Use relative sizing for text. Reserve image dimensions before load. Use `<picture>` for a
  different crop, `srcset` and `sizes` for resolution choices. Check the first meaningful
  frame on a slow connection. Essential text and actions should work before animation,
  video or a webfont finishes. Keep a static composition for reduced motion.
- Test a real first visit. With a nonmodal consent banner, sticky action or chat bubble,
  reserve the occupied space or place it in normal flow. A safe-area inset alone cannot
  account for the banner. Check the last item, error summary and keyboard focus after
  scrolling. For a modal, keep focus inside until dismissal.
  Return it to the trigger or, if the trigger disappeared or the workflow advanced, to the next
  logical control.
- Reopen the page with the longest headline, no thumbnail, a late font and a missing font.
  Inspect at the widths in [browser checks](arabic-ui.md#pre-delivery-browser-checks) and on
  either side of the component breakpoint. Check actual glyph clipping and visual order even
  if the page has no horizontal scrollbar.
- Try browser zoom and window resizing separately. In a WebKitGTK test at 640 CSS px,
  the image sat beside the text at normal zoom and above it at 200%. Either can work if
  reading order, controls and content survive. Test the result at 400% as well.

## Motion and interruption

Use motion when it helps someone follow a change, feel a response or experience the work.
A still layout may already do the job. If the effect earns its place, test what happens when
someone interrupts it.

- Open a filter, reverse it halfway, then open it again. The panel, focus, scroll lock,
  selected filters and accessible expanded state should agree after the last action.
- With reduced motion, reach the same result. Watch for content left transparent or offscreen
  because the reveal never ran. Keep a clear static indication of what changed.
- In an expressive sequence, inspect the quiet intervals too. Does the Arabic line stay
  whole and readable long enough? Can someone start the task without waiting for the intro?

## Native implementation

Treat a native build as a separate layout. Translate the design’s roles to platform text styles
and units. Keep the same information when a compact row becomes a stack.

- **SwiftUI** (**verified** API behaviour). A custom font can scale relative to a text style
  with `Font.custom(_:size:relativeTo:)`. For width changes,
  `ViewThatFits(in: .horizontal)` selects the first child that fits horizontally, falling back to the last.
  Try a horizontal choice followed by a vertical one. Check that the first candidate cannot
  claim to fit by truncating its price or label. Test large accessibility sizes with Dynamic Type.
- **Android** (**verified** platform behaviour). For TextView set text size and line height in sp. Android 14
  supports nonlinear scaling to 200%. Do not derive row heights or padding from a single font
  multiplier. In Compose use the available window and content width, plus system bar and
  keyboard insets. Test with the keyboard visible and with gesture navigation.
- **Cross-platform** (**inferred**). Inspect the rendered control on each target. Check that
  localization, direction and text scaling reach sheets, embedded web views and custom
  controls. Avoid compensating for the same inset in both a parent and a child.
- **Player example** (**inferred**). Keep SwiftUI’s `safeAreaInset(edge: .bottom)` on the list.
  Show the player conditionally inside the inset so the list keeps its identity. With Compose Material 3 put it in the
  `Scaffold` bottom bar, pass the scaffold padding as `LazyColumn` content padding and
  consume the insets. Account for navigation bars inside a custom bar. Check the last row
  after the title wraps and after dismissing the player. Avoid a guessed fixed spacer.
- **Exercise a sequence.** Enter a district with the Arabic keyboard. Switch language or resize.
  Verify the value persists. Announce the result, recover from a timeout, select an option,
  background the app and return. Reconcile availability before claiming success. If the
  submitted result is unknown, check status before inviting a repeat submission.
- **Listening variation.** Open a long episode title with a Latin guest name. Minimize playback,
  enlarge text and scroll to the last episode. Check control names, actual playback state,
  duration order and return focus. Test dark appearance and an interrupted stream.

## Check the result

WCAG 2.2 AA web checks (**verified** criteria, subject to their stated exceptions) include
4.5:1 for ordinary text and 3:1 for qualifying large text, resizing text to 200% without
loss, and reflow at a width equivalent to 320 CSS px for vertically scrolling content.
Target size minimum is 24 × 24 CSS px with exceptions including spacing. Author content must
not entirely hide a component when it receives keyboard focus. These criteria do not establish a Saudi mandate or native units.

As a stricter **inferred** design goal, keep the entire focused action clear and make frequent
touch targets generous. Test the real tap area. Check visible focus, action order and a
non-color cue for errors and selections. Distinguish a web viewport test, a simulator run
and a real device with Arabic speech. Report what was actually tested.

[Sources for this guide](../citations/localization/responsive-layout.md)
