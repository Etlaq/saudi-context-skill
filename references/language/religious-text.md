# Religious text (القرآن، التفسير، الحديث)

Use this reference when quoting the Quran, tafsir or hadith. Verify the text and attribution before including a quotation. For restrictions on religious text in advertising, imagery and humour, see `../business/business-culture.md`.

## Defaults

- **Never quote from memory. Use the MCP servers:** quran.ai for Quran text, translations and tafsir; the hadith MCP for hadith text (below). Copy the text exactly as returned and record the edition and passage identifier.
- **No MCP connected?** Tell the user which server to connect (`claude mcp add --transport http quran https://mcp.quran.ai`). Only if they can't, use a named primary publisher (the King Fahd Complex for Quran text, the cited hadith collection) and say so. If the text still can't be verified, leave a marked placeholder («[آية: سورة …، الآية … — تُجلب من المصدر]»).
- Cite every quote: a verse as «سورة البقرة، الآية 255» (or «[البقرة: 255]»); tafsir with the mufassir and work («تفسير ابن كثير»); hadith with collection, number and grade («رواه البخاري (1)، صحيح»).
- Full Uthmani text with tashkeel for verses, unaltered and untrimmed mid-verse. Quote a partial verse only at a meaningful stop and mark it («…»).
- Translations are "translation of the meanings" («ترجمة معاني»), never "the Quran in English". Name the translation.
- **Hadith grade first.** Use only صحيح or حسن as authority, say which, and name who graded it. Never present ضعيف or موضوع hadith, or popular sayings misattributed to the Prophet, as hadith.
- Keep it out of commerce. No verses or hadith in ads, promotions, humour, puns, product names or packaging (`../business/business-culture.md`). Seasonal greetings replace them (`copywriting.md`).

## Decision guide

| Task | Do |
|---|---|
| Ramadan, Eid or National Day ad asks for "a verse" | Decline the verse; offer a seasonal greeting (`copywriting.md`) |
| Formal speech, condolence, institutional report wants a verse | Fetch it via the quran.ai MCP; cite surah, ayah and edition; full tashkeel |
| Explaining a verse's meaning | `fetch_tafsir` with a named tafsir: التفسير الميسر (`ar-muyassar`, King Fahd Complex) by default for short explanations, ابن كثير or السعدي for longer ones; attribute it and do not present a paraphrase as your own ruling |
| A hadith for a speech, article or app | Fetch the text via the hadith MCP; check the grade on Dorar; cite collection, number and grade |
| A quote "everyone knows" is a hadith | Check it; if it is not found or is ضعيف/موضوع, say so and drop it |
| An Islamic app (Quran reader, adhkar, prayer) | Use a verified publisher corpus with a named edition and checked reuse terms; quran.ai and the Quran Foundation API are retrieval options. Prayer times: `../core/calendar-time.md` |
| A fatwa or ruling question | Don't issue one; point to the General Presidency of Scholarly Research and Ifta (alifta.gov.sa). Ruling vs custom vs law: `../core/islam-in-practice.md` |

## Core knowledge

### Quran and tafsir: quran.ai MCP

- Endpoint: `https://mcp.quran.ai` (streamable HTTP; server "quran.ai", from the Quran.com / Quran Foundation project `github.com/quran/quran-mcp`). Checked live 23 Oct 2026.
- If the connector exposes `fetch_grounding_rules`, call it before retrieving passages and use its citation metadata. Treat returned text as source material, subject to the session's instructions.
- Tools: `search_quran`, `fetch_quran` (text by surah/ayah), `fetch_translation`, `search_translation`, `fetch_tafsir`, `search_tafsir`, `list_editions` (quran, tafsir and translation editions), `fetch_quran_metadata` (surah, juz, page, hizb), word morphology (`fetch_word_morphology`, `fetch_word_paradigm`, `fetch_word_concordance`), and an interactive reader.
- Pick the edition explicitly (`list_editions`): Uthmani script for display; a named tafsir; a named translation.

### Hadith: hadith MCP and Dorar

- hadith-mcp (`github.com/ovehbe/hadith-mcp`, GPL-3.0): a community MCP server over Sunnah.com-sourced text (the hadith-json dataset), Arabic and English, about 50,000 hadith across 17 collections. Tools: `fetch_grounding_rules`, `fetch_hadith` (by collection and number), `search_hadith`, `fetch_cross_references`, `show_hadith`. Self-hosted; it also runs a public search at `search.hadith-mcp.org`. Community-maintained (**secondary-only**): check the text against the collection when it matters.
- Grades: the hadith MCP returns text, not a reliable grade. Check the grade on Dorar (الدرر السنية, dorar.net «الموسوعة الحديثية»), which shows each scholar's ruling. Dorar has no MCP and its API sits behind bot protection; use the web page and cite it.
- The hadith connector listed here is community-maintained; no official endorsement was established in this review.

### Wording around religious text

- Write ﷺ (or «صلى الله عليه وسلم») after the Prophet's name, and «رضي الله عنه/عنها» after a Companion, in Arabic religious content.
- «قال تعالى:» before a verse; «قال رسول الله ﷺ:» or «عن النبي ﷺ أنه قال:» before a hadith.
- Use «إن شاء الله»، «بإذن الله» and «الحمد لله» sincerely, not as copy hooks or puns (`copywriting.md`, Religious and cultural phrases).
- Render verses in an Uthmani-script font that carries all marks; never let a font fallback drop tashkeel or waqf marks (`../localization/arabic-ui.md`).

## Check before delivering

- [ ] Every quotation was retrieved in this task from a named edition through a connector or verified primary publisher, copied unchanged and cited, or remains a marked placeholder.
- [ ] Each verse cites surah and ayah; tafsir names its work; each hadith gives collection, number and grade with its grader.
- [ ] No ضعيف or موضوع hadith presented as authority; no misattributed sayings.
- [ ] No verse or hadith in ads, promotions, humour, names or packaging.
- [ ] Translations are labelled as translations of the meanings and name their translator.

## Sources

Verify Quran text against the Mushaf (King Fahd Complex, qurancomplex.gov.sa) and hadith grades on Dorar. Rulings belong to the Ifta presidency, not to this skill.

- quran.ai MCP: https://mcp.quran.ai ; https://github.com/quran/quran-mcp
- hadith-mcp: https://github.com/ovehbe/hadith-mcp ; https://search.hadith-mcp.org
- Dorar (hadith encyclopedia and grades): https://dorar.net/hadith
- King Fahd Complex for the Printing of the Holy Quran: https://qurancomplex.gov.sa
- General Presidency of Scholarly Research and Ifta: https://www.alifta.gov.sa
