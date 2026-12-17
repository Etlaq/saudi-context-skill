# AGY review of the Saudi Context edits

17 December 2026 · [Coverage by file](agy-review-2026-12-17.csv) · [Website study](arabic-web-design-2026-12-17.md) · [Design skill comparison](design-skill-comparison-2026-12-17.md)

The clearest failure was easy to reproduce. A story with a picture looked right, but deleting
the picture forced the entire headline into the space set aside for it. The old test always
included a picture. The new check removes it and measures the space available to the text.

The wording tests exposed a similar blind spot. A proposal warned against inventing the origin
of the clay while its Arabic headline did exactly that. Read the customer’s words separately
from the design rationale. A good explanation can sit next to a misleading line.

## What AGY saw

We took a snapshot of 208 edited files before this review. The 23 primary batches received
201 diffs against `fad0dd4` with two context lines and seven new files in full. We asked AGY
CLI to work only from the supplied text, compare old and new meanings, locate the problem
and propose a minimal correction. We checked the returned file IDs against each assignment.
Timeouts and incomplete ID lists triggered retries. An ID establishes coverage of the request.
It cannot prove that a model understood every line.

Six more batches read across the Arabic copy, direction and type, field rules, transaction
states, design scope and gallery. The gallery reviewer saw the HTML and CSV with screenshot
bytes omitted. Five batches then examined the first 53 revised files and the gallery changes.
Four more checked the three unchanged skill files and subsequent fixes, including the changelog.
The file inventory covers the work that preceded this report. It excludes these two audit
artifacts, unrelated untracked files and the standalone gallery in Downloads.

In the CSV, `hydrogenmed`, `hydrogen` and `neon` identify Gemini 4 Hydrogen Medium, Hydrogen
High and Neon High respectively for the primary batch. The additional batches column records
cross-reads and follow-ups. The two SHA-256 values identify the snapshot and the resulting
file. Of the 208 files, 54 changed during the review. We retained the currency artwork, notice
and food claim register as supplied. The audit kept the monthly source review date unchanged.

## Findings and checks

| Finding | Decision and evidence |
|---|---|
| The text-only story occupied 80px of a 352px row. | Let its only text block span the grid. The [example](../../skills/saudi-context/references/localization/responsive-layout.md) also removes the baseline gap under images. Chromium passed 144 combinations of image, picture or no media, two directions, 16 and 32px roots and 12 widths from 320 to 1440px. We checked tab order in each. |
| An inherited Arabic language tag caused a family declaration on every descendant. | Set the base family at language boundaries. In a layered CSS fixture a nested title kept its display family, Arabic tracking computed to normal and the English run kept 3px tracking. See [typography](../../skills/saudi-context/references/localization/arabic-typography.md). |
| The riyal sign could land on the wrong side of a price. | In both directions a stand-in SVG box stayed to the left of the number inside a nonwrapping LTR isolate. Range positions confirmed the order of all four characters in `-15%`. The [guide](../../skills/saudi-context/references/localization/arabic-ui.md) also covers exposing the currency name once. Speech output remains untested. |
| A subscription example suggested retrying a payment without establishing the result. | The [copy example](../../skills/saudi-context/references/language/transcreation.md) now retries loading delivery dates. Payment and booking examples keep the request available for status checks. The grocery example puts delivery limits beside the claim in both languages. |
| The Yaqoot desktop selection mixed weights and colors. | Used the same highlighted phrase at both sizes. Matched all 84 measurement rows against saved browser records and their notes against the [site list](../../skills/saudi-context/references/citations/localization/interface-design.md). Flagged the AlHudood label below the phone crop. |
| Ambiguous internal font names looked like transcription errors. | Kept the actual strings for Yaqoot and Newart in the CSV. Readable family names appear in the gallery. Rechecked nine font files for U+20C1 and all 23 cited skill paths and revision dates in 18 repositories. |
| Gallery categories were difficult to search and the dialog opened on an external link. | Added Arabic search normalization, visible filter names, stronger control borders and focus on Close. Tested all 84 image decodes, filters, width changes and dialog at 320, 390 and 1440px. At 390px, seven search cases passed and Escape returned focus to the opener. |

The field review compared eight owner guides, including the different letter folds for
search and plates, rejection before cleanup, digit normalization and the Hijri conversion
contract. We found no conflict requiring an edit. This was a document comparison.

### Suggestions we checked and declined

- Keep the doubled PDF name in the [S35 record](../../skills/saudi-context/evidence/food-delivery-claims.md).
  The existing URL returned a 130-page PDF. The suggested shorter URL returned HTTP 404 and a one-pixel PNG.
- Keep the [comparison link](../../skills/saudi-context/references/citations/localization/interface-design.md#design-skill-comparison)
  in the citation directory. That is where the heading lives.
- Keep the TextView line-height advice tied to [Android’s own guidance](https://developer.android.com/about/versions/14/features).
  A blanket unit change across native toolkits would lose that context.

## Fresh exercises after editing

We supplied the skill index, the complete guides named in each [scenario](../../docs/agent-scenarios.md)
and the brief alone, without its grading criteria. Gemini 4 Hydrogen Medium produced seven
initial answers, four second attempts and three third attempts. Two more independent reads
compared the last S20 and B8 drafts with the original briefs. These 16 answers are separate
from the 19 earlier design exercises. Supplying the guides tests their use after selection.
It does not test whether an agent would discover them unaided. The last small clarification
on future features and general invoicing scope received a diff review only.

| Scenario | Outcome |
|---|---|
| S4 · Prices | Pass on the requested UI. Isolated the approved SVG with the amount, used Western digits by default and kept the consumer total VAT-inclusive. |
| S7 · Fonts | Partial. The first answer named a licence without linking it. After the change, the response linked IBM’s terms and used real weights and fallback checks. It still left the Latin file coverage implicit. Check the actual subset before shipping. |
| S20 · Ceramics | Partial. Two attempts attributed the clay to Al Ahsa. The third removed that claim but guessed what the maker discussed. Independent review caught the remaining assumption. A proposed comparison of two pieces is a valid design choice. The contents of an unheard recording are unknown. |
| S21 · Poetry | Pass as a proposal on the third attempt. Early attempts introduced an era filter or a full performance. The last offered immediate listening and a title index with previews. Both restored place and playback using the available clips. |
| S22 · Lost booking reply | Pass as a plan. Preserved input, kept the change local, checked the original request and delayed retry until safe. No live integration was tested. |
| S23 · Khobar bookshop | Pass as a proposal. One concept reveals the title after reading an excerpt. The other expands a headline in a loud newspaper grid. Both worked with text alone and avoided a store. |
| B8 · Maintenance app | Partial. The last proposal separated the repair and platform fee, raised deemed supply, kept payment conditional and reopened the language decision. It still assumed a consumer buyer. The second reader identified property managers as a possible audience. Confirm the customer before specifying access or billing. |

For S20, try «من أستوديو في الأحساء» followed by «قارن بين قطعتين واستمع إلى صوت صانع كلٍّ منهما» **[verify]**.
That gives the studio a location and the visitor something to do. The recording can speak for itself.

See the [native review sheet](../native-review-sheet.md) and [coverage gaps](../coverage-gaps.md).
The tests cover text proposals and Chromium fixtures. Saudi editorial approval, real devices,
screen readers, full browser zoom, live provider behavior and a blind comparison with readers remain open.

