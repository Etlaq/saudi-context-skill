# Saudi context skill editorial and specification audit

Reviewed 22 November 2026 against commit `f20d2a9` and the working tree, which already contained regional research and edits. The review covered the installed skill, reference navigation, reusable prompts, maintainer instructions, field validators and PDF reading order. Earlier research reports retain their dates and findings.

## Findings and changes

| Finding | Change |
|---|---|
| The router gave some examples and field guides as abbreviated names. Topic guides gave their citation paths as inline code. | Linked all 56 topic guides and six worked examples directly from the router. Each topic guide now links to its companion evidence file. Kept default 7 in place because other guides cite its number. |
| The translation workflow applied release steps to a one-line draft. A missing voice guide could trigger a question even when the audience and channel were clear. | Gave a first draft and a software release separate instructions. The approval, native-review and regulated-copy requirements still apply to the relevant deliverables. |
| The product research guide asked readers to keep “unknowns as gates” without showing how that changed a prompt. | Used payment timing to illustrate how an open decision changes the checkout requirement. |
| Four research prompts pointed to a README section that no longer exists. Older briefs supplied a fixed “today,” stale assignments or whole directories to stage. | Pointed maintainers to the Maintenance section, marked historical cutoffs and narrowed staging to the handoff's own changes. The repeatable currency review records the date, baseline, scope and gaps. |
| The README omitted the optional Python calendar dependency and described all checks as shape checks. | Distinguished input and checksum validation from issuer verification and documented when Python needs `hijridate`. |
| The review PDF's chapter manifest omitted newer guides and the citation tree. Its date parser also missed the maintenance comment. | Restored the missing chapters, grouped citations by topic and checked the resulting PDF. |

The metadata describes Saudi-specific tasks an agent can recognise before loading the skill. The installed directory name matches the frontmatter name. The entry point carries the shared rules and sends the reader directly to subject-specific material. These checks follow the [Agent Skills specification](https://agentskills.io/specification) and [authoring guidance](https://agentskills.io/skill-creation/best-practices).

## Checks

- The official `skills-ref validate` command passed with the documented install directory name, `saudi-context`. The skill-creator frontmatter validator also passed.
- Checked relative Markdown file links across the repository and literal skill-root Markdown paths in the shipped guides. Every topic guide, worked example and companion citation file was reachable.
- An independent agent adapted “Hungry for more?” for a Saudi grocery app, gave an English back-gloss and flagged the line for native review. On a sign-up screen it reserved “Identity verified” for an actual identity check. For a bilingual tutoring brief it preserved the parent-to-tutor request model, distinguished request submission from acceptance, and left payment, student profiles and course delivery conditional. These were three targeted checks, including L2 and B9 from the scenario suite.
- Python passed 198 checks in the default environment and skipped three optional calendar checks. With `hijridate` 2.6.0 installed in a temporary local environment, all 201 passed. Node passed 202. The parity script matched all 4,104 non-calendar comparisons. Its calendar sample reproduced 758 differences in 1,931 dates between ICU 78.2 and the Python table.
- Built the review PDF using Pandoc and Chromium. The builder located all 120 chapters in the 254-page output. Checked the extracted contents and cover text.
- Reviewed prose flags in context. Markdown tables, file paths and changes from code spans to links affect automated readability and preservation scores. Checked link targets and retained the distinction between illustrative Arabic, approved copy and verified facts.

## Limits

The behavioural checks used explicit skill invocation. They do not measure automatic selection or native Saudi preference. The historical reports, source quotations and Arabic examples were treated as evidence. This audit did not independently establish the currency of every Saudi claim or clear outstanding native-review flags. The [province source audit](codex-review-sources-2026-11-22.md) records the limits of the underlying evidence. The monthly review date still refers to the last full source review.
