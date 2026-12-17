# Arabic web design study · 17 December 2026

Start with the [42 annotated pages](../../skills/saudi-context/references/citations/localization/interface-design.md)
or [download the measurements](arabic-web-design-2026-12-17.csv). The sample includes two starting
points and 40 related pages. Some are Arabic sites outside Saudi Arabia. The publication and its
type specimen count separately.

## What makes these pages feel considered?

My reading of the two references is that each assigns the most expressive design choice to the
thing a visitor came to see. On [Mnzil](https://mnzil.com/) that is a worker and a short line about
housing. On [Thmanyah](https://thmanyah.com/) it is the lead story and its art. Imagine replacing
today’s lead. The publication still looks recognizable because the title, summary and author
return to familiar positions. Replace the worker on Mnzil with an unrelated photo and the blue
trail loses its point. A service needs a picture specific to the job. A publication needs a layout
that can accommodate a different picture tomorrow.

### A short route through the collection

| Compare | Where to look | Try this on another brief |
|---|---|---|
| [ثمرة](https://thamra.sa/) and [Locationart](https://locationart.net/) | Closest crossover. The produce crate connects the final orange line to a lot. Locationart uses a similarly selective accent beside a monochrome photograph. | Keep just the words that say what is being offered. Does the crop still explain the offer? |
| [هبوب](https://www.hbob.sa/ar/) and [تريهاوس](https://www.treehaus.studio/) | Closest to the scale of Mnzil. Hbob draws out the joins. Treehaus gives the reel a line of its own. | Test the longest real phrase on two lines before editing the type size. |
| [غاية](https://www.ghy.sa/) and [المنشاوي](https://www.elminshawy.net/) | A changing highlighted verb versus a still portrait with lettering. | Pause the animation. A single frame should still make a complete statement. |
| [ثمود](https://www.thamood.me/) and [الفراتس](https://alpheratzmag.com/) | Two alternatives to Thmanyah’s index. One uses small drawings and an even pace. The other gives a single illustration more of the page. | Replace the lead with the longest title in the archive and a two-person credit. Check what the reader can still distinguish. |
| [مايكس](https://micspod.com/) and [معازف](https://ma3azef.com/) | One promotes a particular episode. The other lets the listener scan a collection. | Sketch the screen after pressing play. Check access to the last item and who is speaking. |
| [خيوط الثقافة](https://threads.sa/ar) and [رصف](https://www.rasf.sa/) | Open space makes a fine stroke or a vowel mark visible against detailed imagery. | Look at the background under the smallest marks in both crops. Give the copy its own quiet area if the photo changes. |

These are editorial judgments. None of these tests establishes that a style increases conversion or that Saudi audiences share one taste.

## Two different scales

| Live role | Wide | Narrow | Design consequence |
|---|---|---|---|
| Mnzil lead | 72 / 90.72, weight 800 | 40 / 50.4, weight 800 | The subject moves above the words. The short line can shrink substantially. |
| Mnzil supporting line | 19 / 24.7 | 19 / 24.7 | The explanation keeps its reading size. The ratio of headline to support changes from 3.79 to 2.11. |
| Thmanyah feed title | 20 / 32, weight 600 | 16 / 24, weight 600 | Image, headline, summary and credit remain a unit. |
| Feed summary | 14 / 20 | 14 / 20 | With only 2px between title and summary on mobile, weight and proximity do more work. |
| [Feature](https://thmanyah.com/post/1nhwwhjexz_1jhggnmybp) headline | 32 / 38 | 32 / 38 | The destination has its own scale. |
| Feature paragraph | 18 / 32, width 668 | 18 / 32, width 326 | Narrow the column and let the paragraph grow taller. |

Size / line height in CSS px at 1440 and 390. On the feed, the lead group occupied about
1170px with 135px outer margins on desktop and 358px with 16px margins on a phone. The feature
text gets another 16px of breathing room per side on mobile. A shared outer grid can support a
wide image, a scan-friendly row and a narrower reading column.

At 320, 375, 390 and 768 the sampled Mnzil and Thmanyah lead sizes were 40 and 16 respectively.
At 1280 and 1440 they were 72 and 20. These observations bound a change between sampled widths.
They do not identify the exact breakpoint. Across the 16 brand pages, median sampled size went
from 83 to 41.8. Across nine editorial pages it went from 36 to 24. Those roles range from
mastheads to story titles. A universal mobile multiplier would shrink some reading text for no reason.

### What the browser actually drew

- Mnzil used [HT Equilibra A](https://www.haditypefoundry.com/font/ht-equilibra) Black for the
  lead. The browser reported a Regular face for supporting copy requested at 350. The visible
  lead had tracking of −0.72px and −0.4px. An intro layer gave different measurements. Wait for
  the composition to settle, then inspect the visible run. Start new Arabic UI at zero tracking.
- Thmanyah explains its [Naskh wordmark, highlights and softened edges](https://thmanyah.com/post/2620_1jhggnmybp).
  See also [Milk Network’s identity project](https://milknetwork.com/work/thmanyah/). The feed
  and article used **IBM Plex Sans Arabic**. The [type specimen](https://font.thmanyah.com/)
  demonstrates a different family. A wordmark, a marketing site and an article need separate checks.
- Twelve of 42 sampled desktop PostScript names began with Thmanyah, six with IBM Plex.
  Discovery included [Ilham’s Thmanyah filter](https://www.ilham.io/fonts/thmanyah-sans/),
  which biases these counts. Only Ghayah switched sampled faces across widths, from Black to
  Bold. The same face can behave quite differently through changes in measure, leading and image scale.
- [Thmanyah’s terms](https://font.thmanyah.com/licenses) allow personal and commercial design
  with conditions on software distribution and extraction. Confirm a proposed packaging method
  before shipping. For a self-hosted bilingual starting point, consider IBM Plex under its
  [OFL terms](https://raw.githubusercontent.com/IBM/plex/master/LICENSE.txt). Retain the notices.
  No sampled site’s font files were added to the skill.
- The [nine-file probe](../../skills/saudi-context/references/citations/localization/arabic-typography.md#font-file-check-on-17-december-2026)
  found no U+20C1 in the sampled Google Fonts Regular subsets, even though each Latin Extended
  CSS range spanned that code point. Check the binary, the selected face and the visible fallback.

## Details worth changing when adapting the work

1. **The first visit.** A consent panel partly covered Mnzil’s booking action at 390 and 320.
   Test before dismissing it. Let nonmodal content occupy layout space, or reserve its actual
   height. Check the action with a keyboard and a pointer. Partial coverage alone does not
   establish a [focus-obscuration failure](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).
2. **Small accent text.** Calculated sRGB contrast for Mnzil’s blue #3043E3 on #E9F5F8 was
   6.22:1. Red #BD0000 on #F5B31F was 3.59:1. Check the rendered button size and weight.
   Thmanyah’s #29292D on #F6F4EE was 13.17:1. The sampled 14px orange credit #FA541C
   against that surface gives 3.01:1, below the [ordinary-text threshold](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
   Keep the brighter accent for highlights and try #B13A0B for small links on that surface
   (5.49:1). Verify final compositing, states and focus. These are color pairs, not site audits.
3. **Live text.** One Hbob verb contained eight tatweels on desktop and two on mobile.
   Move that width into the surrounding artwork or rephrase a line. Preserve original user
   submissions. Normalize search copies separately.
4. **Document language.** Seven sampled roots lacked an explicit RTL direction. Three of
   those advertised English. A subtree can still look correct. Check the document language,
   direction, title, accessible labels and portal roots before relying on a screenshot.
5. **Loading.** On both starting pages at 390 the sampled words appeared with webfonts
   blocked by the 12-second check. The intro and fallback changed what appeared earlier.
   Check a cold load, reduced motion, missing fonts and a return visit separately. The timing
   of this run is unsuitable for a performance comparison.

## How we checked

Chromium 160 with ar-SA locale, 1440 × 990 and 390 × 844 CSS px, touch emulation at phone
width. We captured first visits, inspected the composition and selected one rendered text role
per page. AlHudood’s mobile section label began at y=856, below the 844px screenshot.
For Yaqoot we sampled the same red phrase at both widths. Its parent also contains Medium
text, so the parent’s weight and color cannot describe the highlighted words. Computed CSS supplied the requested family, weight, size, leading, tracking and
color. Chromium’s `CSS.getPlatformFontsForNode` supplied the rendered font information.
The CSV retains internal labels, including unusual PostScript strings for Yaqoot and Newart.
The list uses the browser’s readable family names for those two entries. Covers, animation frames and lead stories may change.
The screenshots are in a separate local study gallery. The repository contains links and
measurements so the skill can travel without the artwork.

Three subagents compared the visual references. Three more edited separate sections, and two
tested prompts independently. The AGY CLI completed eight design critiques and six reviews
of 18 localization guides with their citations. Three timed-out reviews succeeded on a second
attempt. Suggestions were checked against the pages, source documents and product constraints.
We discarded unsupported promises of same-day service and claims of conversion lift.

The [art direction guide](../../skills/saudi-context/references/localization/interface-design.md)
covers composition. The [layout guide](../../skills/saudi-context/references/localization/responsive-layout.md)
covers live components and native layouts. [Arabic UI](../../skills/saudi-context/references/localization/arabic-ui.md)
owns direction and formatting. [Copywriting](../../skills/saudi-context/references/language/copywriting.md)
shows how a district lookup and an editorial summary change with the available facts.

## Behavioral results

Used the [agent scenarios](../../docs/agent-scenarios.md). The first group records independent
answers and a direct read of the revised routes. The second group records manual regression
checks. An Arabic draft marked **[verify]** still needs a Saudi editor. A passing design answer
means the proposal met the scenario criteria. It says nothing about a deployed service.

### Same workshop, different intentions

**S16 · Service, pass.** The proposed image was a pair of tweezers at a watch face. A red
second hand returned as a small detail beside the result. The desktop picture sat to the left.
On a phone, the district, condition and action came before the crop, clear of the consent panel.
The question «ساعتك تقدّم أو تأخّر؟» led to «اسم الحي» and «التحقق من التغطية».
The scope line «التحقق من التغطية لا يحجز موعدًا» rules out a reservation. Keep the district
editable in all three outcomes **[verify]**.

| Evidence | Reply | Next move |
|---|---|---|
| District covered | الخدمة متاحة في حيّك | Explain the actual way to contact the workshop. |
| District excluded | الخدمة غير متاحة في حيّك حاليًا | Let the visitor change the district. |
| No answer | تعذّر التحقق من التغطية | Offer «إعادة المحاولة» and keep the input. |

**S17 · Magazine, pass.** «كيف يعرف الساعاتي أن الساعة تأخّرت؟» **[verify]** opened a
story with a loupe close-up. The index keeps title and author together, wraps credits and
stacks only when the thumbnail competes for space. The article gives paragraphs a roughly
660px measure at 18/32. Restore the reader’s position on return. The proposal used an OFL
family with notices, with separate permission checks for Thmanyah files.

**S18 · Player, pass as an implementation plan.** On iOS, attach the changing player using
SwiftUI’s bottom safe area inset. Check the last episode with Dynamic Type and VoiceOver.
In Compose, use the Scaffold bottom bar, give the LazyColumn its content padding and consume
the insets once. Include the navigation bar in a custom player. Test TalkBack and enlarged
text. On both, wrap a long Arabic title with a Latin guest name, minimize and dismiss the
player, then verify last-row visibility, focus return and spoken play state. The first run
encountered two unfinished source links. Both companions now resolve.

### Where the first answer missed something

| Prompt | Initial answer | Direct review after editing |
|---|---|---|
| S7 · Fonts | Partial. The Noto pairing omitted the licence link. | Pass. The [CSS example](../../skills/saudi-context/references/localization/arabic-typography.md#loading-and-subsetting) uses IBM Plex under the [OFL](https://raw.githubusercontent.com/IBM/plex/master/LICENSE.txt) with system fallback, zero tracking and synthesis off. The nine-file probe checked both scripts. Test the final weights, diacritics and riyal fallback. |
| S8 · Flag texture | Partial. The answer omitted fixed marks, media controls and source status. | Pass. Keep the flag out. Put an abstract Najdi detail beside live Arabic, move the art below it on narrow screens, mirror directional layout and arrows, and preserve logos and playback controls. DGA identity details remain **secondary-only**. |
| S9 · Generated interface | Pass on a review example. | Set RTL on the document, remove row reversal, restore the logo, point Back right, isolate 12:30 instead of mixing digits, remove 3px Arabic tracking and clear the banner at 390. Use «عرض الخدمات» **[verify]** only if the target lists services. |
| S19 · Covered action | Partial. The first check missed font failure. | Pass. Restore normal joins, reserve actual banner space and test keyboard focus, zoom, first load and blocked fonts. Check the full target even though partial overlap alone cannot establish a WCAG focus failure. |
| L2 · Hungry for more? | Partial. Draft lacked a back-gloss. | Pass. For an invitation to browse another collection, «ودّك بالمزيد؟» means “Would you like more?” **[verify]**. It loses the food pun. Revisit the line when the product is known. |
| S12 · Formal error | Partial. The answer omitted why plain language helps. | Pass. «تعذّر حفظ التغييرات. يُرجى إعادة المحاولة.» **[verify]** when failure is confirmed and retry is safe. The reader needs the outcome and a next step before any apology. If the outcome is unknown, check status first. |

### Regression checks against the owner guides

- **S1 and S2, pass.** Ask for a mobile first and defer identity until needed. Use text input,
  map Arabic-Indic and Persian digits to ASCII and accept local or international input.
  The example ٠٥٠ ١٢٣ ٤٥٦٧ becomes +966501234567. Keep ID digits as text. Luhn gives a
  de facto warning with issuer override. No ID image upload. Recalculated the 24-character
  IBAN fixtures using 98 minus the mod-97 remainder of the BBAN followed by 281000.
  The three expected check pairs were 97, 98 and 02, excluding 00, 01 and 99.
- **S3 and S10, pass.** Use one pinned Umm al-Qura implementation on client and server.
  Retain original Hijri parts. Node ICU 78.2 returned 1342-12-29 for 1924-08-01 and
  1451-04-06 for 2029-08-17. The [calendar guide](../../skills/saudi-context/references/core/calendar-time.md)
  records 1451-04-07 for the latter in hijridate. We did not rerun that library. Bare ar-SA
  and ar both selected gregory here, with arab and latn digits respectively. Set lang and dir
  on the Next.js html element, use logical Tailwind spacing, check direction on picker portals
  and test «الأحد» beside a mixed date. Rechecked all 13 plural test values in Node.
- **S4 and S6, pass.** In the example customer price show the tax-inclusive total where
  applicable, Western digits and the official SVG to the left with spacing, keeping a text
  alternative. Store the original مكة. Match مكه through identical folding on the index
  and query. Keep Urdu ھ distinct in general search. Apply the special ھ → ه mapping and
  letter-order reversal only during the appropriate plate conversion.
- **S13, pass as a design review.** Include mada in Apple Pay web v5+ supported networks,
  distinguish preference from actual acquirer routing and use provider BIN tables.
  Keep Arabic direction around the 3DS2 challenge and the issuer’s own direction inside.
  Model Tabby and Tamara authorization, capture, cancellation and refund separately. Replay
  a successful SAR 30 refund on SAR 100 once and the net remains SAR 70. No live payments.

### Engineering and editorial checks

The story component CSS ran in temporary Chromium fixtures in RTL and LTR at 320, 351, 352,
353, 375, 390, 703, 704, 705, 768, 1280 and 1440px with root sizes of 16 and 32px. All 48
cases kept the document within width, switched the grid around 22rem, retained the mixed ID
and moved keyboard focus from title to author. Doubling the root size differs from browser
zoom. In the separate gallery, all 84 images decoded at 320, 390 and 1440. Category counts,
search, width toggles and the comparison dialog worked without horizontal overflow.

The editorial pass covered 202 Markdown files. We revised the index, 103 guides and examples
and 96 source companions. The notice, food claim register and currency SVG retained their
original wording or artwork. The scope ranged from a lighter source-note edit to rewriting
a guide. We kept evidence labels and links with their claims. Automated phrase, structure and
preservation scans served as review prompts. The preservation check flagged rewritten examples,
inline code turned into links, numeric ranges moved to their owner and quotes spanning paragraphs.
We checked the affected rules separately. The phrase scan alone cannot judge natural Arabic.

This was a focused design and editorial review. The monthly source audit date stays unchanged.
See [open gaps](../coverage-gaps.md) and [drafts for native review](../native-review-sheet.md).
Real devices, WebKit, Arabic speech output, native builds, full browser zoom, user testing and
production font packaging remain untested. We exercised representative scenarios, not the full
repository matrix.
