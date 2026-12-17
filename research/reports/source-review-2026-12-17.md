# Source review · 17 December 2026

[Guide-by-guide results](source-review-2026-12-17.csv) · [URL access log](source-access-2026-12-17.csv) · [Unresolved questions](../coverage-gaps.md)

The review covered 103 guides and examples, including the 96 guides with source companions.
We sampled a claim or recommendation per guide. The date in the skill index records this review.
Dates attached to individual claims still describe their own evidence. A screen of a source
collection cannot renew every legal, health or commercial claim in it.

## Decisions that changed or preserved the guidance

- The [Quran MCP quick start](https://github.com/quran/quran-mcp#as-a-remote-mcp-server-recommended)
  now gives `https://quran.ai/mcp`. Updated both guides. No live server connection was tested.
- The [Aramco price table](https://www.aramco.com/en/what-we-do/energy-products/retail-fuels)
  gave SAR 3.89 per litre for grade 98 in December. The previous SAR 5.09 example was dated
  November. The reviewer called this a conflict. We treated it as a new month.
- Retained nine programmes in the [Vision guide](../../skills/saudi-context/references/business/vision-2030.md).
  The [2025 report](https://www.vision2030.gov.sa/media/ecdjfopq/vision2030_annual_report_2025_en.pdf#page=147)
  shows nine on printed pages 292–293. PDF sheet 5 explains the two completed programmes.
  An older list would have inflated the count.
- The [Apple network table](https://developer.apple.com/tutorials/data/documentation/applepayontheweb/supported-networks.json)
  confirms the version for mada. Keep the separate source and inference for preference order.
- The old district cooling file returned HTTP 404. The [SERA compliance guidelines](https://sera.gov.sa/-/media/3ea323a9ccd64c0b80f3ee1852305f39.ashx)
  refer to the code. Obtain the current full instrument before applying it to a project.

## What the two CSVs measure

The access log covers the snapshot at the start of this pass. We extracted explicit public
HTTP and HTTPS links from the guides, their companions, direct guide links in examples and
the food delivery evidence register. We removed fragments, shared downloads between guides
and used raw file URLs for GitHub blob links. Follow-up sources appear in the guide review
and citation notes. Seven URLs containing parentheses were corrected and fetched again.
None of those seven was in the passage sample.

Of 1,562 distinct requests, 1,269 completed with HTTP 200 and a successful curl exit.
1,252 yielded some text. A zero HTTP status means no HTTP response code was recorded.
A failure here can reflect the reader or network. A successful response can still be a
login page, navigation text or outdated document. The first pass used a 12 MiB transfer
limit and the first 90 PDF pages. We fetched the Vision report separately in full.

For 23 read-only AGY batches we supplied the guide texts, their available source notes
and up to five short passages per guide. We ranked passages by uncommon terms shared with
the guide. This yielded 471 passages from 392 URLs. We checked all 103 returned guide IDs.
Gemini 4 Hydrogen Medium labelled 25 observations supported, 60 partial, 16 gaps and two
conflicts. Those labels are the initial screening signals. A model can match a figure
without noticing a different jurisdiction, scope or date.

The disposition column separates the 79 first-pass comparisons from 15 targeted follow-ups,
four checks against browser or font evidence, two updated setup references and one refreshed price example, one retained programme
count and one private method. The product-research specification was unavailable. We exercised
the public booking example instead. Some examples inherit a large number of candidate links
from the guides they use. The URL count measures that pool, never the number of claims proved.
The review reference column points to a candidate source or the additional check. A screened
entry retains the original guide’s qualifications. Use the [source rules](../../skills/saudi-context/references/core/sources.md)
for any consequential decision and check the primary text in force at the time.
