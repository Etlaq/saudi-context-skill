# Creative freedom in the Saudi Context design prompts

17 December 2026 · [23 skills and their exact revisions](../../skills/saudi-context/references/citations/localization/interface-design.md#design-skill-comparison) · [Revised guide](../../skills/saudi-context/references/localization/interface-design.md) · [Scenarios](../../docs/agent-scenarios.md)

## Where the old guidance got in the way

Two models given the same ceramics brief independently chose a close-up on warm stone, an
index below it and a line borrowed from a pottery wheel. One even specified the guide’s
illustrative 8, 16 and 32px gaps. Both understood the assignment. Both also borrowed the
same scaffolding. The guide gave them a ready-made layout before they had considered what
might be interesting to do with the photographs and recordings.

A second source of repetition came from other routes. The marketing guide prescribed a store
funnel. The writing guide pointed back to that order. The grocery example reinforced it.
Another guide expected every screen to have a title, explanation and action. Editing only the
art direction page would have left those instructions in place.

The revised prompt asks what the visitor can do with the material, what needs to survive the
next interaction and which decisions the user already made. It leaves the visual choices open.
A rectangular grid, a loud palette or an ordinary button can all be right. The task determines
how much invention helps.

## Which skills were recent?

We treated 18 October through 17 December 2026 as the review window. We inspected 35 candidate
instructions and their file histories, keeping 23 skills from 18 repositories. The
[comparison](../../skills/saudi-context/references/citations/localization/interface-design.md#design-skill-comparison)
links each file at a relevant revision and the commit that changed it. Dates are Git committer
dates. A new skill qualified if its initial instructions were substantive. A later maintenance
edit did not erase an earlier qualifying change in the window.

Searches and public repository activity helped find candidates. We then checked individual
paths and diffs. Shallow history initially made some old files appear new. We fetched the
missing history for those repositories, checked the actual edits and dropped false positives.
For example, Stitch’s [November link repair](https://github.com/google-labs-code/stitch-skills/commit/aa85a7f70e1722f35b44a4ead8404581f47aaf72)
did not qualify its taste guide. Its generate-design skill had a separate change about
checking persistence. Anthropic’s [frontend-design](https://github.com/anthropics/skills/commit/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f)
was checked separately at discovery. Its September edit fell outside the window.

| Excluded from the 35 | Reason |
|---|---|
| Stitch enhance-prompt, ehmo Android and iOS | The instruction edits predated the window. |
| Stitch taste-design, Mobile App UI Design, Refactoring UI, Vercel React Native | Link, promotion, description or reference filename changes. |
| LottieFiles Motion Design, plugin87 Critique, Refero Design, Expo Native UI, Figma design-to-code | Export handoff, tooling, collection limits, CLI or session changes. We found no relevant new design method in those edits. |

We read third-party instructions as research material. No external skill was installed or run.
The selection favors public repositories with visible activity. It does not rank design quality,
validate the authors’ rules or establish Arabic reader preferences.

## Choices that survived comparison

| Tension | Decision in this skill | Where it shows up |
|---|---|---|
| A recognizable house style versus a commissioned one | Honor an explicit style. When open, let the subject influence what the visitor can do. Keep photographed examples available on demand. | [Art direction](../../skills/saudi-context/references/localization/interface-design.md) |
| A site to study versus a design to implement | For inspiration, borrow a decision. For an implementation target, check the result at matching sizes with authorized assets. | [Reference use](../../skills/saudi-context/references/localization/interface-design.md#derive-a-direction-from-references) |
| Motion on every page versus stripping every effect | Give the sequence a purpose. Reverse it midway. Disable it and check the final state. | [Motion and interruption](../../skills/saudi-context/references/localization/responsive-layout.md#motion-and-interruption) |
| Comprehensive specification versus a fixed screen list | Hold the outcome, permissions and recovery behavior steady. Let designers choose how many views the task needs. | [Product brief](../../skills/saudi-context/references/examples/product-brief.md#sample-build-prompt) |
| Specific language versus invented precision | Keep a supported condition with the claim. Cut dates, discounts, guarantees or notifications the business never supplied. | [Delivery rewrite](../../skills/saudi-context/references/language/arabic-slop.md#delivery-service-copy-before-and-after-editing) |
| A warm voice versus a transaction the user can trust | Let a campaign sound like its speaker. Reserve confirmation for the event that actually happened. | [Campaign and UI lines](../../skills/saudi-context/references/language/copywriting-formulas.md) |

## Prompt examples

These are alternative ways of specifying work. The examples leave the model room to choose the form.

**An open commission**

> A studio in Al Ahsa has close-ups of its ceramics and a short recording from each maker.
> Build an Arabic page where someone can look closely, listen and compare pieces on a phone.
> The collection is for viewing only.

**Two directions for the same material**

> A visitor remembers a poet’s voice but has forgotten the name. Show two ways to find the
> recording using clips, titles and credits. Let me try the first interaction in each.
> Keep the recording playing when I return to the results.

**A precise repair**

> Keep our existing booking screen. Sometimes we lose the reply after a request reaches
> the server. Fix the Arabic confirmation action so I can find out what happened without
> accidentally booking twice.

**A requested aesthetic**

> صمّم لمكتبة صغيرة في الخبر واجهة عربية بطابع صاخب مستوحى من إعلانات التسعينات.
> عندي عناوين الكتب ومقتطفات منها فقط، ولا يوجد متجر. اقترح فكرتين مختلفتين تساعدان الزائر على اختيار ما يقرأ على الجوال.

## What the exercises showed

We ran four rounds of four short, read-only AGY CLI responses in plan mode. Each received
the current art direction text for that round and one of three recurring briefs in English. The ceramics prompt also
received landing page and format guidance. The booking prompt received state and UI copy
guidance. Gemini 4 Neon High covered three prompts. Hydrogen High independently covered
ceramics. We requested at most 195 words. The rounds used the starting text, a first
rewrite and two subsequent versions without the fixed opening table. The fourth round kept the same English prompts.
These were text exercises with supplied excerpts. A separate subagent followed the router for
the bookstore. All Arabic drafts below await native review **[verify]**.

**S20 · Ceramics.** Both initial answers avoided commerce. One introduced filters for firing,
glaze, clay and dimensions. The first rewrite still produced a wheel divider or incised line
and assumptions about available metadata. Round three, after removing the opening table, numeric gap example and recurring divider, still suggested a maker credit or local clay. In round four both proposals kept comparison tied to close-ups and audio. One proposed «طين الأحساء، وصوت من شكّله». Both kept comparison accessible on mobile.
Both still imagined neutral backgrounds, pinned comparison and maker labels. The brief does
not guarantee published names. Use an image and a local piece label if attribution is absent,
and never infer clay origin from studio location. A safer opening is «خزف من استوديو في الأحساء».
**Partial** on strict data grounding. The convergence on neutral grounds also limits any claim
of improved visual variety.

A further direction a designer could try is listening first. Select a recording and let the
matching close-up fill the view. Pin the crop you want to compare, then move to another piece.
The selected pair can alternate in the same space on a phone. Avoid claims about physical
scale when photographs lack a common scale. This is a reviewer proposal, outside the AGY test.

**S21 · Poetry, pass as a proposal.** The initial answer offered a player and an index,
but assumed full recordings were available. Round three paired listening with a title index. Round four offered listening one clip at a
time with «الصوت التالي» and a shortlist, or comparing clips from a title list with
«ثبّت للمقارنة». The two interactions lead to different ways of recognizing a voice. Both
preserved playback and place on return.

**S22 · Confirmation, partial.** The original and revised answers kept the fix
local. Rounds three and four assumed a dropped connection. The final answer used «جارٍ تأكيد الحجز» while submitting and «التحقق من حالة الحجز»
to check the original request after a lost response. It retained input, blocked duplicates and
waited for confirmation. If the cause is unknown,
«لم يصل تأكيد الحجز بعد» is more precise.

**S23 · Khobar bookshop, pass as a proposal.** A separate Codex subagent used the Arabic brief with a 180-word limit.
One direction used halftone color, yellow bursts and a concealed book title that a reader
could reveal with «اكشف العنوان». Another borrowed the look of newspaper classifieds and
allowed a reader to hold one excerpt while swapping the other. Both kept reading text legible
in the proposal and avoided a store. The reviewer found an instruction to start with the
offer. We scoped that advice to advertising in writing and transcreation. The original exercise ended there. See the [later AGY audit](agy-review-2026-12-17.md) for a fresh response after the edit.

**B8 · Manual walkthrough, pass on paper.** The [booking example](../../skills/saudi-context/references/examples/product-brief.md)
keeps Riyadh and the customer task fixed. Fulfilment, immediate versus provider acceptance,
payment timing, seller of record and access to customer data remain questions. Benchmark Saudi
services first and state the evidence gap. Check repair and platform fees separately, including
deemed-supplier applicability. Keep checkout conditional. We traced empty availability, loading,
denied location permission, validation, outage, lost slot, lost reply and confirmed booking
through the example. These can share a view. No live provider test was performed.

**L2 and S12 · Manual walkthrough, draft wording only.** For a food brand, «ودّك بالمزيد؟» means “Would you like
more?” and drops the hunger pun. For a confirmed save failure, «تعذّر حفظ التغييرات. يُرجى
إعادة المحاولة.» gives a safe next action if retry is supported. The reader needs to know
whether the edit was saved. Ceremonial wording would delay that answer.

### Follow-up on missing information

We repeated S20 twice and S22 once after clarifying attribution and unknown failure causes, bringing the AGY total to 19 responses. S21 was not repeated in this round. **S20 passed as a proposal on recheck.** Both models used
neutral piece labels in place of unconfirmed names. One explicitly kept names and transcripts
conditional. The opener «أستوديو خزف في الأحساء» established the studio location without
claiming local clay. Both still chose neutral surfaces. They illustrated labels with Arabic-Indic
digits. In a full build, apply the actual product’s numeral setting. **S22 passed as a proposal on recheck.**
The answer described the missing confirmation, kept the original request available for status
checks and avoided diagnosing a connection problem.

The comparison checks specific behaviors. There was no blind rating or controlled test of
visual originality. We also checked every guide route, source pairing, length limit and local
Markdown link. The skill validator and 48 responsive CSS fixtures passed. Text scans flagged
the measurements and URLs moved to the source companion, the removed word counts and the
old promotional examples. Comparing URLs across the whole skill confirmed that all prior
source URLs remain in the text. We did not test their live availability.

The [native review sheet](../native-review-sheet.md) records the pending Arabic review.
These tests cannot tell us which finished design readers would prefer. See [coverage gaps](../coverage-gaps.md).
