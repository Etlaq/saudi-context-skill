You are extending the saudi-context agent skill in this repository. Today is 26 Oct 2026. Read README.md ("Conventions"), SKILL.md, references/core/sources.md (claim labels), research/coverage-gaps.md ("Topics not yet covered") and one existing reference such as references/sectors/media.md for the file skeleton (Defaults / Decision guide / Core knowledge / Check before delivering / Sources).

## Build three things, researching official and primary sources on the web
1. **references/language/speech-technology.md**: Saudi-dialect speech-to-text and text-to-speech for content and product work. Vendors and models with Saudi/Gulf Arabic support (global and Saudi, e.g. HUMAIN, Lahajati-type vendors if they exist, Azure/Google/AWS/ElevenLabs Arabic voices), what to test (dialect accuracy, code-switching, numbers and dates, diacritics), voice-over casting vs synthetic voice, consent and voice-cloning rules, subtitles (SRT/VTT RTL issues). Check what references/business/content-production.md already says and point to it rather than duplicate. Label every vendor claim (secondary-only for vendor pages); no rankings you can't source.
2. **references/business/energy-utilities.md**: electricity and water for businesses: SEC commercial/industrial tariffs and how they are set (regulator: the Water and Electricity Regulatory Authority, WERA, formerly ECRA; verify the current name), connection and billing, small-scale solar PV rooftop rules (net-billing), water (NWC) commercial tariffs, district cooling if relevant. Figures as **verify** with as-of dates; anything not found on an official page stays **unverified**.
3. **data/** machine-readable datasets, each with a header comment or companion README noting source, as-of date and refresh routine:
   - `data/regions.csv`: the 13 administrative regions and their capitals, Arabic and English names, ISO 3166-2:SA codes. Stable; source it.
   - `data/bank-codes.csv`: the two-digit bank identifier inside Saudi IBANs, bank name in Arabic and English, source (SAMA). Only include codes you can source; mark the rest absent, never guess. Check scripts/saudi_fields.py for any existing bank-code map and stay consistent with it.
   - `data/holidays.csv`: official public holidays 2026–2028 (Founding Day 22 Feb, National Day 23 Sep, Eid al-Fitr, Eid al-Adha) with Gregorian and Hijri dates, a `status` column (`announced`, `provisional`) and source. Eid dates beyond what is officially announced are `provisional` (Umm al-Qura calculation). Private vs public sector holiday lengths go in the README, sourced. Read references/core/calendar-time.md and stay consistent with it.
   - `data/README.md` describing each file, its owner reference file and refresh cadence.

## Rules
- No invented facts, vendors, APIs, codes or URLs. Every row and claim needs a source you actually fetched; otherwise leave it out or label it **unverified**.
- Plain style: no em dashes in prose, light bold, no marketing words.
- Create only the new files above. Do NOT edit SKILL.md, README.md, CHANGELOG.md, research/coverage-gaps.md or any existing file under references/ (another agent is editing them in parallel; I will wire your files in). If an existing file needs a pointer, list it in your final report.
- Relative links must resolve. Don't commit or push.

Finish by writing research/reports/new-modules-2026-10-26.md: what you built, sources, what you couldn't confirm, and suggested pointers/router rows for existing files.
