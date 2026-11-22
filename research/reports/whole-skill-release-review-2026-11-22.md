# Whole-skill release review

Reviewed the working tree against `f20d2a9` on 22 November 2026. The review covers skill discovery, all 56 guide and citation pairs, six examples, maintainer prompts, the field validators and the PDF export. Checks on source currency focused on claims that showed a conflict or a dated dependency. The [editorial review](skill-editorial-audit-2026-11-22.md) and [architecture portal audit](saudi-architecture-guidelines-2026-11-22.md) contain the earlier evidence.

| Finding | Resolution |
|---|---|
| Five architecture links in the shipped guide used reconstructed Arabic paths. One HTML profile was labelled as a PDF. A list of materials included details without a matching profile citation. | Reconciled all 19 rows to the audited HTTPS profile URLs, English PDF cover names and individual profile descriptions. Added a direct route for regional art direction and an Al Wajh scenario. |
| The cloud guide said Saudi Arabia East was absent from Microsoft’s region list. The launch and privacy guides repeated time-sensitive provider status. | The provider guide now records Dammam, the programmatic name and Microsoft’s preview status. Model availability remains unverified. Launch and privacy guidance refer readers to the owner. [Microsoft region directory and status legend](https://learn.microsoft.com/en-us/azure/reliability/regions-list) |
| The launch guide described the normal promotional sending window as quiet hours and referred readers to the operations guide. It also treated phone OTP as the universal login choice despite the guide’s own identity-assurance rule. | Routed launch decisions to the channel, invoicing and payment guides and kept login dependent on the service. |
| Both IBAN validators accepted Unicode long s as the first letter of a Saudi IBAN because Unicode uppercasing converted it to ASCII S. | Added a check on the normalized input before accepting the checksum. Regression tests cover the lookalike and valid lowercase ASCII input in both runtimes. |
| The PDF formatter processed evidence-label markup in successive substitutions and could nest one label inside another. | Styled evidence terms in a single substitution and rendered the full review copy. |
| Several checks depended on manually inspecting the current working tree. | Added an offline maintenance check for guide routes, citation pairs and local file links. The README documents how to run it. |

## Verification

- The installed skill passed the official Agent Skills reference validator under the documented directory name, `saudi-context`.
- Python passed 203 built-in checks with the optional calendar dependency installed. Node passed 204. The parity runner matched 4,104 field results. The calendar comparison reproduced the documented 758 differences in 1,931 sampled dates across the two converter tables.
- The PDF builder located all 120 chapters. Reviewed the rendered HTML for nested evidence labels.
- Checked the 19 shipped profile URLs and English names against the architecture inventories. Checked local routes and citation pairs and the column counts of Markdown tables in the shipped references.
- An independent read-only forward test covered an Al Wajh hotel brief, a Nafath prototype redirect and a Hijri birthday shared across two runtimes. The answers identified the local Tabuk Coast exception, described the redirect accurately and recommended one canonical calendar conversion. The earlier report records three additional scenarios.

## Scope of the release decision

This is a technical and editorial review. The [source audit](codex-review-sources-2026-11-22.md) records unresolved evidence, and the [Arabic review sheet](../native-review-sheet.md) tracks wording that needs a Saudi reviewer. The monthly source-review date was preserved. The repository includes pre-existing research drafts and reports alongside the shipped changes. Publishing the working tree requires an intentional file selection and a commit.
