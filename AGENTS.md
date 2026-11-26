# Working on Saudi Context

Work in this project's normal local environment from the repository root.

## Where to edit

- Edit shared guidance in `skills/saudi-context/references/`. Keep each rule in one guide and link other guides to it. Update its companion under `skills/saudi-context/references/citations/` and preserve the evidence label. [Source conventions](skills/saudi-context/references/core/sources.md)
- Route new guides from the [skill index](skills/saudi-context/SKILL.md).

## Checks

Review changes manually against these checks before finishing:

- **Router completeness**: Every `.md` file under `skills/saudi-context/references/` (except `skills/saudi-context/references/citations/`) is linked from [SKILL.md](skills/saudi-context/SKILL.md).
- **File size cap**: Every `.md` file in `skills/saudi-context/SKILL.md` and `skills/saudi-context/references/` (excluding `citations/`) must be at most 150 lines (`wc -l <= 150`) and 12,000 characters (`wc -m <= 12000`). Split larger topics into focused sub-guides with their own `citations/` companions.
- **Citation pairing**: Every `.md` file under `skills/saudi-context/references/` (except `citations/` and `examples/`) contains a relative Markdown link to its companion at `skills/saudi-context/references/citations/<relative-path>`.
- **No orphan citations**: Every `.md` file under `skills/saudi-context/references/citations/` has a matching guide at `skills/saudi-context/references/<relative-path>`.
- **Valid local Markdown links**: Every relative file link across Markdown files in the repository resolves to an existing path, with no links to removed `scripts/`, `tests/`, or `plugins/` paths. Backticked guide paths inside `skills/saudi-context/` must use the skill-root `references/...` prefix.
- **Field and normalization consistency**: Keep validation, normalization, search, license-plate, and Hijri rules consistent across their owner guides: [forms and fields](skills/saudi-context/references/localization/forms-and-fields.md), [forms validation and UX](skills/saudi-context/references/localization/forms-validation-and-ux.md), [identity](skills/saudi-context/references/localization/fields/identity.md), [contact and address](skills/saudi-context/references/localization/fields/contact-and-address.md), [business and money](skills/saudi-context/references/localization/fields/business-and-money.md), [search and discovery](skills/saudi-context/references/localization/search-and-discovery.md), [license plates](skills/saudi-context/references/localization/license-plates.md), and [calendar time](skills/saudi-context/references/core/calendar-time.md).
- **Behavioral scenarios**: For guidance changes, exercise the relevant [agent scenarios](docs/agent-scenarios.md) and record results in `research/reports/`.
- **Changelog**: Read the [changelog](CHANGELOG.md) before editing and add one entry at the top when finished.

## Monthly source review

Check each reference against its sources. Record unresolved claims in the [coverage gaps](research/coverage-gaps.md) and Arabic wording awaiting native review in the [review sheet](research/native-review-sheet.md). Update the review date in [SKILL.md](skills/saudi-context/SKILL.md) after completing the review.
