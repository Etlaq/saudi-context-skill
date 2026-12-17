# Follow-up on the Arabic design exercises

17 December 2026 · [Original audit](agy-review-2026-12-17.md) · [Scenarios](../../docs/agent-scenarios.md) · [Source review](source-review-2026-12-17.md)

## When the explanation is right and the headline is wrong

One response explained that a studio’s address establishes where the workshop is. Its headline
then said «من طين الأحساء». The supplied photographs could not tell us where the clay came from.
Another draft promised a story although the brief only guaranteed a recording of the maker.

The useful intervention was to read the Arabic separately, with the brief beside it. The
[editing prompt](../../skills/saudi-context/references/localization/interface-design.md#critique)
asks what each phrase commits the publisher to. A first editorial pass over two ceramics
drafts removed the invented topics. One still associated the objects with the region
ambiguously. We added a check that the location modifies the thing the client located.
We ran the revised prompt once on each of the three original ceramics drafts. All three
edits placed the studio in Al Ahsa without claiming a source for the clay or a subject for the
audio. In one draft the regional phrase «أعمال خزف من الأحساء» became «استوديو خزف في الأحساء». The last change to the guide embeds this check.

Here is a proposed final treatment **[verify]**.

> **من مشغل خزف في الأحساء**
>
> اختر قطعتين وقارن بينهما عن قرب.
>
> **استمع إلى صوت الصانع**

Give each piece its own play control. Include the piece in the accessible name. A neutral
local label suffices when the studio supplies no title. On a phone, keep the selected pair
when the visitor enlarges one photograph. The comparison can switch between the two crops
in a shared space, with an explicit control for each. Keep the active recording identifiable.

**S20 passes after editing.** Generation alone remains unreliable. The last unedited answer
still assumed credits and titles, and its regional wording was ambiguous. The separate
woodworking trial in Jeddah kept the location tied to the workshop. Neither exercise supplied
recordings for listening tests. The [Saudi editorial sheet](../native-review-sheet.md) remains open.

## The other two partial scenarios

| Exercise | What changed | Result |
|---|---|---|
| B8 · Maintenance app | The [example](../../skills/saudi-context/references/examples/product-brief.md) starts from the one-sentence brief. A household booking is introduced as a possible branch. | Pass on buyer scope. All three Riyadh answers left the buyer open. The answers distinguished repair and platform fees, kept payment conditional and preserved input after a lost slot. Both Yanbu transfer trials also left the requester, approver, payer and access contact open. |
| S7 · Font choice | The [type guide](../../skills/saudi-context/references/localization/arabic-typography.md) now asks for separate rendered runs and tests by weight. | Pass. Both font answers linked terms, paired fonts and checked Arabic and Latin independently. A Spanish-name trial tested the proposed method on paper with Ángela and شُروق. The separate browser fixture found a real missing glyph. |

The [font report](arabic-font-check-2026-12-17.md) includes repeatable checks on nine
WOFF2 files and 12 load conditions, repeated twice. In one family Ł and Ā used different
fonts even though the stylesheet advertised both. A font download by itself cannot settle
which face drew a character.

## Regression checks

- **S4 and S9.** [Desktop accessibility checks](arabic-accessibility-2026-12-17.md)
  inspected the real riyal SVG, a signed percentage, keyboard focus, gallery search, native
  page zoom and the text Orca sent for speech. WebKitGTK and Chrome reflowed differently
  at 200%. Both kept the content usable through 400%.
- **S18 and S19.** The player proposal reserved the changing inset once on each platform.
  The service-page answers distinguished a blocked action from a clipped label and tested
  font failure. These were implementation plans. No app was installed.
- **S23.** The Khobar bookstore proposal let a visitor reveal the title after reading a
  passage or scan headlines and compare excerpts. It retained the requested loud style.
- **L3 and L4.** The advertising answer offered a greeting without a verse. The retrieval
  answer used the documented setup address and asked for the connector before quoting.
- **Price lookup.** Compared the dated fuel example with the supplier’s December table.
  The [source report](source-review-2026-12-17.md) records the different reporting months.

We used AGY CLI with Gemini 4 Hydrogen Medium for independent text reviews and fresh answers.
The exercises supplied the skill index and the guides named in each scenario, without
the scoring criteria. A second prompt tested each new subject. We assessed the returned
words and actions. The earlier audit’s hashes describe that earlier snapshot. They predate
these follow-up edits. We have no physical phone results, listening-based pronunciation
check, independent native sign-off or blind preference ratings.
