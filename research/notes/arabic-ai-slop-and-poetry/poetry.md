# Arabic (فصيح) and Saudi Nabati (نبطي) poetry: forms, meters, culture, LLM failures, tools, rights

Research notes for correcting and extending `../../../references/language/poetry.md`. Research date: 2026-10-20. Items marked **[weak]** rest on a single non-authoritative or aggregator source.

## 1. Nabati prosody: meters, Khalili relations, rhyme

### Takeaway
Nabati meters have names, and sources map each one to a Khalili meter. The pairings and the exact feet (تفعيلات) differ between sources, most of all for المسحوب, so the draft's "verify per poem" caution is justified. The two-rhyme convention (separate صدر and عجز rhymes) is well attested. Arabic Wikipedia credits محسن الهزاني with popularising it. Classical فصيح rhymes only the عجز.

### Cited Findings
- **المسحوب** is "the most popular Nabati meter" and spread in the 19th century. Its feet are **«مستفعلن مستفعلن فاعلاتن»** — [Arabic Wikipedia: شعر نبطي](https://ar.wikipedia.org/wiki/شعر_نبطي)
- Sotor gives المسحوب different feet: «مستفعلن مستفعلن فعلن», described as the "sibling" (شقيق) of **السريع** — [Sotor: بحور الشعر النبطي](https://sotor.com/بحور-الشعر-النبطي/) **[weak; conflicts with Wikipedia]**
- Mawdoo3 says المسحوب is sung to the ربابة bow and has two rhymes "that must never meet". It also claims المسحوب makes up about 80% of written Nabati poetry — [Mawdoo3: بحور الشعر النبطي](https://mawdoo3.com/بحور_الشعر_النبطي) **[weak; the 80% figure is unsourced]**
- Al-Jazirah (2005) says الهلالي is longer than المسحوب by one letter, treating المسحوب as the base — [Al-Jazirah, 1 Aug 2005](https://www.al-jazirah.com/2005/20050801/tr4.htm) **[weak]**
- **الهلالي** is linked to **الطويل**: "the Hilali melody (لحن)". Wikipedia also mentions الرجز — [Arabic Wikipedia](https://ar.wikipedia.org/wiki/شعر_نبطي). Sotor names two types of الهلالي. The long type is «فعولن مفاعيلن فعولن مفاعلن» (= الطويل). The short type is «مستفعلن مستفعلن فاعلن فعو» — [Sotor](https://sotor.com/بحور-الشعر-النبطي/)
- Other Sotor pairings **[weak]**:
  - **الصخري**: close to **الوافر**, named after the بني صخر tribe of Syria/Jordan, and common in the 9th century AH.
  - **الحداء**: sibling of **الرجز**.
  - **الزهيري**: «مستفعلن فاعلن مستفعلن فاعلن», sibling of **البسيط**.
  - **الهجيني**: close to السريع/البسيط. Its second hemistich is described with «فاعلاتن».
  - **الرد**: «فاعل فاعل فاعل فا», sibling of المتدارك.
  - **السامري**: no Khalili equivalent given. **الفنون** derives from السامري.
  
  Source: [Sotor](https://sotor.com/بحور-الشعر-النبطي/)
- Sotor states that **المروبع** is a stanza form (four hemistichs used across several meters), not a meter, and that القلطة and العرضة are performance types, not meters — [Sotor](https://sotor.com/بحور-الشعر-النبطي/)
- An Asian Folklore Studies article (1993) says the classical meters **wāfir, kāmil, muḍāriʿ, munsariḥ and khafīf are absent from contemporary Najdi poetry**, and ties this to changes in the dialect's syllable structure. It notes the common view that Najdi Bedouin metrics are quantitative, based on syllable length — [Asian Ethnology article 1016](https://asianethnology.org/article/1016/download). This contradicts Sotor's الصخري ≈ الوافر claim, at least for modern Najd.
- Heikki Palva (Helsinki) writes that "the role of different types of syllable structure in different Bedouin dialects has thus far been overlooked", so Nabati scansion is still debated — cited via search of [alarood site / Palva](https://www.sites.google.com/site/alarood/western-look-nabaty) **[weak; secondary pointer]**
- **Rhyme:** classical Arabic rhymes only the second hemistich. Many later Nabati poems also rhyme the first hemistich, and **محسن الهزاني** is credited with popularising this double rhyme — [Arabic Wikipedia](https://ar.wikipedia.org/wiki/شعر_نبطي)
- **Name:** «النبطي» is traditionally linked to the Nabataeans. Other names in use are الشعر الشعبي and الشعر الفلكلوري (proposed by ابن عقيل الظاهري). The tradition that أبو زيد الهلالي was the first Nabati poet has no scholarly support — [Arabic Wikipedia](https://ar.wikipedia.org/wiki/شعر_نبطي)
- **Key scholarship:**
  - Saad Sowayan, *Nabati Poetry: The Oral Poetry of Arabia* (1985) — [English Wikipedia: Nabati](https://en.wikipedia.org/wiki/Nabati)
  - Clive Holes, *The Nabati Poetry of the United Arab Emirates* (2011) — [English Wikipedia](https://en.wikipedia.org/wiki/Nabati); [Ithaca Press](https://www.ithacapress.co.uk/?p=124)
  - Marcel Kurpershoek, *Oral Poetry and Narratives from Central Arabia*: five volumes, 1994–2005. Volume 5 is *Voices from the Desert*, and Volume 3 covers poets of the Dawāsir tribe — [Brill / De Gruyter](https://www.degruyterbrill.com/document/isbn/9789004520509/html); [NLI record](https://www.nli.org.il/en/books/NNL_ALEPH997010708366505171/NLI); [Quai Branly](https://quaibranly.fr/es/explora-colecciones/base/Bibliography/action/show/notice/000118236-oral-poetry-and-narratives-from-central-arabia-between-nomadism-and-settlement-in-southern-najd-iii-bedouin-poets-of-the-dawasir-tribe)
  - Kurpershoek also translated *Arabian Satire*, the poems of the 18th-century Najdi poet **حميدان الشويعر**, for the Library of Arabic Literature (NYU). He describes the language as "a mixture of Najdi colloquial and very old Arabic" — [ArabLit interview, 2017](https://arablit.org/2017/12/04/on-translating-the-satiric-poems-of-hmedan-al-shwe%CA%BFir-a-unique-view-from-the-pre-wahhabi-najd/); [AramcoWorld 2021](https://www.aramcoworld.com/articles/2021/preserving-arabias-bedouin-poetry)

### Inferences
- The draft's wording ("own meters ... that loosely correspond to Khalili ones; verify per poem") is accurate. If it gives one mapping, use the Wikipedia form: المسحوب = مستفعلن مستفعلن فاعلاتن. Note that some sources give مستفعلن مستفعلن فعلن (≈ السريع). Treat الهلالي ≈ الطويل as the best-attested pairing.
- Do not tell models that الصخري = الوافر as fact. One academic source says الوافر is absent from contemporary Najdi verse.
- Nabati scansion follows dialect pronunciation (for example, clusters at the start of words), so applying Khalili scansion to the written form mechanically will misread lines. This is inferred from the syllable-structure findings.
- «القافيتين» (two rhymes) is the right term to add. The صدر rhyme and the عجز rhyme must differ and each holds through the poem; this follows from Mawdoo3's "two rhymes that must never meet" plus Wikipedia.

### Gaps
- I could not open Sowayan's Arabic book «الشعر النبطي: ذائقة الشعب وسلطة النص», so it is not verified here. Its meter tables are the authoritative source to check.
- I did not find a reliable source for «الطاروق» (the term for a Nabati meter or tune). Leave it out or mark it as unverified.
- I found no authoritative list of العرضة or شيلة tunes (ألحان).

## 2. Forms: شيلات، المحاورة/القلطة، العرضة، Hijazi and southern forms

### Takeaway
The draft's form descriptions are broadly correct. Changes: العرضة النجدية is UNESCO-inscribed (2015), which the draft can state. A شيلة traditionally has no instruments, and its منشد is often better known than its poet. المجرور is Hijazi, centred on Taif. The draft does not cover حميني.

### Cited Findings
- **العرضة النجدية**:
  - Inscribed in **2015 (10.COM)** on UNESCO's Representative List of the Intangible Cultural Heritage of Humanity (ref. 01196), nominated by Saudi Arabia.
  - UNESCO defines it as "a traditional performance combining dance, drumming and chanting poetry", performed at religious holidays, weddings and national events.
  - The men carry light swords and stand in two facing rows. "Males may participate, regardless of social status, age or professional background." Women take part as costume-makers.
  
  Source: [UNESCO ICH decision 10.COM 10.b.26](https://ich.unesco.org/en/Decisions/10.COM/10.b.26)
- Najdi ardah is the most common Saudi variant. Other variants exist in Najran, Asir and Jizan — [English Wikipedia: Ardah](https://wikipedia.com/wiki/Ardah) **[secondary]**
- **المحاورة (القلطة):** an improvised exchange between two poets who answer each other **in the same meter and rhyme**, usually within minutes, before an audience. Related forms:
  - النقائض: satirical exchanges.
  - المشاكاة والمردة: a complaint or request answered in the same meter and rhyme.
  - المخاطبات: a poem that imitates or responds to a known poem.
  
  Source: [Arabic Wikipedia](https://ar.wikipedia.org/wiki/شعر_نبطي)
- **الشيلة**:
  - Shaqra University defines it as a Saudi folk art, "a type of الحداء close to singing", performed with melodies **without musical instruments (دون معازف)** — [Shaqra University page](https://www.su.edu.sa/ar/colleges/college-science-and-humanities-shaqra/%D8%A7%D9%84%D8%B4%D9%8A%D9%84%D8%A9)
  - The منشد leads and a chorus repeats. Many of the poets are unknown while the منشد is prominent. The language is colloquial and aimed at stirring emotion — [Al-Watan](https://www.alwatan.com.sa/article/1072594); [Okaz](https://www.okaz.com.sa/ampArticle/1537837) **[summarised from search snippets]**
  - Critics have objected to some performers using accompanying instruments and costumes seen as foreign to local tradition — [Al-Watan](https://www.alwatan.com.sa/article/1180898) **[weak]**
- **المجرور**:
  - A Hijazi folk art, especially in Taif, Jeddah and Makkah. The people of Taif excelled at it, hence «المجرور الطائفي».
  - A poetic text is sung to drum and طار by a troupe of about 15–20 in two facing rows. The صدر and عجز of a بيت are sung in one breath.
  
  Source: [Mawdoo3: نبذة عن فن المجرور](https://mawdoo3.com/نبذة_عن_فن_المجرور); [Al-Ain](https://al-ain.com/article/ksa-songs-taef-eid); [Saudipedia: ما رقصة المجرور؟](https://saudipedia.com/ما-رقصة-المجرور؟)
- **الينبعاوي** (from Yanbu): a separate art with its own melodies and rhythms, mostly sung to pre-written popular poems — [Saudipedia: الفن الينبعاوي](https://saudipedia.com/ar/الفن-الينبعاوي). No source links it to المجرور.

### Inferences
- The draft should not say a شيلة "needs ... layered vocals and production" as a definition. Modern commercial شيلات do use studio layering and effects, but the traditional definition stresses unaccompanied chanting with a chorus. It should say the voice-only, no-instrument style matters to many conservative listeners. That last point is my inference from the "دون معازف" definition.
- For Hijaz-facing content, المجرور and الينبعاوي are the regional sung-poetry references, not العرضة.

### Gaps
- I did not verify الشعر الحميني or the southern (جنوبي) forms such as لعب and زامل. Nothing was found in my budget, so leave them unspecified or mark them for verification.

## 3. How LLMs fail at Arabic poetry

### Takeaway
No peer-reviewed study I found measures meter-break rates in GPT-4-class models generating Arabic verse, so the draft's "usually breaks the meter" is plausible but not quantified. The evidence that does exist:
- Fann or Flop (EMNLP 2025): frontier models "struggle with poetic understanding".
- Ashaar's dedicated poetry model hits the requested meter only about 64% of the time, judged by a classifier.
- An ACL Findings 2026 dialect poetry paper exists, but I saw no meter numbers from it.

### Cited Findings
- **Fann or Flop** (arXiv 2505.18152; EMNLP 2025 main) is the first benchmark of LLM understanding of Arabic poetry:
  - 6,984 poem–explanation pairs from 12 eras, 21 genres and 31 themes.
  - Models evaluated: GPT-4o, GPT-4o-mini, Gemini 2.5/2.0 Flash, Gemini 1.5 Pro, Fanar-Star, DeepSeek-V3/R1, Llama-3.3-70B, Qwen-3, Aya-Expanse, Jais, ALLaM-7B and AceGPT-v2-70B.
  - Finding: "most models struggle with poetic understanding despite strong results on standard Arabic benchmarks".
  - GPT-4o led BERTScore (0.6410) and interpretive depth (7.52). Gemini 2.5 Flash led entailment (0.7475) and faithfulness (4.25/5).
  - Llama-3.3-70B, ALLaM-7B and AceGPT-v2 "lag significantly". Open models struggle most on pre-Islamic and Umayyad poetry.
  - Prosody is a stated goal, but no separate meter results are reported.
  
  Source: [arXiv HTML](https://arxiv.org/html/2505.18152v1); [ACL Anthology 2025.emnlp-main.1023](https://aclanthology.org/2025.emnlp-main.1023/)
- **Ashaar** (Alyafeai, Al-Shaibani, Ahmed; arXiv 2307.06218, 2023):
  - Meter classification reaches about **95–96% accuracy** (Transformer 96.24% with diacritics, 95.22% without).
  - For generation, they produced 1,500 poems across 15 meters and classified each one's meter. Their character-level GPT matched the requested meter **64.40%** of the time (top-3: 69.40%, top-5: 71.13%). A BPE baseline (Abboushi & Azzeh 2023) scored **56.70%**.
  - Zero-shot diacritization by the generator had "at most a 50% error rate".
  
  Source: [arXiv 2307.06218](https://arxiv.org/abs/2307.06218) (figures from the PDF tables 2 and 7)
- Earlier work: ElOraby et al. (WANLP 2022) tested GPT-J and BERTShared on learning classical meter and rhyme — [ACL Anthology 2022.wanlp-1.6](https://aclanthology.org/2022.wanlp-1.6)
- **Instruction-Guided Poetry Generation in Arabic and Its Dialects** (Sadallah, …, Nakov, Koto; arXiv 2604.27766, April 2026, ACL Findings 2026):
  - Covers MSA plus "various Arabic dialects" across generation, continuation and revision tasks.
  - Uses Gemini 2.5 Flash as judge, with the target meter given to the judge as metadata.
  - The abstract reports no meter-adherence numbers.
  
  Source: [arXiv 2604.27766](https://arxiv.org/abs/2604.27766)
- Related: LLMs generating classical **maqamat** (rhymed prose, سجع) — few-shot prompting improved سجع density most consistently (Morsy & Zirikly, arXiv 2609.28245, Sep 2026) — [Emergent Mind summary](https://www.emergentmind.com/papers/2609.28245)
- **Critics' commentary:** I found only general Arabic academic discussion of "AI poetry" and debate over whether it is imitation or creation:
  - [Al-Quds Al-Arabi: «شعر» الذكاء الاصطناعي: أيّ طبيعة؟](https://www.alquds.co.uk/?p=3657922) (could not load; title only)
  - [Baydaa University journal: الكتابة الشعرية بالذكاء الاصطناعي (Shat GPT)](https://baydaauniv.net/buj/index.php/buj/article/view/829)
  
  I found no named Saudi poet's public critique of ChatGPT meter breaks.

### Inferences
- Use the Ashaar figure carefully. It shows that even a model trained only on Arabic poetry misses the requested meter about a third of the time. A general chat model writing without scansion is unlikely to do better, but that is inference, not measured.
- (Superseded (Oct 2026): this is meter-classification accuracy on Ashaar's test corpus, not broken-verse detection; Ashaar's analysis also diacritizes input itself, and a developer Nabati scanner exists at https://elyoxe.com/en/tools/heritage/nabati-meter/, unvalidated.) Meter classifiers are reliable at about 95% on diacritized فصيح. Detecting meter is much easier than generating it, which supports the draft's "generate, then scan with a tool" workflow.
- Nabati is effectively unbenchmarked. I found no published evaluation of LLM Nabati meter or rhyme.

### Gaps
- No quantified meter-break rate for GPT-4o, Claude, Gemini or ALLaM generating Arabic verse.
- No documented public statement by a named Saudi poet or critic on AI poems. The draft should not claim one.

## 4. Scansion and meter-detection tools

### Takeaway
Free tools exist for فصيح scansion: Ashaar (ARBML, open source, with a Hugging Face demo) and adabworld.com's browser tools. None claims to support Nabati, and every one needs diacritized input for reliable results.

### Cited Findings
- **Ashaar** (github.com/arbml/Ashaar) does meter detection, diacritization, Arudi-form output with pattern mismatches and closest patterns, era and theme classification, and a character-based GPT-2 generator. Demo: **https://huggingface.co/spaces/arbml/Ashaar**. Its examples are classical. Nabati or dialect support is not mentioned, and the licence is not stated in the README — [GitHub arbml/Ashaar](https://github.com/arbml/Ashaar)
- **Qawafi** (ARBML) is a related ARBML poetry-analysis repo — [GitHub arbml/qawafi](https://github.com/arbml/qawafi) (contents not inspected)
- The Ashaar dataset has more than 897k verses filtered to the 16 canonical meters. A GRU trained on it scored about 0.960 on dotted text — [PMC article PMC11868067](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11868067/). **AraPoemBERT** reports 99.03% meter accuracy on more than 2.09M verses — [arXiv 2403.12392](https://arxiv.org/html/2403.12392v1)
- **عالَم الأدب** (adabworld.com/tools) runs in the browser:
  - تقطيع عروضي: diacritized بيت in, arudi writing, feet, بحر and زحافات out.
  - A map of زحافات and علل.
  - كاشف القافية: analyses the روي and the faults of a rhyme.
  - «ميزان القصيدة»: listed as "coming soon".
  
  Nabati support is not stated — [adabworld.com/tools](https://adabworld.com/tools)
- **حوايا (Hawaya)** is an iOS app/archive of Gulf popular and Nabati poetry, a text source rather than a scansion tool — [App Store](https://apps.apple.com/app/id602061130)

### Inferences
- Tell users that tool-based checks cover فصيح only. Nabati drafts need a human poet.
- Tools need diacritized input. Undiacritized model output must be diacritized first, and errors there can make a bad line pass or a good line fail.

### Gaps
- I did not verify «الميزان», «موقع العروض الرقمي» or the Al-Diwan site (aldiwan.net) in this pass. Do not name them without checking.

## 5. Saudi cultural facts

### Takeaway
"2023 = عام الشعر العربي" is confirmed: it was a Council of Ministers decision, and the year closed in Diriyah in December 2023. Two poetry TV competitions are Saudi:
- «المعلقة» (Ministry of Culture), with فصيح, نبطي and نثر categories and 36 poets.
- «معلقة 45» (Literature, Publishing and Translation Commission), broadcast on القناة الثقافية and MBC1.

Million's Poet is from Abu Dhabi (UAE), not Saudi. Souq Okaz in Taif has run «شاعر عكاظ» since 2007.

### Cited Findings
- **Year of Arabic Poetry:**
  - The Saudi Council of Ministers approved naming 2023 «عام الشعر العربي» — [Al Jazeera, 9 Feb 2023](https://www.aljazeera.net/culture/2023/2/9/احتفاء-بقيمته-المحورية-في-الثقافة)
  - The closing ceremony was held at ميادين الدرعية, organised by the Ministry of Culture through the Literature, Publishing and Translation Commission — [Asharq Al-Awsat, 31 Dec 2023](https://aawsat.com/node/4761411); [Sabq](https://sabq.org/article/JvxGoI0)
  - Initiatives:
    - The «أبحاث الشعر العربي» research grant, with six tracks including poetry between فصحى and dialects — [Sabq](https://sabq.org/article/2EJmW2D)
    - The «تجسيد» graphic-design competition — [Al-Yaum tag page](https://www.alyaum.com/tags/الشعر%20العربي)
    - The «رُسُومٌ وطَلَلْ.. جغرافيا القصيدة» event in Diriyah, plus three evenings by Saudi poets — [Okaz](https://www.okaz.com.sa/ampArticle/2151033)
- **«المعلقة»** (Ministry of Culture) combined فصيح, قصيدة النثر and نبطي, with 36 poets across four stages in three sections. Its results drew criticism, including from Dr. عبدالله الغذامي — [Asharq Al-Awsat](https://aawsat.com/node/4894851) **[via search snippet]**
- **Prizes and a fصيح winner:**
  - One edition gave SAR 1,000,000 for 1st, SAR 500,000 for 2nd and SAR 250,000 for 3rd. The Omani poet حسن المطروشي won «شاعر المعلقة» in the فصيح category — [Oman Daily](https://www.omandaily.om/article/1174086) **[weak; snippet only, edition and year unclear]**
- **«معلقة 45»**:
  - Run by the Literature, Publishing and Translation Commission, on القناة الثقافية and MBC1 from 11 December (2023).
  - 36 poets over 11 episodes in three categories: الشعر الحر، النبطي، الفصيح.
  - 6 judges: 3 for فصيح and free verse, 3 for نبطي. It is named after the Hijri year (1445).
  
  Source: [Sabq](https://sabq.org/article/nVFtZ9N); [Sabq](https://sabq.org/article/x4GVDku)
- **«مثايل»** is a Ministry of Culture Nabati poetry competition, now in its 2nd edition, with monthly themes such as «للأخلاق دلايل» — [Al-Sharq, 30 Mar 2025](https://al-sharq.com/article/30/03/2025/الأدب-موضوع-جديد-لقصائد-شعراء-مثايل) **[weak; organiser per snippet]**
- **Souq Okaz / «شاعر عكاظ»**:
  - In the 13th edition, the Saudi poet **محمد إبراهيم يعقوب** won. He is the 5th Saudi among 12 Arab winners since the market relaunched in 2007.
  - 161 entrants from 11 countries, prizes above SAR 2 million.
  - Organised within موسم الطائف with مركز الملك فيصل للبحوث والدراسات الإسلامية.
  
  Source: [Almowaten](https://www.almowaten.net/?p=1817818); [Okaz](https://www.okaz.com.sa/local/na/1652503) **[edition year not confirmed]**
- **Million's Poet** (شاعر المليون) is a Nabati competition held in the UAE (Abu Dhabi) since 2006 and broadcast as reality TV — [English Wikipedia: Nabati](https://en.wikipedia.org/wiki/Nabati)
- Historic Nabati poets:
  - حميدان الشويعر (18th-century Najd), called "maybe the No. 1 poet" of the tradition — [ArabLit](https://arablit.org/2017/12/04/on-translating-the-satiric-poems-of-hmedan-al-shwe%CA%BFir-a-unique-view-from-the-pre-wahhabi-najd/)
  - محسن الهزاني (double-rhyme innovator) — [Arabic Wikipedia](https://ar.wikipedia.org/wiki/شعر_نبطي)
  - ابن لعبون (1790–1831), "Prince of the Nabati Poets" — [English Wikipedia](https://en.wikipedia.org/wiki/Nabati)

### Inferences
- The draft can drop "(verify)" on عام الشعر العربي 2023. Name the competitions as «المعلقة» / «معلقة 45» rather than pointing readers to Million's Poet, which is Emirati.
- Saudi poetry competitions put نبطي and فصيح side by side, which supports the draft's "match form to audience, one form per poem".

### Gaps
- I found no source in this pass confirming Prince Khalid Al-Faisal and Prince Badr bin Abdulmohsen as Nabati poets. Widely known, but **unverified here**.
- The year of «شاعر عكاظ» 13th edition and the 2025–2026 Okaz edition details are not confirmed.
- I found no current 2026 data on Ministry of Culture poetry programmes.

## 6. Copyright, attribution and misattribution

> Superseded (Oct 2026): the م/41 law below was replaced by the 2026 Copyright Law (published in Umm Al-Qura 25/8/1447H (13 Feb 2026); Royal Decree م/169 per secondary sources; Art. 59), in force 180 days after gazette publication (Art. 61). Term life + 50 (Art. 22); quotation of short passages Art. 27; penalties up to one year and/or SAR 1 million (Art. 47), doubled for repeats within three years (Art. 48). Text: [Umm Al-Qura](https://www.uqn.gov.sa/details?p=28845). The Article 15 gap below is closed by Art. 27 of the new law.

### Takeaway
Saudi Copyright Law (Royal Decree م/41, 2 Rajab 1424H / 2003, amended 2018) protects literary works for the author's life plus 50 years. Moral rights include attribution and objecting to alteration, and heirs cannot modify the work. Penalties reach a SAR 250,000 fine and 6 months in prison, doubled for repeat offences. Classical poets are public domain, but poets who died after about 1976 may still be protected. Misattribution of verse to الشافعي is documented.

### Cited Findings
- **Term**:
  - "مدى حياة المؤلف، ولمدة خمسين سنة بعد وفاته".
  - Joint works run from the death of the last surviving author.
  - Works by legal persons or anonymous works get 50 years from first publication.
  - The law applies to works first published, produced, performed or shown in KSA, among others.
  
  Source: [Wikisource scan of the law, p.18 (Art. 18/19)](https://ar.wikisource.org/wiki/صفحة:نظام_حماية_حقوق_المؤلف_بالمملكة_العربية_السعودية.pdf/18); [Saudipedia AR](https://saudipedia.com/نظام-حماية-حقوق-المؤلف-في-السعودية)
- **Legal basis**: Royal Decree م/41 dated 2 Rajab 1424H, amended by Council of Ministers resolution 536 of 19 Shawwal 1439H (3 July 2018), per SAIP as cited by — [Saudipedia AR](https://saudipedia.com/نظام-حماية-حقوق-المؤلف-في-السعودية). The law has 28 articles — [Saudipedia EN](https://saudipedia.com/en/copyright-law-in-saudi-arabia)
- **Moral rights**: the author may attribute the work to themselves, object to any infringement, and decide whether to publish, modify or withdraw it. Heirs receive the rights but cannot modify or delete the work (Art. 11) — [Saudipedia EN](https://saudipedia.com/en/copyright-law-in-saudi-arabia)
- **Penalties**:
  - A warning, or a fine "not exceeding SAR 250,000".
  - Closure of the establishment for up to 2 months, and confiscation of copies.
  - Imprisonment "not exceeding six months".
  - Doubled for repeat offences.
  
  Source: [Saudipedia EN](https://saudipedia.com/en/copyright-law-in-saudi-arabia)
- **Exceptions**: Article 15 sets the lawful uses without permission (such as quotation). I could not retrieve its text; Saudipedia only references it — [Saudipedia EN](https://saudipedia.com/en/copyright-law-in-saudi-arabia)
- **Misattribution**:
  - A 2023 study concludes the famous lines «شكوت إلى وكيع سوء حفظي» "cannot be correctly attributed to الشافعي" and their author is unknown — [DOAJ: مجلة العلوم التربوية والدراسات الإنسانية, Aug 2023](https://doaj.org/article/bb28dadfddc443acaf27a42c9695b7bd)
  - The Syrian poet العرجي (first name not confirmed here) complained that two of his own lines, long circulated on social media as الشافعي's, were used as الشافعي's in the TV series «رسالة الإمام» — [Al Jazeera, 28 Mar 2023](https://www.aljazeera.net/news/2023/3/28/%d8%b4%d8%a7%d8%b9%d8%b1-%d8%b3%d9%88%d8%b1%d9%8a-%d9%8a%d8%aa%d9%87%d9%85-%d8%b1%d8%b3%d8%a7%d9%84%d8%a9-%d8%a7%d9%84%d8%a5%d9%85%d8%a7%d9%85-%d8%a8%d8%b9%d8%b1%d8%b6)
  - Lines attributed to نزار قباني turned out to be by another poet — [Emarat Al Youm, 11 Jul 2023](https://www.emaratalyoum.com/opinion/2023-07-11-1.1765714)

### Inferences
- Rule of thumb for the draft: a poet who died more than 50 years ago (before about 1976) is public domain. Any later poet, including most famous modern Nabati and فصيح poets, needs permission for commercial use such as ads, شيلات or merchandise.
- Moral rights do not expire with the economic rights in this summary. Altering or misattributing even a public-domain line could be argued as infringing the right to attribution, but that is a legal question, not settled here.
- The «رسالة الإمام» case is a strong, citable example for the draft: a Saudi-adjacent mass-media production repeated a social-media misattribution to الشافعي.

### Gaps
- Article 15 text (quotation conditions) not retrieved; laws.boe.gov.sa failed with a TLS error. Check it before advising on quoting in ads.
- I found no specific Saudi rule on quoting poems in advertising beyond the general law.
- I found no SAIP enforcement statistics specific to poetry or lyrics.
- I found no documented case for verse falsely attributed to المتنبي or علي بن أبي طالب, though the pattern is commonly asserted. Keep the names as examples only with a general caveat, or cite the الشافعي case.

## 7. Displaying verse: layout, kashida

### Takeaway
W3C's Arabic layout requirements (alreq) cover kashida and tatweel justification but give no specific poetry layout. The draft's two-column advice reflects common practice, not a cited standard.

### Cited Findings
- **Kashida (alreq §7.2.5)**:
  - "Kashida refers to extending the horizontal connection between joined letters." It is "more flexible than alternative letter shapes and ligatures" with "relatively less effect on the text color than spacing".
  - "Excessive use of kashida or applying very long kashidas results in uneven color."
  - Some fonts need curved kashidas, which need more advanced implementations.
  
  Source: [W3C Arabic & Persian Layout Requirements](https://www.w3.org/TR/alreq/)
- **Tatweel (alreq §7.2.6)**:
  - Tatweel is a character "that has to be in the text or inserted like other characters". It is simpler to implement and useful in constrained (fixed-width) settings, but has a fixed width.
  - For joining control, "it's highly recommended to only use ZWJ" rather than tatweel.
  - alreq mentions "word breaks across poetry verses" only in the joining rules (§4.3.3), with no verse layout model.
  
  Source: [W3C alreq](https://www.w3.org/TR/alreq/)
- In المجرور the صدر and عجز are sung as one unit — [Mawdoo3](https://mawdoo3.com/نبذة_عن_فن_المجرور). This is only background for keeping hemistichs paired.

### Inferences
- The draft's advice is sound: lay out and justify each hemistich, and avoid inserted tatweel (U+0640) in live text. Inserted tatweel changes the characters and breaks search and copy-paste; this follows from alreq's statement that tatweel "has to be in the text".
- Browser support for real kashida justification is limited, which is my inference since alreq is technology-agnostic. CSS grid with two hemistich cells plus `text-align: justify` / `text-align-last: justify` per cell is the practical approach.

### Gaps
- I found no authoritative web typesetting guide for بيت layout (for example from the King Salman Global Academy for Arabic Language or the Ministry of Culture). The two-column layout and indenting the عجز when stacked on mobile are convention, not cited.
