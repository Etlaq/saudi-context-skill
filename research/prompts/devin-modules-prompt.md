# New module brief, 26 October 2026

Historical brief. For a new run, set the review date, scope and output paths first.

You are extending the saudi-context agent skill in this repository. Read AGENTS.md, skills/saudi-context/SKILL.md, skills/saudi-context/references/core/sources.md (claim labels), research/coverage-gaps.md ("Topics not yet covered") and one existing reference such as skills/saudi-context/references/sectors/media.md for the file skeleton (Defaults / Decision guide / Core knowledge / Check before delivering / Sources).

## Build two things, researching official and primary sources on the web
1. **skills/saudi-context/references/language/speech-technology.md**: Saudi-dialect speech-to-text and text-to-speech for content and product work. Vendors and models with Saudi/Gulf Arabic support (global and Saudi, e.g. HUMAIN, Lahajati-type vendors if they exist, Azure/Google/AWS/ElevenLabs Arabic voices), what to test (dialect accuracy, code-switching, numbers and dates, diacritics), voice-over casting vs synthetic voice, consent and voice-cloning rules, subtitles (SRT/VTT RTL issues). Check what skills/saudi-context/references/business/content-production.md already says and point to it rather than duplicate. Label every vendor claim (secondary-only for vendor pages); no rankings you can't source.
2. **skills/saudi-context/references/business/energy-utilities.md**: electricity and water for businesses: SEC commercial/industrial tariffs and how they are set (regulator: the Water and Electricity Regulatory Authority, WERA, formerly ECRA; verify the current name), connection and billing, small-scale solar PV rooftop rules (net-billing), water (NWC) commercial tariffs, district cooling if relevant. Figures as **verify** with as-of dates; anything not found on an official page stays **unverified**.

## Rules
- No invented facts, vendors, APIs, codes or URLs. Every row and claim needs a source you actually fetched; otherwise leave it out or label it **unverified**.
- Plain style: no em dashes in prose, light bold, no marketing words.
- For a new run, check whether each guide already exists. If it does, report proposed corrections under the current assignment instead of replacing the guide. For the original assignment, create the two guides and the report named below. Do NOT edit skills/saudi-context/SKILL.md, README.md, CHANGELOG.md, research/coverage-gaps.md or any existing file under skills/saudi-context/references/ (the maintainer handles those edits separately). If an existing file needs a pointer, list it in your final report.
- Relative links must resolve. Don't commit or push.

Finish by writing research/reports/new-modules-2026-10-26.md: what you built, sources, what you couldn't confirm, and suggested pointers/router rows for existing files.
