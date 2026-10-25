# Poetry (شعر)

Saudi verse forms, quoting and display, and the limits of generated verse. Poetry appears in official speeches, competitions and popular performance. Check meter and attribution before publication.

## Defaults

- **Quote real verse; commission new verse.** For anything published, use attributed lines by a known poet or a poem written by a human poet. AI drafts are sketches for a poet to fix.
- Call unscanned AI metered verse «كلمات» or a slogan, marked **[verify meter]**; keep «قصيدة» and «شعر» for metered verse that scans, or for a قصيدة نثر the user asked for (no meter to check). A model trained only on Arabic poetry matched the requested meter in about 64% of poems, as judged by its own meter classifier; no published meter-breakage rate for general chat models was found, and no independent Nabati benchmark was found.
- Match the form to the audience: Nabati for national, heritage and popular occasions; فصيح for formal, institutional, religious-adjacent or pan-Arab contexts. Keep one form per poem.
- Verify every attribution against a published diwan or the poet's official source. Misattribution is common: famous lines credited to الشافعي are documented as not his, and lines by living poets have been aired as his.
- Get permission for modern verse. Saudi copyright lasts the poet's life plus 50 years (Copyright Law 2026, Art. 22); attribution (a moral right) applies forever.

## Decision guide

| Task | Do |
|---|---|
| National Day, Founding Day, heritage campaign | One or two real Nabati lines with permission (Qafiyah can help find them, below), or a commissioned poet; a شيلة for video |
| Formal speech, institutional report, award | A classical or modern فصيح line, attributed; find and check it in Qafiyah (below) |
| Brand slogan that should "sound poetic" | Rhymed prose (سجع), see `copywriting.md`, rather than a claimed poem |
| User asks AI for a metered فصيح poem (عمودي or تفعيلة) | Draft it with full tashkeel, scan it with a tool (below), and label it a draft with **[verify meter]** |
| User asks AI for a قصيدة نثر | Draft it without meter or fixed rhyme; check imagery, rhythm and language instead (below) |
| User asks AI for a Nabati poem or شيلة | Draft it as «كلمات» for a poet; a developer Nabati scanner exists (below) but is unvalidated, so a poet checks the meter |
| Hijaz-facing content | Consider Hijazi forms (المجرور in Taif, الينبعاوي) with a local poet |
| Displaying verse on a page or in print | The layout rules below |

## Core knowledge

### Forms

- الشعر الفصيح (classical/standard): MSA grammar, one of the sixteen classical meters (بحور الخليل: 15 by al-Khalil, plus al-Akhfash's المتدارك) such as الطويل، الكامل، البسيط، الوافر، الرجز، and one rhyme letter (الروي) through the whole poem in the عمودي form. Modern variants: شعر التفعيلة (a repeated foot, free line length) and قصيدة النثر (no meter).
- الشعر النبطي (Nabati): vernacular poetry in Najdi/Bedouin Arabic, the most popular form in Saudi Arabia and the Gulf. It scans by spoken syllables, not classical case endings. Its meters have their own names; mappings to Khalili meters differ between sources, so confirm per poem (**verify**):
  - المسحوب: «مستفعلن مستفعلن فاعلاتن» (one source gives «…فعلن»).
  - الهلالي: close to الطويل (the best-attested pairing).
  - الصخري and other named meters: no reliable mapping. الوافر، الكامل، المضارع، المنسرح and الخفيف are reported absent from modern Najdi verse.
  - المروبع is a stanza form, not a meter.
- Rhyme in Nabati: each بيت usually carries two rhymes (القافيتين): the صدر has one rhyme and the عجز another, both held through the poem. محسن الهزاني is credited with popularising it.
- الشيلة: Nabati verse chanted without instruments (دون معازف) by a منشد with a chorus. Studio layering is the modern commercial style. The منشد is often better known than the poet. The sound of weddings, sport, National Day and social video; it needs a poet and a منشد.
- المحاورة / القلطة: improvised duelling verse between two poets, each answering in the same meter and rhyme, usually within minutes. Leave it to performers.
- العرضة النجدية: the sword dance of two facing rows of men with chanted poetry and drums, inscribed by UNESCO in 2015; central to Founding Day and royal occasions. Regional variants exist in the south (**secondary-only**).

Terms: البيت (line), الصدر (first half), العجز (second half), القافية (rhyme), الروي (rhyme letter), البحر (meter), الوزن (metric correctness), كسر (a metric break), التقطيع العروضي (scansion).

### Cultural standing

- Poets hold high status, and senior figures publish Nabati and vernacular verse: Prince Khalid Al-Faisal («دايم السيف», whose diwan «قصائد نبطية» appeared in 1406H) and Prince Badr bin Abdulmohsen (a pioneer of Saudi vernacular verse, died 4 May 2024; his rights holders give permission) (Saudipedia, below).
- The Council of Ministers named 2023 «عام الشعر العربي»; the Ministry of Culture ran it, closing in Diriyah in December 2023.
- Competitions: «معلقة 45» (Literature, Publishing and Translation Commission; فصيح، نبطي and free verse; broadcast on القناة الثقافية; check whether it is the same programme as the next entry), the Ministry of Culture's «المعلقة», and «شاعر عكاظ» at the Souq Okaz festival in Taif (relaunched 2007). Million's Poet is Emirati (Abu Dhabi), not Saudi.
- Citable historic Nabati poets: حميدان الشويعر، محسن الهزاني، محمد بن لعبون.
- Religious and national themes are serious ground: keep verse on religion, the King, the state or tribes out of humour, parody and commercial puns.
- Tribal and regional pride is a common Nabati theme; in brand content, praise the nation and its people rather than one tribe or region.

### Checking AI-written verse

Evidenced:
- Broken meter: lines rhyme but do not scan in the claimed meter.
- Fabricated or wrong attribution: invented lines credited to real poets, or real lines credited to the wrong one.

Seen in practice (not yet studied):
- Unstable rhyme: the روي drifts between letters, or ـة/ـه/ـا endings are treated as rhyming.
- Mixed forms: Nabati vocabulary in a فصيح poem, or MSA case endings in a Nabati one.
- Cliché stacks: «يا وطني»، «المجد»، «الشموخ»، «العز»، «رايتنا تعانق السماء» in every line with no image of its own.
- English free verse in Arabic dress: short unmetered lines presented as عمودي or Nabati verse. A قصيدة نثر the user asked for is a different case.

When drafting anyway, check by form:
- عمودي: one meter and one روي, both stated, with the scansion given.
- تفعيلة: one repeated foot, stated and scanned; rhyme is free.
- قصيدة نثر: no meter or rhyme check; check imagery, rhythm and register, and do not call it scanned.
- Nabati: one Nabati meter, the صدر and عجز rhymes held, scansion by spoken syllables.

Scansion tools:
- Ashaar (open source, ARBML, فصيح): https://huggingface.co/spaces/arbml/Ashaar. Its meter classifier scored about 94–96% accuracy on held-out lines from its own corpus (with or without diacritics); that is meter classification, not proof that a generated line scans, and the 64% generation figure uses the same classifier with a majority vote. Its analysis diacritizes unvocalized input itself (about 14% character and 48% word diacritization error), so supplying tashkeel still helps.
- adabworld tools (فصيح): https://adabworld.com/tools
- Elyoxe Nabati meter scanner (developer-operated, Gulf Nabati): https://elyoxe.com/en/tools/heritage/nabati-meter/. Its own test of 18 verses put the right meter first 13 times and always in the top three; not independently validated.

A tool result does not replace a human metrical read; Nabati drafts need a poet.

### Finding and checking verse: Qafiyah

Qafiyah (قافية, https://qafiyah.com) is an open-source reference of Arabic poetry: poems with poet, era, meter, rhyme and theme, from جاهلي to معاصر. Code is MIT, data is CC0. It covers فصيح (عمودي and حر) and Nabati: its `nabati` type listed 10,932 poems by 576 poets in October 2026.

- MCP server: https://mcp.qafiyah.com/mcp. If it is connected, use it to search the catalog, pull a poem's exact text and link the poem. Its tools are read-only: `search`, `get_poem`, `get_poet`, `list_poems`, `list_poets`, `list_terms`, `random_poem`, `list_feelings`, `feeling_verses` (verses by feeling). Quote verses exactly as it returns them. If it is not connected, tell the user it exists rather than quoting from memory.
- API: a read-only JSON API (https://api.qafiyah.com/v1/docs) with free keys (https://qafiyah.com/developers), for products that show verse.
- Confirm published attributions against a diwan or the poet's official source, and check copyright for modern and contemporary poets. The catalog is a discovery source. Nabati entries are mostly modern (**inferred**), so check the edition and get permission before publishing them.

### Displaying verse

- Lay each بيت out as two hemistichs side by side, صدر on the right and عجز on the left, with a clear gap; on narrow screens stack the صدر above the عجز and indent the عجز. This is print convention; no web standard defines it.
- Justify each hemistich to a common width. Kashida (ـ) stretching is the traditional way in print and display art; in live web text, prefer layout (CSS grid, or `text-align: justify` per hemistich) so search and copy-paste keep working (`../localization/arabic-ui.md`).
- Add tashkeel to فصيح verse where pronunciation or meter depends on it. Write Nabati in dialect spelling, keeping ق as ق even when said as /g/.
- Credit the poet under the verse: «— [اسم الشاعر]». For a commissioned شيلة, credit the poet and the منشد.

### Copyright

Copyright Law (نظام حقوق المؤلف, published in Umm Al-Qura 25/8/1447H (13 Feb 2026); Royal Decree م/169 of 14/8/1447H), in force 180 days after gazette publication (Art. 61). It replaces the م/41 law of 1424H (Art. 59):
- Economic rights last the author's life plus 50 years (Art. 22).
- Moral rights include attribution (article not retrieved here).
- Quotation (Art. 27): short passages from a lawfully published work may be quoted into another work without permission, for a lawful purpose, only as far as that purpose needs, per custom, with the source and author named. Advertising is not addressed; keep getting permission for modern verse in ads (cautious default).
- Penalties (Art. 47): up to one year's prison and/or a fine up to SAR 1 million for the listed violations; doubled for a repeat within three years (Art. 48).

## Check before delivering

- [ ] Every published poem is real and attributed (checked against a diwan or the poet's official source) or written by a named human poet.
- [ ] Permission is recorded for any poem by a poet who died less than 50 years ago or is living.
- [ ] AI-drafted metered verse is labelled a draft with **[verify meter]**, with form, meter and scansion stated; metered فصيح drafts were run through a scansion tool. A قصيدة نثر is labelled as one.
- [ ] One form per poem; the checks for that form (above) pass.
- [ ] Verse on religion, the King, the state or tribes is serious in tone.

## Sources

Source access check, 24 October 2026: the Asian Ethnology download and Shaqra University page returned 404. Their earlier evidence remains cited here, but the meter-mapping and شيلة-definition claims were not reverified from those pages in this review.

Nabati meter names and mappings vary by source and region; confirm them with the poet. Confirm competition names and seasons before citing them, and read Article 27 of the 2026 Copyright Law before relying on the quotation exception. Full evidence: `research/reports/arabic-ai-slop-and-poetry.md`.

- Year of Arabic Poetry 2023: https://www.aljazeera.net/culture/2023/2/9/احتفاء-بقيمته-المحورية-في-الثقافة ; https://aawsat.com/node/4761411
- Nabati poetry and meters: https://ar.wikipedia.org/wiki/شعر_نبطي ; https://sotor.com/بحور-الشعر-النبطي/ (secondary-only) ; Asian Ethnology: https://asianethnology.org/article/1016/download
- شيلة definition: https://www.su.edu.sa/ar/colleges/college-science-and-humanities-shaqra/%D8%A7%D9%84%D8%B4%D9%8A%D9%84%D8%A9
- العرضة النجدية, UNESCO decision 10.COM: https://ich.unesco.org/en/Decisions/10.COM/10.b.26
- Competitions: https://sabq.org/article/nVFtZ9N ; https://aawsat.com/node/4894851 ; https://www.almowaten.net/?p=1817818
- Qafiyah (فصيح and Nabati reference, API and MCP server): https://qafiyah.com ; https://qafiyah.com/llms.txt ; https://mcp.qafiyah.com/mcp ; poem types: https://api.qafiyah.com/v1/poem-types
- Ashaar paper (meter classification §4.1 Table 2, diacritization §5, generation 64.4% §7.3 Table 7): https://arxiv.org/html/2307.06218v1 ; repository: https://github.com/ARBML/Ashaar ; Fann or Flop (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.1023/ ; instruction-guided Arabic poetry generation (ACL Findings 2026; no comparable meter-breakage rate): https://arxiv.org/abs/2604.27766
- Nabati scanner (self-reported evaluation): https://elyoxe.com/en/tools/heritage/nabati-meter/
- Prince-poets: https://saudipedia.com/خالد-الفيصل ; https://saudipedia.com/بدر-بن-عبدالمحسن
- Copyright Law 2026 (Umm Al-Qura text): https://www.uqn.gov.sa/details?p=28845 ; Council of Ministers decision 560: https://www.uqn.gov.sa/details?p=28844 ; Royal Decree م/169 on the gazette: https://www.uqn.gov.sa/decisions-and-regulations/4000304
- Misattribution: https://doaj.org/article/bb28dadfddc443acaf27a42c9695b7bd ; https://www.aljazeera.net/news/2023/3/28/%d8%b4%d8%a7%d8%b9%d8%b1-%d8%b3%d9%88%d8%b1%d9%8a-%d9%8a%d8%aa%d9%87%d9%85-%d8%b1%d8%b3%d8%a7%d9%84%d8%a9-%d8%a7%d9%84%d8%a5%d9%85%d8%a7%d9%85-%d8%a8%d8%b9%d8%b1%d8%b6
