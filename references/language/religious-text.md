# Religious text (القرآن، التفسير، الحديث)

Quoting the Quran, tafsir and hadith in Saudi-facing work. A misquoted verse or a weak hadith presented as the Prophet's words is the most damaging content error in Saudi Arabia; readers notice, and it cannot be softened as a typo. This file owns the quoting rules; where religious content may appear at all (ads, imagery, humour) is owned by `../business/business-culture.md`.

## Defaults

- **Never quote from memory.** Fetch every verse, tafsir passage and hadith through an MCP server (below) and paste it exactly as returned. Models misremember words, verse numbers and attributions.
- **No server connected?** Tell the user which one to connect, and leave a marked placeholder («[آية: سورة …، الآية … — تُجلب من المصدر]») instead of text.
- **Cite every quote:** a verse as «سورة البقرة، الآية 255» (or «[البقرة: 255]»); tafsir with the mufassir and work («تفسير ابن كثير»); hadith with collection, number and grade («رواه البخاري (1)، صحيح»).
- **Full Uthmani text with tashkeel** for verses, unaltered and untrimmed mid-verse. Quote a partial verse only at a meaningful stop and mark it («…»).
- **Translations are "translation of the meanings"** («ترجمة معاني»), never "the Quran in English". Name the translation.
- **Hadith grade first.** Use only صحيح or حسن as authority, say which, and name who graded it. Never present ضعيف or موضوع hadith, or popular sayings misattributed to the Prophet, as hadith.
- **Keep it out of commerce.** No verses or hadith in ads, promotions, humour, puns, product names or packaging (`../business/business-culture.md`). Seasonal greetings replace them (`copywriting.md`).

## Decision guide

| Task | Do |
|---|---|
| Ramadan, Eid or National Day ad asks for "a verse" | Decline the verse; offer a seasonal greeting (`copywriting.md`) |
| Formal speech, condolence, institutional report wants a verse | Fetch it via quran.ai; cite surah and ayah; full tashkeel |
| Explaining a verse's meaning | `fetch_tafsir` with a named classical tafsir (ابن كثير، الطبري، السعدي…); attribute; don't paraphrase as your own ruling |
| A hadith for a speech, article or app | Fetch the text via hadith MCP; check the grade on Dorar; cite collection, number, grade |
| A quote "everyone knows" is a hadith | Check it; if it is not found or is ضعيف/موضوع, say so and drop it |
| An Islamic app (Quran reader, adhkar, prayer) | Text from quran.ai or the Quran Foundation API only; prayer times in `../core/calendar-time.md` |
| A fatwa or ruling question | Don't issue one; point to the General Presidency of Scholarly Research and Ifta (alifta.gov.sa) |

## Core knowledge

### Quran and tafsir: quran.ai MCP

- Endpoint: `https://mcp.quran.ai` (streamable HTTP; server "quran.ai", from the Quran.com / Quran Foundation project `github.com/quran/quran-mcp`). Checked live 23 Oct 2026.
- Call `fetch_grounding_rules` once per session first; it sets the citation and attribution rules the other tools assume.
- Tools: `search_quran`, `fetch_quran` (text by surah/ayah), `fetch_translation`, `search_translation`, `fetch_tafsir`, `search_tafsir`, `list_editions` (quran, tafsir and translation editions), `fetch_quran_metadata` (surah, juz, page, hizb), word morphology (`fetch_word_morphology`, `fetch_word_paradigm`, `fetch_word_concordance`), and an interactive reader.
- Pick the edition explicitly (`list_editions`): Uthmani script for display; a named tafsir; a named translation.

### Hadith: hadith MCP and Dorar

- **hadith-mcp** (`github.com/ovehbe/hadith-mcp`, GPL-3.0): a community MCP server over Sunnah.com-sourced text (the hadith-json dataset), Arabic and English, about 50,000 hadith across 17 collections. Tools: `fetch_grounding_rules`, `fetch_hadith` (by collection and number), `search_hadith`, `fetch_cross_references`, `show_hadith`. Self-hosted; it also runs a public search at `search.hadith-mcp.org`. Community-maintained (**secondary-only**): check the text against the collection when it matters.
- **Grades:** the hadith MCP returns text, not a reliable grade. Check the grade on Dorar (الدرر السنية, dorar.net «الموسوعة الحديثية»), which shows each scholar's ruling. Dorar has no MCP and its API sits behind bot protection; use the web page and cite it.
- No official hadith MCP exists as of Oct 2026.

### Wording around religious text

- Write ﷺ (or «صلى الله عليه وسلم») after the Prophet's name, and «رضي الله عنه/عنها» after a Companion, in Arabic religious content.
- «قال تعالى:» before a verse; «قال رسول الله ﷺ:» or «عن النبي ﷺ أنه قال:» before a hadith.
- Use «إن شاء الله»، «بإذن الله» and «الحمد لله» sincerely, as in speech; not as copy hooks or puns.
- Render verses in an Uthmani-script font that carries all marks; never let a font fallback drop tashkeel or waqf marks (`../localization/arabic-ui.md`).

## Check before delivering

- [ ] Every verse, tafsir passage and hadith came from an MCP fetch in this task, pasted unchanged, or is a marked placeholder.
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
