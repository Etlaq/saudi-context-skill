# Arabic graphic and interface design for Saudi audiences: research notes

Date: 2026-11-26. Author: typography-design. Scope: layout, mirroring, symbols, colour, heritage ornament, charts, existing agent resources. Fonts and type rules are in `arabic-typography-fonts-2026-11-26.md` (typography-fonts) and are not repeated here.

Labels follow `references/core/sources.md`. "Fetched" means I read the page text myself in this session. "Search summary" means only a `search_web` summary was seen. Those summaries are model-written and return redirect URLs, so every claim backed only by one is **secondary-only** or **unverified**, never verified.

## Access log

| Target | Result |
|---|---|
| Apple HIG, Right to left: https://developer.apple.com/design/human-interface-guidelines/right-to-left | Fetched via its JSON data endpoint (HTTP 200). Full text read. |
| W3C ALReq: https://www.w3.org/TR/alreq/ | Fetched. Digit bidi classes read. |
| Material Design bidirectionality: https://m2.material.io/design/usability/bidirectionality.html | HTTP 200 but JS-rendered, no text. Unread. The m3 URL tried returns 404. |
| Microsoft Fluent / Learn RTL pages | Both URLs tried returned 404. Unread. |
| Atlassian iconography | HTTP 200, 412 KB of JS-heavy HTML. Not read. |
| DGA Platforms Code https://design.dga.gov.sa | HTTP 200 but empty shell (4 KB, JS). Primary DGA content **not read**. |
| laws.boe.gov.sa flag law, my.gov.sa, vision2030.gov.sa brand page | Timeout or 403. Unread. |
| GitHub API (repos, READMEs, rule files) | Fetched. |

## Findings

### 1. Flag, Shahada and emblem (high stakes)

| # | Claim | Confidence | Source |
|---|---|---|---|
| 1.1 | The flag law is Royal Decree M/3 of 1973 (15 Mar 1973). The design in use dates from that date. | **secondary-only**. Three search summaries and Wikipedia agree. The Royal Decree text was not fetched. | https://en.wikipedia.org/wiki/Flag_of_Saudi_Arabia (fetched 2026-11-26) |
| 1.2 | The Shahada on the flag is in Thuluth. The flag is made identical on both faces so the text reads right to left from either side, and the sword points left on both. | **secondary-only** (Wikipedia, fetched). | same |
| 1.3 | The flag is never lowered to half-mast. | **secondary-only**. Wikipedia and search summaries agree. | same |
| 1.4 | The flag may not be a trademark or be used in commercial advertising (said to be Article 15; the Arabic wording quoted by the search summary is unchecked). | **unverified** for the article number and wording. The Ministry of Commerce product ban is already in the repo (`business/cultural-differences.md` lines 149 and 173, marked **verify**). | search summary only |
| 1.5 | Wikipedia gives the flag's proportions as 2:3 and green as Pantone 3425C. | **secondary-only**. Do not use as a brand spec. | Wikipedia |

Design consequence (**inferred** from 1.1 to 1.4): never use the flag or Shahada as a decorative texture, button icon, emoji substitute, confetti, background pattern, loading animation or sticker. Never flip, rotate, crop or recolour it. A flag glyph in a language switcher or country picker is the common product failure; prefer the plain label «العربية» and a country name. The repo's existing "never flip flags" line in `arabic-ui.md` is consistent with this but gives no legal reason.

### 2. DGA Platforms Code (the government design system)

| # | Claim | Confidence | Source |
|---|---|---|---|
| 2.1 | DGA publishes the design system "كود المنصات | نظام التصميم الموحد" (Platforms Code) at design.dga.gov.sa. Specs are in the public Figma community (@sdga). | **secondary-only**. Both a README (mazin-musleh/NDS-vanilla, fetched) and the platformscode-skill README state it. The portal itself was an empty JS shell. | https://github.com/mazin-musleh/NDS-vanilla ; https://github.com/hussainaljabri/platformscode-skill |
| 2.2 | Primary typeface is IBM Plex Sans Arabic. A "Saudi Font" is reserved for approved national headings. | **secondary-only** (platformscode-skill checklist, fetched 2026-11-26; also in typography-fonts #6). | https://raw.githubusercontent.com/hussainaljabri/platformscode-skill/HEAD/rules/compliance/checklist.md |
| 2.3 | Colours: primary SA green `#1B8354` (SA-600), plus neutral, gold, lavender and semantic palettes. Success uses the Success palette, not SA green. | **secondary-only**. The skill says tokens were "verified against design.dga.gov.sa v1.0". I could not re-verify. The sentence about lavender, gold and the black of the Shalhat/abaya as origin stories comes from a search summary only (**unverified**). | same checklist |
| 2.4 | Spacing tokens 4/8/12/16/20/24/32/40/48/64/80/96/128/160 px; container max 1280 px; breakpoints 600/960/1280; header 72 px; touch target at least 44 px; radius 4/8/16; 12-column grid. | **secondary-only**. | same checklist |
| 2.5 | Required sections on government pages: a Government Verification Stamp as the first element in `<body>`, a cookie banner, a footer with entity info. | **secondary-only** (derived from "the official DGA implementation checklist"). | same |
| 2.6 | The default DGA identity (tokens, colours, logos, digital stamp) is reserved for Saudi government entities. Non-government sites must re-theme. | **secondary-only**. This is NDS-vanilla's own disclaimer. Official DGA wording not read. | https://ndsvanilla.dev/llms.txt (fetched) |
| 2.7 | Formal DGA compliance needs DGA review; a community skill cannot grant it. | **secondary-only** (stated in platformscode-skill checklist). | same |
| 2.8 | WCAG 2.1 AA is the stated accessibility bar. | **secondary-only**. Check whether DGA now requires 2.2. | same |

Design consequence (**inferred**): a private product must not copy the green, the verification stamp, or DGA/"gov" visual cues. A product that wants to look "trustworthy Saudi" can borrow patterns (tokens, 44 px targets, bilingual switch) without the identity. Claiming to be a government site is a legal risk, not a style choice.

### 3. RTL mirroring: what the primary sources say (Apple HIG, fetched)

All **verified fact** against Apple's own text unless noted. Source: https://developer.apple.com/design/human-interface-guidelines/right-to-left (fetched 2026-11-26).

- Align a paragraph (three or more lines) by its own language, not the UI direction. One or two lines follow the UI direction. A list uses one consistent alignment, including items in another script.
- Hebrew uses Western digits; Arabic may use Western or Eastern, "varying among countries and regions and even among areas within the same country". Digits inside a number never reverse (541 stays 541; phone and card numbers likewise).
- Numerals that show progress or count direction (sliders, ratings, progress bars) reverse order with the control. The glyphs are not flipped.
- Flip back and next buttons, sliders and progress. Keep a control that means a physical direction ("to the right") pointing right.
- Do not flip logos, universal marks (checkmark) or clocks. Do not flip real-world object icons or right-handed tools. A prohibition backslash keeps its direction. A badge flips only if it depicts actual UI.
- Flip icons that depict text or reading direction (left-aligned bars) and forward motion (speaker with waves). Provide localized versions of icons that contain letters (signature, rich text).
- Reverse the order of images when the order is meaningful (chronological, alphabetical, favourites). Photos and illustrations are not flipped.
- Logos: "Displaying a flipped logo confuses people and can have legal repercussions."

Not found in the HIG text, so the earlier search summary claim is **unverified**: that media playback controls stay LTR. The repo already says this in `arabic-ui.md`; it is common practice (**general knowledge**) but I did not confirm Apple states it.

Existing repo `arabic-ui.md` lists "refresh, close, plus/minus, search, settings gear" as unmirrored and "undo and redo, send, reply, sidebar collapse" as mirrored. HIG does not list these by name; they follow the "reading direction" test. **inferred**, fine.

Not verified: Material, Fluent and Atlassian RTL rules (pages unreachable). Search summaries repeat the same rule of thumb but are **secondary-only**. A follow-up pass should read https://m2.material.io/design/usability/bidirectionality.html in a browser and the Fluent/Windows "mirroring" pages.

### 4. Digits and dates (design side)

| # | Claim | Confidence |
|---|---|---|
| 4.1 | Digit shapes bidi class: ASCII and Persian digits are class EN; Arabic-Indic digits are class AN. This changes how adjacent punctuation and text order resolve. | **verified fact** (ALReq, fetched: https://www.w3.org/TR/alreq/). Matches typography-fonts #9. |
| 4.2 | Pick one digit system per product or asset. | **product default**, matches `arabic-ui.md`. |
| 4.3 | Saudi government and print often use Arabic-Indic digits; consumer apps often Western digits. | **unverified** here (no new source). The repo marks it as a product choice. |
| 4.4 | Gregorian and Hijri date pickers exist in DGA components. | **secondary-only** (NDS-vanilla README lists "date pickers (Gregorian and Hijri)"). Rules belong in `core/calendar-time.md`. |

### 5. Charts and tables in RTL

Only vendor and agency blogs were found. No standards body or primary design system text was fetched. Treat all of the following as **secondary-only** and the time-axis item as a **product decision**.

- Categorical charts (bar, column, pie): order categories right to left, and move legends to match. Consistent with HIG "reverse the order of images when the order is meaningful".
- Time series: sources disagree. Some keep time left to right in financial dashboards, others mirror. HIG is silent on charts. Recommendation (**inferred**): pick one rule for the whole product, label endpoints with dates, and test with real users; do not switch mid-product.
- Never apply `transform: scaleX(-1)` to a whole chart: it mirrors glyphs, digits and canvas text. Use the library's RTL option.
- Tables: first column at the inline-start (right), text aligned to start, numbers in a consistent column alignment with tabular figures, sort and pagination arrows mirrored. HIG says reverse the numerals' order only on progress controls, never inside a number.
- Keep number formatting and digit system identical in charts and tables (already in `arabic-ui.md`).

### 6. Colour and imagery

- The repo already says not to import generic "colour taboo" lists (`business-culture.md` Imagery). Keep that.
- Flag-related green: see section 1. Green as a brand colour is common in Saudi government identities (DGA SA green, **secondary-only**), which makes a green private brand read as official. **inferred**.
- Saudi National Day 2025 (95th): identity under the General Entertainment Authority, slogan «عزّنا بطبعنا», with coffee dallah, Tuwaiq mountain and crossed-hands illustrations, kit at nd.gea.gov.sa. **unverified**: from one search summary with a redirect URL. Not fetched. The repo (cultural-differences:149) already says use only the year's official identity for National Day content. Re-check the portal each September, because the identity changes every year.
- Imagery: do not generate or use photos of leaders or the royal emblem in products (Royal Order 3587, already in repo, marked **verify**).

### 7. Heritage ornament and calligraphy

| # | Claim | Confidence | Source |
|---|---|---|---|
| 7.1 | UNESCO inscriptions: Al-Qatt Al-Asiri (2017), Arabic calligraphy (2021, shared nomination), Al Sadu (separate record). | Already in the repo (`cultural-differences.md:68`), pointing to the UNESCO list. The search summary said Sadu 2020 and calligraphy "Year of Arabic Calligraphy 2020": **unverified** and conflicting with the repo's 2021 for the UNESCO calligraphy listing. Do not repeat the Sadu year. | https://ich.unesco.org/en/state/saudi-arabia-SA?info=elements-on-the-lists |
| 7.2 | Qatt Al-Asiri is a women's craft from Asir, with triangles, parallel lines, and arches. Sadu is Bedouin weaving, geometric, horizontal bands. Najdi doors are carved, painted wood. | **general knowledge**; details from a search summary, **unverified**. | search summary |
| 7.3 | The Saudi Architecture Map / Architecture and Design Commission publishes regional design languages (Najdi, Sarawat). | Already in repo (`cultural-differences.md:90`, architsaudi.dasc.gov.sa). **secondary-only** for the claim that it guides brand use. | repo |
| 7.4 | Calligraphic scripts by use: Thuluth for monumental and the flag; Naskh for Quran and body; Kufic for geometric and modern display; Diwani for ornate; Ruq'ah for handwriting. | **general knowledge**. Do not use Diwani or Thuluth for UI body text (inferred). Never decorate or typeset the Shahada, Quranic verses or the name of God as styling (see `islam-in-practice.md`). | summary |

Design guidance (**inferred**): use heritage patterns as abstract rhythm, credit the region when naming ("نمط نجدي", "القط العسيري"), and do not mix regions in one pattern. Do not put a pattern behind text. A pattern on a religious or government surface needs a native design review. The "Saudi" and regional labelling (Najdi vs Hejazi vs Asiri) is a cultural claim: mark it for native review (`research/native-review-sheet.md`).

### 8. Motion and animation direction

- Motion that carries meaning (slide-in, swipe, carousel, progress, reveal) should run in reading direction; screens enter from the inline-end and leave to the inline-start. **inferred** from the HIG forward-motion rule.
- Never animate Arabic letter by letter, or with per-character fades: it breaks joins. Animate words or lines. Source: sudadom/arabic-motion-graphics-skill README (fetched), **secondary-only**.
- `letter-spacing` disconnects letters. Covered by typography-fonts #10.
- Do not mirror video, playback timelines or clocks.

### 9. Arabic design failures

Specific named brand cases with sources were not found in the search tools. The generic list (disconnected letters, backwards text, flipped logos, a font swap on a Latin grid, before/after panels in wrong order) comes from vendor blogs: **secondary-only**. The repo already has real, dated examples (Mowalola Sept 2023, Shein Jul 2020, Nivea 2017 in `cultural-differences.md`). The checkable failure modes for AI-generated output:

1. Disconnected or reversed letters (renderer without a shaping engine, or pre-shaped text, see asadeisa/arabic-office-skills below).
2. Mirrored LTR layout: `flex-row-reverse`, whole-component `scaleX(-1)`.
3. Mirrored logo, riyal sign, flag, clock, or media control.
4. Latin lorem ipsum, or "fake Arabic" glyph salad, in mockups.
5. Before/after or step order left to right.
6. Digits that switch system between screens, or numbers reversed inside RTL text.
7. Charts with mirrored text; tables with the primary column on the wrong side.
8. Flag, Shahada, emblem, or leader photo used as decoration.
9. Official green, stamp, or "gov" cues on a private product.

Items 1 to 3, 5 to 7 are **verified fact** where HIG or ALReq says so, otherwise **inferred**.

### 10. Absher, Tawakkalna and Nafath UX

No primary design documentation was found. The one search summary was generic and unsourced about specifics, so **none of its UX claims should enter the repo**. What the repo can say (**general knowledge**, and covered elsewhere under integration claims): Nafath is an authentication flow with a number-matching prompt in the app. Anything beyond that (layout, typeface, patterns) needs direct app review, which is **product default** material only if someone documents screens. Recommendation: do not claim "looks like Absher" or imitate these apps' logos. Logos of government apps are not to be used on private screens (**inferred**).

## Existing agent skills and design systems

Checked via GitHub API and READMEs on 2026-11-26. All small and community-run: star counts 1 to 25, no vendor or government endorsement.

| Repo | Stars, licence, last push | What it is | Borrow or link? |
|---|---|---|---|
| https://github.com/mazin-musleh/NDS-vanilla | 25, MIT (API shows NOASSERTION), 2026-11-26 | Framework-free implementation of DGA Platforms Code, 110+ components, `llms.txt`, RTL first. Own disclaimer: default identity reserved for Saudi government. | Link from the developer-resources guide as the best open DGA-aligned reference. Do not vendor. |
| https://github.com/hussainaljabri/platformscode-skill | 1, MIT, 2026-07-11 | Claude skill with tokens, 41 component specs, checklist and RTL rules. Says "not an official DGA product". | Link as a source of DGA tokens until design.dga.gov.sa is readable, labelled **secondary-only**. |
| https://github.com/sudadom/arabic-motion-graphics-skill | 12, MIT, 2026-10-09 | Arabic motion (Remotion). RTL, shaping, pacing. | Link under motion. Its "measured pacing" numbers are unreviewed. |
| https://github.com/asadeisa/arabic-office-skills | 5, licence not read, 2026-10-23 | Arabic PDF, DOCX, PPTX output. Documents that reportlab needs reshaper+bidi while Word/PPTX must get raw logical-order text. | Link for document generation. Strong, well-explained rule. Not Saudi-specific. |
| https://github.com/halimabobaker/arabic-rtl-skill | 4, MIT, 2026-11-07 | Generic Arabic and RTL interface skill. | Not read in depth. Link only. |
| https://github.com/alMubarmij/Arabic-AI-Skills | 3, MIT, 2026-06-28 | `arabic-rtl-best-practices` skill on skills.sh (per search summary). | Link only. **unverified** content. |
| https://github.com/dualkit/dualkit | 6, MIT, 2026-11-23 | Arabic and English product tools and agent skills. | Link only. Not read in depth. |
| https://github.com/anasAsh/Sibawayh | 9, licence not read, 2026-11-26 | Agent skill for natural Arabic writing. | Overlaps `language/`. Not read. |
| "JamalMohafil/arabic-design" on skills.sh | repo URL returns 404 | Named by a search summary. | **unverified**. Do not link. |

Recommendation: do not copy rules from these repos. Link them from `localization/developer-resources.md` as optional companions, say they are community, unreviewed and Saudi-agnostic, and keep this skill's value in Saudi-specific legal and cultural limits. The one rule worth adopting from outside is the PDF/DOCX/PPTX split in asadeisa's skill, once verified with a rendered test.

## Top findings (for the coordinator post)

1. The flag and Shahada are legally and religiously protected; never use as decoration, texture, icon, or product art. Flag law claims here are secondary-only except what the repo already marks verify.
2. DGA Platforms Code is the national design system. Its portal could not be read (JS shell). All token and rule claims come from community skills, so label them **secondary-only**.
3. A private product must not reuse the DGA identity (SA green, stamp, logos). NDS-vanilla says this itself.
4. Apple HIG RTL text (fetched, **verified**): paragraphs align by their own language; digits never reverse inside a number; progress numerals reverse with the control; logos, clocks, checkmarks and real-world icons are not flipped.
5. Material, Fluent and Atlassian RTL pages could not be read. Do not attribute rules to them.
6. Arabic-Indic and Persian digits differ in bidi class (ALReq): isolate numbers, and pick one digit system.
7. Charts: no authoritative source. Never mirror a whole chart by transform. Time-axis direction is a product decision.
8. Heritage ornament (Sadu, Qatt Al-Asiri, Najdi): use abstractly, name the region, never put patterns behind text, and send any religious or government use to native review.
9. Existing community agent skills (NDS-vanilla, platformscode-skill, arabic-motion-graphics-skill, arabic-office-skills) exist; all small, MIT, unreviewed. Link, do not copy.
10. National Day identity is replaced every year; re-check the official portal each September and never mix years.

## Unverified or not reached

- design.dga.gov.sa, laws.boe.gov.sa flag law text, vision2030.gov.sa brand page, my.gov.sa: no primary text read.
- Material, Fluent and Atlassian RTL guidance.
- Flag law article numbers and the wording of Article 15; the Ministry of Commerce circular text.
- Absher, Tawakkalna and Nafath layout and UX, and Saudi usability studies cited by a summary (ResearchGate, KFUPM): not opened.
- National Day 95 identity details and nd.gea.gov.sa.
- Sadu UNESCO year (conflicting) and any claim of a Ministry of Culture brand-use code.
- Whether Apple states that media controls do not flip.
- Licences of asadeisa/arabic-office-skills, anasAsh/Sibawayh; content of halimabobaker, alMubarmij and dualkit skills.

## Suggested follow-ups for the repo (not done; no other file edited)

- `localization/arabic-ui.md`: add one line pointing to HIG for paragraph alignment, digits in progress controls and logo flipping; add the legal reason next to the flag rule.
- `localization/developer-resources.md`: add the community skills above with licence and "unreviewed" labels.
- A new guide for graphic and visual design (flag and emblem limits, DGA identity reuse, heritage ornament, motion, charts) with its citations companion, routed from SKILL.md, only if the coordinator wants design content in the skill.
- Add a UI review checklist covering items 1 to 9 of section 9.
