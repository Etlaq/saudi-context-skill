# Poetry (شعر)

Saudi verse forms, quoting and display, and the limits of generated verse. Poetry is the prestige art: officials write it, competitions fill prime-time TV, and audiences hear a broken line at once.

## Defaults

- **Quote real verse; commission new verse.** For anything published, use attributed lines by a known poet or a poem written by a human poet. AI drafts are sketches for a poet to fix.
- **Call unscanned AI verse «كلمات» or a slogan, marked [verify meter];** keep «قصيدة» and «شعر» for verse that scans. Even a model trained only on Arabic poetry hit the requested meter about 64% of the time; general chat models are unmeasured and Nabati is unbenchmarked.
- **Match the form to the audience:** Nabati for national, heritage and popular occasions; فصيح for formal, institutional, religious-adjacent or pan-Arab contexts. Keep one form per poem.
- **Verify every attribution** against a published diwan or the poet's official source. Misattribution is common: famous lines credited to الشافعي are documented as not his, and lines by living poets have been aired as his.
- **Get permission for modern verse.** Saudi copyright lasts the poet's life plus 50 years; attribution (a moral right) applies forever.

## Decision guide

| Task | Do |
|---|---|
| National Day, Founding Day, heritage campaign | One or two real Nabati lines with permission, or a commissioned poet; a شيلة for video |
| Formal speech, institutional report, award | A classical or modern فصيح line, attributed; find and check it in Qafiyah (below) |
| Brand slogan that should "sound poetic" | Rhymed prose (سجع), see `copywriting.md`, rather than a claimed poem |
| User asks AI for a فصيح poem | Draft it with full tashkeel, scan it with a tool (below), and label it a draft with **[verify meter]** |
| User asks AI for a Nabati poem or شيلة | Draft it as «كلمات» for a poet; no tool scans Nabati |
| Hijaz-facing content | Consider Hijazi forms (المجرور in Taif, الينبعاوي) with a local poet |
| Displaying verse on a page or in print | The layout rules below |

## Core knowledge

### Forms

- **الشعر الفصيح (classical/standard):** MSA grammar, one of the sixteen classical meters (بحور الخليل: 15 by al-Khalil, plus al-Akhfash's المتدارك) such as الطويل، الكامل، البسيط، الوافر، الرجز، and one rhyme letter (الروي) through the whole poem in the عمودي form. Modern variants: شعر التفعيلة (a repeated foot, free line length) and قصيدة النثر (no meter).
- **الشعر النبطي (Nabati):** vernacular poetry in Najdi/Bedouin Arabic, the most popular form in Saudi Arabia and the Gulf. It scans by spoken syllables, not classical case endings. Its meters have their own names; mappings to Khalili meters differ between sources, so confirm per poem (**verify**):
  - المسحوب: «مستفعلن مستفعلن فاعلاتن» (one source gives «…فعلن»).
  - الهلالي: close to الطويل (the best-attested pairing).
  - الصخري and other named meters: no reliable mapping. الوافر، الكامل، المضارع، المنسرح and الخفيف are reported absent from modern Najdi verse.
  - المروبع is a stanza form, not a meter.
- **Rhyme in Nabati:** each بيت usually carries two rhymes (القافيتين): the صدر has one rhyme and the عجز another, both held through the poem. محسن الهزاني is credited with popularising it.
- **الشيلة:** Nabati verse chanted without instruments (دون معازف) by a منشد with a chorus. Studio layering is the modern commercial style. The منشد is often better known than the poet. The sound of weddings, sport, National Day and social video; it needs a poet and a منشد.
- **المحاورة / القلطة:** improvised duelling verse between two poets, each answering in the same meter and rhyme, usually within minutes. Leave it to performers.
- **العرضة النجدية:** the sword dance of two facing rows of men with chanted poetry and drums, inscribed by UNESCO in 2015; central to Founding Day and royal occasions. Regional variants exist in the south (secondary-only).

Terms: البيت (line), الصدر (first half), العجز (second half), القافية (rhyme), الروي (rhyme letter), البحر (meter), الوزن (metric correctness), كسر (a metric break), التقطيع العروضي (scansion).

### Cultural standing

- Poets hold high status, and senior figures publish Nabati (often-named examples such as Prince Khalid Al-Faisal and Prince Badr bin Abdulmohsen are **unverified** here; cite a source before naming anyone).
- The Council of Ministers named 2023 «عام الشعر العربي»; the Ministry of Culture ran it, closing in Diriyah in December 2023.
- Competitions: «معلقة 45» (Literature, Publishing and Translation Commission; فصيح، نبطي and free verse; broadcast on القناة الثقافية; check whether it is the same programme as the next entry), the Ministry of Culture's «المعلقة», and «شاعر عكاظ» at the Souq Okaz festival in Taif (relaunched 2007). Million's Poet is Emirati (Abu Dhabi), not Saudi.
- Citable historic Nabati poets: حميدان الشويعر، محسن الهزاني، محمد بن لعبون.
- Religious and national themes are serious ground: keep verse on religion, the King, the state or tribes out of humour, parody and commercial puns.
- Tribal and regional pride is a common Nabati theme; in brand content, praise the nation and its people rather than one tribe or region.

### AI-written verse: what goes wrong

Evidenced:
- **Broken meter:** lines that rhyme but do not scan; the failure native readers notice first.
- **Fabricated or wrong attribution:** invented lines credited to real poets, or real lines credited to the wrong one.

Seen in practice (not yet studied):
- **Unstable rhyme:** the روي drifts between letters, or ـة/ـه/ـا endings are treated as rhyming.
- **Mixed forms:** Nabati vocabulary in a فصيح poem, or MSA case endings in a Nabati one.
- **Cliché stacks:** «يا وطني»، «المجد»، «الشموخ»، «العز»، «رايتنا تعانق السماء» in every line with no image of its own.
- **English free verse in Arabic dress:** short unmetered lines presented as شعر.

When drafting anyway: pick one form and one meter, state them, keep the same روي (and for Nabati the صدر rhyme too), and give the scansion with the draft. For فصيح, check it with a scansion tool; meter detection on diacritized فصيح is about 95% accurate:
- Ashaar (open source, ARBML): https://huggingface.co/spaces/arbml/Ashaar
- adabworld tools: https://adabworld.com/tools

Both handle فصيح only and need tashkeel. Nabati drafts need a human poet.

### Finding and checking فصيح verse: Qafiyah

Qafiyah (قافية, https://qafiyah.com) is an open-source reference of Arabic poetry: poems with poet, era, meter, rhyme and theme, from جاهلي to معاصر. Code is MIT, data is CC0. It covers فصيح, not Nabati.

- **MCP server:** https://mcp.qafiyah.com/mcp. If it is connected, use it to search the catalog, pull a poem's exact text and link the poem. Its tools are read-only: `search`, `get_poem`, `get_poet`, `list_poems`, `list_poets`, `list_terms`, `random_poem`, `list_feelings`, `feeling_verses` (verses by feeling). Quote verses exactly as it returns them. If it is not connected, tell the user it exists rather than quoting from memory.
- **API:** a read-only JSON API (https://api.qafiyah.com/v1/docs) with free keys (https://qafiyah.com/developers), for products that show verse.
- It is one collection, not a critical edition: for a published attribution, still confirm against a diwan when the line matters, and check copyright for modern and contemporary poets.

### Displaying verse

- Lay each بيت out as two hemistichs side by side, صدر on the right and عجز on the left, with a clear gap; on narrow screens stack the صدر above the عجز and indent the عجز. This is print convention; no web standard defines it.
- Justify each hemistich to a common width. Kashida (ـ) stretching is the traditional way in print and display art; in live web text, prefer layout (CSS grid, or `text-align: justify` per hemistich) so search and copy-paste keep working (`../localization/arabic-ui.md`).
- Add tashkeel to فصيح verse where pronunciation or meter depends on it. Write Nabati in dialect spelling, keeping ق as ق even when said as /g/.
- Credit the poet under the verse: «— [اسم الشاعر]». For a commissioned شيلة, credit the poet and the منشد.

### Copyright

Copyright Protection Law (Royal Decree م/41, 1424H, amended 2018):
- Economic rights last the author's life plus 50 years.
- Moral rights include attribution, and heirs may not alter the work.
- Penalties reach a SAR 250,000 fine, 6 months' prison and 2 months' closure, doubled for repeat offences.
- The quotation exceptions (Article 15) were not retrieved (**unverified**), so nothing here supports quoting modern verse in advertising without permission.

## Check before delivering

- [ ] Every published poem is real and attributed (checked against a diwan or the poet's official source) or written by a named human poet.
- [ ] Permission is recorded for any poem by a poet who died less than 50 years ago or is living.
- [ ] AI-drafted verse is labelled a draft with **[verify meter]**, with form, meter and scansion stated; فصيح drafts were run through a scansion tool.
- [ ] One form per poem, one rhyme scheme held throughout.
- [ ] Verse on religion, the King, the state or tribes is serious in tone.

## Sources

Nabati meter names and mappings vary by source and region; confirm them with the poet. Confirm competition names and seasons before citing them, and read Article 15 of the Copyright Law before relying on any quotation exception. Full evidence: `research/reports/arabic-ai-slop-and-poetry.md`.

- Year of Arabic Poetry 2023: https://www.aljazeera.net/culture/2023/2/9/احتفاء-بقيمته-المحورية-في-الثقافة ; https://aawsat.com/node/4761411
- Nabati poetry and meters: https://ar.wikipedia.org/wiki/شعر_نبطي ; https://sotor.com/بحور-الشعر-النبطي/ (secondary-only) ; Asian Ethnology: https://asianethnology.org/article/1016/download
- شيلة definition: https://www.su.edu.sa/ar/colleges/college-science-and-humanities-shaqra/%D8%A7%D9%84%D8%B4%D9%8A%D9%84%D8%A9
- العرضة النجدية, UNESCO decision 10.COM: https://ich.unesco.org/en/Decisions/10.COM/10.b.26
- Competitions: https://sabq.org/article/nVFtZ9N ; https://aawsat.com/node/4894851 ; https://www.almowaten.net/?p=1817818
- Qafiyah (فصيح poetry reference, API and MCP server): https://qafiyah.com ; https://qafiyah.com/llms.txt ; https://mcp.qafiyah.com/mcp
- Ashaar paper (meter-conditioned generation, 64.4%): https://arxiv.org/abs/2307.06218 ; Fann or Flop (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.1023/
- Copyright law summary: https://saudipedia.com/en/copyright-law-in-saudi-arabia
- Misattribution: https://doaj.org/article/bb28dadfddc443acaf27a42c9695b7bd ; https://www.aljazeera.net/news/2023/3/28/%d8%b4%d8%a7%d8%b9%d8%b1-%d8%b3%d9%88%d8%b1%d9%8a-%d9%8a%d8%aa%d9%87%d9%85-%d8%b1%d8%b3%d8%a7%d9%84%d8%a9-%d8%a7%d9%84%d8%a5%d9%85%d8%a7%d9%85-%d8%a8%d8%b9%d8%b1%d8%b6
