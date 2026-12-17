# Sources: Arabic typography

Access notes date from 27 Nov 2026. If a link fails, try an indexed copy or another official source.

Open these sources only to verify or cite a claim in `references/localization/arabic-typography.md`.
Full working notes: (repository only, `research/notes/arabic-typography-fonts-2026-11-26.md`). Accessed 2026-11-26.

## Fetched primary sources (verified)

- Google Fonts licence and axes, `METADATA.pb` per family, for Cairo, IBM Plex Sans Arabic, Noto
  Sans Arabic, Noto Naskh Arabic, Noto Kufi Arabic, Tajawal, Almarai and Readex Pro:
  https://raw.githubusercontent.com/google/fonts/main/ofl/cairo/METADATA.pb (replace `cairo` with
  `ibmplexsansarabic`, `notosansarabic`, `notonaskharabic`, `notokufiarabic`, `tajawal`, `almarai`,
  `readexpro`). The original check saw only Thin and ExtraLight. On 17 Dec 2026 we **verified** the seven static weights (100 to 700 in steps of 100) in the [IBM Plex Sans Arabic metadata](https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/METADATA.pb).
- IBM Plex licence (OFL 1.1, Reserved Font Name "Plex"):
  https://raw.githubusercontent.com/IBM/plex/master/LICENSE.txt
- Google Fonts CSS API for Cairo (Chrome user agent), `unicode-range` of the `arabic`, `latin-ext`
  and `latin` files: https://fonts.googleapis.com/css2?family=Cairo:wght@400&display=swap (reader returned no page)
- W3C Arabic Layout Requirements, sections 7.2.5 (kashida), 7.4 (baselines, line height) and
  Appendix A.3 (numerals): https://www.w3.org/TR/alreq/
- Unicode 17.0 announcement date (2025-09-09): https://www.unicode.org/versions/Unicode17.0.0/
- Thmanyah font page, FAQ on free personal and commercial use: https://font.thmanyah.com/

- SAMA usage rules for symbol placement and clear space: https://www.sama.gov.sa/ar-sa/Currency/SRS/Documents/Guidelines.pdf (reader timed out)

## Focused follow-up on 17 December 2026

- **Verified** against the Arabic [publisher terms](https://font.thmanyah.com/licenses), permitted and prohibited uses, and [specimen](https://font.thmanyah.com/). Obtain written approval for exceptions.
- **Verified** face selections in visible browser text on [Mnzil](https://mnzil.com/), [Thmanyah](https://thmanyah.com/) and [a feature](https://thmanyah.com/post/1nhwwhjexz_1jhggnmybp). See [interface observations](interface-design.md). [HadiType](https://www.haditypefoundry.com/font/ht-equilibra) identifies the family. The site’s specific agreement is unknown.
- **Inferred** inspection workflow. Compare Chrome DevTools [rendered fonts](https://developer.chrome.com/docs/devtools/rendering/apply-effects) with the computed request.

## Font file check on 17 December 2026

**Verified** for these files alone. The CSS API served Arabic, Latin Extended and Latin WOFF2
subsets for weight 400 to a Chrome 131 user agent on Linux. Each Latin Extended stylesheet
included U+20AD–20C4. The [CSS range](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
selects possible characters. Checking the actual charset with `fc-query --format='%{charset}'`
found no U+20C1 in any of the nine files. Each Arabic subset covered ب, kasra and ١.
Each Latin subset covered A and 1. Recheck on each release.

- [Cairo](https://fonts.googleapis.com/css2?family=Cairo:wght@400&display=swap) — [arabic](https://fonts.gstatic.com/s/cairo/v31/SLXgc1nY6HkvangtZmpQdkhzfH5lkSs2SgRjCAGMQ1z0hOA-a1biLD-H.woff2), [latin-ext](https://fonts.gstatic.com/s/cairo/v31/SLXgc1nY6HkvangtZmpQdkhzfH5lkSs2SgRjCAGMQ1z0hOA-a13iLD-H.woff2), [latin](https://fonts.gstatic.com/s/cairo/v31/SLXgc1nY6HkvangtZmpQdkhzfH5lkSs2SgRjCAGMQ1z0hOA-a1PiLA.woff2).
- [IBM Plex Sans Arabic](https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400&display=swap) — [arabic](https://fonts.gstatic.com/s/ibmplexsansarabic/v15/Qw3CZRtWPQCuHme67tEYUIx3Kh0PHR9N6Ys43PWrfQ.woff2), [latin-ext](https://fonts.gstatic.com/s/ibmplexsansarabic/v15/Qw3CZRtWPQCuHme67tEYUIx3Kh0PHR9N6Ysz3PWrfQ.woff2), [latin](https://fonts.gstatic.com/s/ibmplexsansarabic/v15/Qw3CZRtWPQCuHme67tEYUIx3Kh0PHR9N6Ys93PU.woff2).
- [Noto Sans Arabic](https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400&display=swap) — [arabic](https://fonts.gstatic.com/s/notosansarabic/v33/nwpxtLGrOAZMl5nJ_wfgRg3DrWFZWsnVBJ_sS6tlqHHFlhQ5l3sQWIHPqzCfyGyfuXqAJQI.woff2), [latin-ext](https://fonts.gstatic.com/s/notosansarabic/v33/nwpxtLGrOAZMl5nJ_wfgRg3DrWFZWsnVBJ_sS6tlqHHFlhQ5l3sQWIHPqzCfyGyfsnqAJQI.woff2), [latin](https://fonts.gstatic.com/s/notosansarabic/v33/nwpxtLGrOAZMl5nJ_wfgRg3DrWFZWsnVBJ_sS6tlqHHFlhQ5l3sQWIHPqzCfyGyfvHqA.woff2).

## Secondary-only (search summaries, not confirmed at the primary page)

- DGA design system (Platforms Code) uses IBM Plex Sans Arabic: https://design.dga.gov.sa (reader timed out)
- SF Arabic licence limits (Apple platforms only, no web use): Apple font licence text.
- Dubai font: https://www.dubaifont.com (reader returned no page) ; Bahij licence terms: vendor and aggregator pages.
- Line-height ranges from practitioner pages such as voxire.com and arabicfont.net.

## Unverified

- Whether a specific deployment meets Thmanyah’s packaging and extraction restrictions.
- Presence of U+20C1 in other builds, weights or families.
- Browser support table for `text-justify`.
- Arabic behaviour of `size-adjust` fallbacks, and PDF engine shaping per tool.
- Whether a Saudi government typeface exists.

17 Dec 2026. **Inferred** CSS example. Declare the base layer before utility layers so family choices can change by role. Test tracking separately on Arabic runs.

## Mixed-script rendering and licences on 17 December 2026

- **Verified** in Chromium 160 for the nine linked files above. The weight 400 Arabic and Latin
  subsets drew `شُحْنَتُكَ،`, `٣`, `AZ` and `12` with their requested faces. The IBM Plex Sans Arabic
  Latin Extended file covered `Ł` but omitted `Ā` despite the CSS range. The latter used local
  Noto Sans here. Cairo and Noto Sans Arabic drew both. Blocking each subset separately revealed
  fallback for its samples. See the repository report `research/reports/arabic-font-check-2026-12-17.md`.
- **Verified** OFL 1.1 in the individual files linked from the [family table](../../localization/arabic-typography.md#decision-guide)
  and [Google Fonts’ copy for Plex](https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/OFL.txt).
  Review conditions 1–3 for redistribution, notices and Reserved Font Names. Read the licence
  accompanying the exact version you plan to distribute.
- **Inferred** checks for separate spans, real names and blocked requests. See [Chrome’s
  Rendered Fonts panel](https://developer.chrome.com/docs/devtools/rendering/apply-effects)
  and [MDN on matching a CSS range](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range).
