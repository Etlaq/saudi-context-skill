# Lexical, grammatical and structural tells of LLM Arabic and English-to-Arabic translationese

How to read these notes: the patterns are numbered P1 to P40 across all four sections. Each one gives a slop example, a natural rewrite, why it reads as unnatural, and the source. Each pattern also carries an evidence tag:
- **[A] Authority/editorial**: a language academy ruling, a named linguist, a published style guide, or a ministry or editorial-standards publication.
- **[D] Data**: a corpus or detection-paper finding about LLM Arabic.
- **[P] Practitioner/press**: Arabic tech press, blogs and translations of English AI-tells coverage. These are useful but secondary.
- **[W] Weak**: my own inference from editing practice, or English-language AI-tell lists assumed to carry over to Arabic. No Arabic source was found for these. Do not present them as documented.

## Q1. Which English calques do Arabic linguists, editors and translators flag, and what do authorities document?

### Takeaway
The best-documented calques are these: «لعب دورًا» (rejected by majority vote at the Cairo Academy), «تم/يتم + مصدر», «قام بـ + مصدر», «من قِبَل» as the agent of a passive verb, «بشكل/بصورة + صفة» in place of the cognate accusative (المفعول المطلق), «كلما … كلما», «سوف لن», «على الرغم من … إلا أن», «كـ» meaning "as", «أكثر + صفة» in place of the elative, «ضد», «عبر», «طبقًا لـ», «بالنسبة لـ», «بالتالي», English word order, and pronouns placed before their referents. A Saudi Ministry of Culture platform article (2023) explicitly frames most of these as «العربية الأعجمية» produced by translation. No official list from the King Salman Global Academy (مجمع الملك سلمان العالمي للغة العربية) was found.

### Cited Findings

**Framing sources**
- The Saudi Ministry of Culture's «مختبر النقد السعودي» platform ran an article by ياسر الأطرش titled «العربية الأعجمية.. خطيئة لغة الترجمة» (©2023). It argues that the language of translation and the press has weakened the Arabic passive and brought in foreign structures. Concrete items from it appear in P1, P2, P8, P9 and P13 — [MoC/engage.moc.gov.sa](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/)
- An Algerian academic article argues that literal translation, especially in journalism and media, has made contemporary Arabic sentences "simulate" European structures, and that borrowed expressions now pass as standard Arabic: Amina Yahi, "Literary translation and invasion of the intruder in contemporary Arabic", *AL-Lisaniyyat* 26(2), 2020 — [crstdla.dz](https://crstdla.dz/ojs/index.php/allj/article/view/244)
- Al Jazeera Institute's «دليل إلى التحرير الصحفي» (2025) lists «الاعتماد على الترجمة الآلية أو الترجمة من المصادر الأجنبية من دون تدقيق وتكييف» among the common problems in news writing. It also has a section titled «تجنب الحشو», which quotes عارف حجاوي, «اللغة العالية» — [Al Jazeera Institute PDF](https://institute.aljazeera.net/sites/default/files/2025/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A5%D9%84%D9%89%20%D8%A7%D9%84%D8%AA%D8%AD%D8%B1%D9%8A%D8%B1%20%D8%A7%D9%84%D8%B5%D8%AD%D9%81%D9%8A%20web.pdf)
- The King Salman Global Academy lists correcting common lexical and structural errors among its stated aims. I found no published list of calques from the Academy — [Arabic Wikipedia](https://ar.wikipedia.org/wiki/%D9%85%D8%AC%D9%85%D8%B9_%D8%A7%D9%84%D9%85%D9%84%D9%83_%D8%B3%D9%84%D9%85%D8%A7%D9%86_%D8%A7%D9%84%D8%B9%D8%A7%D9%84%D9%85%D9%8A_%D9%84%D9%84%D8%BA%D8%A9_%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9)

**Catalogue: verb and voice calques**

- **P1. «تم/يتم + مصدر» (calque of the English passive "is done / was done")** [A][D]
  - Slop: «تم القبض على المتهم» / «تم حصولي على الدكتوراه» / «يتم تحديث التطبيق تلقائيًا».
  - Rewrite: «قُبض على المتهم» / «نلتُ الدكتوراه» / «يُحدَّث التطبيق تلقائيًا» or «يتحدّث التطبيق تلقائيًا». (Superseded (Oct 2026): «يتحدّث» dropped as ambiguous, since it ordinarily means speaks.)
  - Why: Arabic has a true internal passive. The «تم + verbal noun» periphrasis is wordy and imitates "is being done".
  - Sources: الأطرش, MoC — [link](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/); a translation critique cites «لم يتم، بالطبع، اكتشاف الجرافيتي» as an example of ركاكة — [sudaneseonline](https://sudaneseonline.com/board/490/msg/تأملات-في-ترجمات-1460634596.html).
  - Data: «يتم» and «تم» are in Jais's top-10 content words for Arabic abstracts (يتم 1,242 to 1,204 occurrences). Human abstracts also use «تم» (516), so the tell is frequency, not presence — [Al-Shaibani & Ahmed 2025](https://arxiv.org/abs/2505.23276).

- **P2. «قام بـ + مصدر» as an auxiliary ("did the X-ing")** [A]
  - Slop: «قام بشراء سيارة» / «قمتُ بكتابة الموضوع» / «قامت الأوساط الثقافية بتداول مقال». UI copy: «قم بتحميل التطبيق».
  - Rewrite: «اشترى سيارة» / «كتبتُ الموضوع» / «تداولت الأوساط الثقافية مقالًا» / «حمِّل التطبيق».
  - Why: an empty light verb that adds a word and delays the real verb.
  - Source: الأطرش, MoC — [link](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/). The «قم بـ» imperative in product UI is my extension [W].

- **P3. «من قِبَل» introducing the agent of a passive (the English "by")** [A/P]
  - Slop: «دُوّنت الملاحظات من قِبَل اللجنة» / «أُكلت التفاحة من قبل أحمد».
  - Rewrite: «دوّنت اللجنة الملاحظات» / «أكل أحمد التفاحة».
  - Why: classical Arabic normally drops the agent of a passive verb. If the agent is known, the active voice is used.
  - Sources: محمد حسن يوسف, «أخطاء شائعة في الترجمة العربية» — [saaid.org](https://saaid.org/Minute/89.htm); [e3arabi](https://e3arabi.com/%D8%A7%D9%84%D8%A2%D8%AF%D8%A7%D8%A8/%D9%85%D8%A7-%D9%87%D9%8A-%D8%A3%D8%A8%D8%B1%D8%B2-%D8%A7%D9%84%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D8%A7%D9%84%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%AA%D8%B1%D8%AC%D9%85%D8%A9%D8%9F/) (secondary).
  - Related: replacing «أن يتم تبنّيه» with «أن يتبنّاه شخص» — [memas blog](https://memas.wordpress.com/2014/08/20/%D9%82%D9%88%D8%A7%D8%B9%D8%AF%D8%A7%D9%84%D9%84%D8%BA%D8%A9-%D8%A7%D9%84%D8%A5%D9%86%D9%83%D9%84%D9%8A%D8%B2%D9%8A%D8%A9-%D8%A7%D9%84%D9%82%D9%88%D8%A7%D8%B9%D8%AF-%D8%A7%D9%84%D8%AA%D8%AD/).

- **P4. «لعب دورًا (مهمًا/محوريًا)» ("play a role")** [A, contested]
  - Slop: «تلعب التقنية دورًا محوريًا في…».
  - Rewrite: «أدّت التقنية دورًا…», or better, drop the frame: «بالتقنية صار…» / «أسهمت التقنية في…».
  - Why: «لعب» connotes frivolity and play. The construction is a direct calque of "play a role".
  - Sources:
    - Al-Eqtisadiah (dpa, 2009): «رفض مجمع اللغة العربية في القاهرة بالأكثرية أن يقال: لَعِبَ دورا» — [aleqt](https://www.aleqt.com/2009/11/10/article_299441.html).
    - Translatrain lists «لعب دورا بارزا» → «أدى دورا بارزا» as a phrase translated literally from English — [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).
  - Conflict: the Torjoman dictionary says the Egyptian academy *permitted* it, reading «دورًا» as مفعول مطلق or «لعب» as implying «أدّى» — [torjoman](https://torjoman.com/dictionary/ar/maajim/all/%D9%84%D8%B9%D8%A8%20%D8%AF%D9%88%D8%B1%D8%A7). The two reports may describe different sessions. Treat the phrase as "grammatically defensible but a stock translationese cliché".

- **P5. «سوف لن / سوف لا»** [A]
  - Slop: «سوف لن نتوقف عن التطوير».
  - Rewrite: «لن نتوقف عن التطوير».
  - Why: «سـ» and «سوف» enter only affirmative sentences, and «لن» already negates the future.
  - Source: Diwan al-Arab, «أخطاء لغوية شائعة» (2007) — [diwanalarab](https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html).

- **P6. «تواجد / متواجد» meaning "be present / available"** [A]
  - Slop: «فريقنا متواجد على مدار الساعة».
  - Rewrite: «فريقنا موجود/حاضر على مدار الساعة», or «نردّ عليك على مدار الساعة».
  - Why: «تواجد» classically means "to feign ecstasy" (from «الوجد»).
  - Sources: [diwanalarab](https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html); [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).
  - Note: this is a purist objection. The word is ubiquitous in Gulf usage, so as an *AI* tell it is weak.

- **P7. «اعتبر» meaning "consider"** [A]
  - Slop: «يُعتبر هذا المنتج الأفضل في فئته».
  - Rewrite: «يُعدّ هذا المنتج…».
  - Why: «اعتبر» means "to take a lesson from".
  - Source: [diwanalarab](https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html). Also purist and widespread.

**Catalogue: adverbials, comparatives and prepositions**

- **P8. «بشكل / بصورة / على نحو + صفة» (the English "-ly" adverb)** [A][D]
  - Slop: «سار بشكل حسن» / «يعمل التطبيق بشكل سلس» / «أعلن اليوم وبشكل رسمي».
  - Rewrite: «سار سيرًا حسنًا» / «يعمل التطبيق بسلاسة» / «أعلن رسميًا», or drop the adverb entirely.
  - Why: Arabic expresses manner with the مفعول مطلق, a بـ + مصدر phrase, or a حال.
  - Sources: محمد حسن يوسف — [saaid.org](https://saaid.org/Minute/89.htm). Al Jazeera's 2025 guide uses «أعلن اليوم وبشكل رسمي» in a padding exercise, and separately says «رسميًا» is redundant for a government announcement — [AJ Institute](https://institute.aljazeera.net/sites/default/files/2025/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A5%D9%84%D9%89%20%D8%A7%D9%84%D8%AA%D8%AD%D8%B1%D9%8A%D8%B1%20%D8%A7%D9%84%D8%B5%D8%AD%D9%81%D9%8A%20web.pdf).
  - Data: «بشكل» is in the top-10 content words of OpenAI, ALLaM and Jais abstracts (OpenAI: 1,124) but not in the human top-10 — [Al-Shaibani & Ahmed](https://arxiv.org/abs/2505.23276). In ALHD, GPT-3.5's top tokens lean towards «بشكل», «يمكن», «دون» and «مثل», while humans favour «خلال», «العام» and «مليون» — [Khairallah & Zubiaga 2025](https://www.arxiv.org/pdf/2510.03502). **«بشكل» is the single best data-backed lexical tell.**

- **P9. «أكثر + صفة» in place of أفعل التفضيل** [A]
  - Slop: «تجربة أكثر سلاسة وأكثر أمانًا وأكثر دقة».
  - Rewrite: «تجربة أسلس وأأمن وأدق». Where a form is awkward, use «أشدّ/أعظم + تمييز».
  - Why: a calque of the English "more + adjective". «أكثر» is legitimate only for a rhetorical purpose, as in «أكثر نفيرًا».
  - Source: الأطرش, MoC — [link](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/).

- **P10. «كـ» meaning "as / in my capacity as"** [A]
  - Slop: «نحن كفريق نؤمن…» / «أنا كمصمم…».
  - Rewrite: «نحن فريقَ العمل نؤمن…» / «بصفتي مصممًا…», or just «نؤمن…».
  - Why: the kaf in Arabic means likeness ("like"), not role ("as").
  - Source: الأطرش, MoC — [link](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/).

- **P11. «ضد» ("against")** [A]
  - Slop: «حماية ضد الفيروسات» / «تلقيح ضد الجدري» / «حكم ضد فلان».
  - Rewrite: «حماية من الفيروسات» / «تلقيح من الجدري» / «حكم على فلان».
  - Source: [saaid.org](https://saaid.org/Minute/89.htm).

- **P12. «عبر / من خلال» meaning "via / through"** [A for «عبر»; W for «من خلال»]
  - Slop: «تواصل معنا عبر البريد» / «من خلال هذا المقال سنتعرف على…».
  - Rewrite: «راسلنا بالبريد» / «نعرض في هذا المقال…».
  - Source: «عبر» is called a calque of "via" in [saaid.org](https://saaid.org/Minute/89.htm).
  - Data: «خلال» is extremely frequent in both human and LLM abstracts (top 2 to 5 in all), so it is **not** a clean tell by itself — [Al-Shaibani & Ahmed](https://arxiv.org/abs/2505.23276).
  - I found no authority source condemning «من خلال». Its use as the opening frame of a piece («من خلال هذا المقال») is a practitioner observation [W].

- **P13. «طبقًا لـ» ("according to") and «بالنسبة لـ» ("as for")** [A]
  - Slop: «بالنسبة للأسعار، فقد انخفضت…».
  - Rewrite: «أما الأسعار فقد انخفضت…» / «وفقًا لما ذكرته…».
  - Source: [saaid.org](https://saaid.org/Minute/89.htm).

- **P14. «بالتالي» ("consequently")** [A]
  - Slop: «وبالتالي يمكنك توفير الوقت».
  - Rewrite: «ومن ثَمّ / لذا / وبذلك توفّر وقتك».
  - Why: Diwan al-Arab calls it «شبه جملة ركيكة جداً».
  - Source: [diwanalarab](https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html).

- **P15. «وصل + direct object» (the transitive English "reach")** [A]
  - Slop: «وصل الرياض».
  - Rewrite: «وصل إلى الرياض».
  - Source: [saaid.org](https://saaid.org/Minute/89.htm).

**Catalogue: clause and sentence structure**

- **P16. «كلما … كلما» ("the more … the more")** [A]
  - Slop: «كلما تعمقت في القراءة، كلما زادت حصيلتك».
  - Rewrite: «كلما تعمقت في القراءة زادت حصيلتك».
  - Why: the second «كلما» copies the French and English correlative structure.
  - Source: [diwanalarab](https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html).

- **P17. «على الرغم من … إلا أن» / «بالرغم من»** [A]
  - Slop: «على الرغم من صعوبة السوق، إلا أن الشركة حققت أرباحًا».
  - Rewrite: «حققت الشركة أرباحًا على الرغم من صعوبة السوق», or «مع أن السوق صعبة فقد حققت الشركة أرباحًا».
  - Why: «إلا» is an exceptive particle and has no place after a concessive clause. The concessive clause should follow the main clause.
  - Sources: جابر قميحة, «أخطاء لغوية في الصحف والإذاعة والتلفزيون» — [alukah](https://www.alukah.net/literature_language/11893/83053/) and the [oulama.dz mirror](https://oulama.dz/2017/08/16/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B5%D8%AD%D9%81-%D9%88%D8%A7%D9%84%D8%A5%D8%B0%D8%A7%D8%B9%D8%A9-%D9%88%D8%A7%D9%84%D8%AA%D9%84%D9%81%D8%B2/) (content via search snippet; a full fetch timed out). Translatrain also flags «بالرغم من» → «على الرغم من» — [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).

- **P18. «بما أن» used where «لمّا» belongs** [A]
  - Slop: «بما أننا أنجزنا العمل، علينا إعداد تقرير».
  - Rewrite: «ولمّا كنّا أنجزنا العمل فعلينا إعداد تقرير عنه».
  - Source: [diwanalarab](https://www.diwanalarab.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9-10350.html).

- **P19. Pronoun before its referent / fronted adverbial phrase (English left-dislocation)** [A]
  - Slop: «في تصريح له، قال وزير…» / «بعد اتهامهما… ظهر القائدان».
  - Rewrite: «قال الوزير في تصريح له…» / «ظهر القائدان بعد اتهامهما…».
  - Sources: [saaid.org](https://saaid.org/Minute/89.htm); [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).

- **P20. Subject- or complement-first English word order (nominal sentence where Arabic would start with the verb)** [A]
  - Slop: «الشركة أعلنت اليوم عن إطلاق…».
  - Rewrite: «أعلنت الشركة اليوم إطلاق…».
  - Why: Arabic prose defaults to verb-first order. Fronting should serve emphasis.
  - Source: الأطرش, MoC — [link](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/). The extra «عن» after «أعلن» is my observation [W].

- **P21. Serial comma list with no «و» (or only a final «و»)** [A]
  - Slop: «اشترى كتبًا، أقلامًا، صورًا، ودفاتر».
  - Rewrite: «اشترى كتبًا وأقلامًا وصورًا ودفاتر».
  - Why: Arabic repeats «و» before each coordinated item. An English-style comma list, or a comma before «و» (the Oxford comma), is a translation artifact.
  - Source: [saaid.org](https://saaid.org/Minute/89.htm).

- **P22. Two nouns sharing one genitive («مضافان لمضاف إليه واحد»)** [A]
  - Slop: «تصميم وتطوير التطبيقات» / «كاتب ومترجم النص».
  - Rewrite: «تصميم التطبيقات وتطويرها» / «كاتب النص ومترجمه».
  - Why: a calque of the English "design and development of".
  - Sources: [saaid.org](https://saaid.org/Minute/89.htm); [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).
  - Note: this pattern is extremely common in marketing and service pages.

- **P23. «اجتمع/التقى مع»** [A]
  - Slop: «اجتمع الموظف مع مديره».
  - Rewrite: «اجتمع الموظف ومديره».
  - Why: verbs of mutual action take «و».
  - Source: [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).

- **P24. «الكثيرون / الكثير من» (definite article on an indefinite quantity)** [A]
  - Slop: «يرى الكثيرون أن…».
  - Rewrite: «يرى كثيرون أن…».
  - Source: [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).

- **P25. «الخاص بك / الخاصة بك» for "your"** [W, widely observed]
  - Slop: «أدخل كلمة المرور الخاصة بك لتسجيل الدخول إلى حسابك الخاص».
  - Rewrite: «أدخل كلمة مرورك لتسجيل الدخول إلى حسابك».
  - Why: Arabic marks possession with an attached pronoun. «الخاص بـ» is needed only for disambiguation or contrast.
  - Source: no authority source was found. Dictionaries list «الخاص بك» as a gloss of "your" ([Reverso](https://context.reverso.net/%D8%A7%D9%84%D8%AA%D8%B1%D8%AC%D9%85%D8%A9/%D8%A7%D9%84%D8%A5%D9%86%D8%AC%D9%84%D9%8A%D8%B2%D9%8A%D8%A9-%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9/YOUR)), and that gloss is the likely origin of the habit in software localisation. **Mark as weakly sourced, though high-confidence in practice.**

- **P26. Padding words: «تمامًا/في تمام», «الكامل», «رسميًا», «الأخرى» after «بقية», «أحد … الأساسية»** [A]
  - Slop: «الانقراض الكامل» / «في تمام الساعة العاشرة» / «بقية الدول الأخرى» / «مقاومة الاحتلال هي أحد الحقوق الأساسية للشعوب».
  - Rewrite: «الانقراض» / «الساعة العاشرة» / «بقية الدول» / «مقاومة الاحتلال حقٌّ أساسي للشعوب».
  - Sources: Al Jazeera Institute guide 2025, «تجنب الحشو» — [AJ](https://institute.aljazeera.net/sites/default/files/2025/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A5%D9%84%D9%89%20%D8%A7%D9%84%D8%AA%D8%AD%D8%B1%D9%8A%D8%B1%20%D8%A7%D9%84%D8%B5%D8%AD%D9%81%D9%8A%20web.pdf); [translatrain](https://translatrain.com/%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D9%84%D8%BA%D9%88%D9%8A%D8%A9-%D8%B4%D8%A7%D8%A6%D8%B9%D8%A9/).
  - The construction «هو/هي أحد» is the English "is one of the" [W].

- **P27. Morphological coinages from English affixes** [A]
  - Slop: «بَيْثقافي» (inter-), «دمقرط», «كمتر».
  - Rewrite: «بين الثقافات».
  - Source: الأطرش, MoC — [link](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/). This is rare in LLM output.

### Inferences
- The MoC article, محمد حسن يوسف, Diwan al-Arab and جابر قميحة converge on one core set of calques: «تم», «قام بـ», «من قبل», «بشكل», «أكثر + adj», «كـ», «كلما…كلما», «سوف لن», «رغم…إلا أن», «ضد», «عبر», «بالنسبة لـ», «بالتالي», English word order, and the comma list without «و». These are the calques a Saudi editor is most likely to flag.
- Several items are *purist* objections that Arab academies or the Academy-aligned «معجم الصواب اللغوي» (أحمد مختار عمر) later accepted: «اعتبر», «تواجد», «لعب دورًا», «استلم». As AI tells they are weaker than structural calques. A Goodreads reader note says مختار sometimes records academy approval for items العدناني condemned — [Goodreads](https://www.goodreads.com/author_blog_posts/6187238) (weak source).
- LLM Arabic is fluent enough that hard grammatical errors such as «سوف لن» are rarer than *register* calques: «بشكل», «يتم», «يلعب دورًا», «الخاص بك», «أكثر + adj», «من خلال».

### Gaps
- I could not access the texts of «قل ولا تقل» (مصطفى جواد), «معجم الأخطاء الشائعة» (العدناني) or «العربية الصحيحة» (أحمد مختار عمر) to cite their entry wording. Citations above go through secondary articles.
- No KSGAAL (King Salman Academy) document on calques was found. The Academy's site was not reachable through search.
- No authority source was found for «من خلال», «الخاص بك», «حيث» as a general connective ("where/whereby"), «أخذ بعين الاعتبار», «تحت رعاية», «في نهاية اليوم», overused separate pronouns or the copular «هو». These remain practitioner knowledge [W].
- Cairo Academy's position on «لعب دورًا» is reported in contradictory ways (rejected vs. permitted).

## Q2. What do Arabic NLP papers (2023 to 2026) find distinguishes AI-generated Arabic?

### Takeaway
Arabic detection papers find LLM Arabic has lower lexical diversity. Models overuse the top 1 to 5 content words, their vocabulary drops off sharply in the long tail, and they repeat a narrow set of academic and connective words: «تعزيز», «تسليط الضوء», «أهمية», «بشكل», «يمكن», «تهدف», «تحليل», «يتم». Length depends heavily on the model. Detection is near-perfect in formal academic text and much weaker in social media and news. No dedicated Arabic translationese paper on LLM output was found.

### Cited Findings
- **Al-Shaibani & Ahmed, "The Arabic AI Fingerprint" (arXiv 2505.23276, v2 June 2025; KFUPM, acknowledging SDAIA).** The study covers ALLaM, Jais, Llama and GPT-4 across three generation modes (title-only, title+content, polishing) in academic abstracts and social-media posts — [arXiv](https://arxiv.org/abs/2505.23276):
  - In 40% of cases, human top-frequent words are domain or region specific («العلمي», «الباحث», «الجزائري»). LLM top words exceed 3,000 occurrences, against under 2,000 for human text.
  - All models overuse rank 1 to 5 words, underuse the mid-range (ranks 5 to 20) and show a "substantially steeper" drop in the long tail (ranks 50 to 100).
  - Words recurring in LLM top-10 lists but absent from the human top-10:
    - «تعزيز» (OpenAI 1,427; ALLaM and Llama also)
    - «الضوء», i.e. «تسليط الضوء» (ALLaM 1,838; OpenAI 1,166; Llama)
    - «أهمية» (Llama 2,059; OpenAI 1,373)
    - «بشكل» (OpenAI, ALLaM, Jais)
    - «تهدف/يهدف»
    - «تحليل»
    - «منهجية»
    - «فهم»
    - «يبرز»
    - «يتناول»
    - «التركيز»
    - «يتم» (Jais)
    - «يمكن» (Jais)
    - «لتحقيق» (ALLaM)
    - «المتوقع» (ALLaM)
  - Social media: in polishing mode LLM output was 25% to 72% of human length (Llama averaged 225 words against 867 for humans). Jais's top-10 includes «يمكن», «بشكل» and «يجب», none of which are in the human top-10.
  - BERT detectors: 99.9% F1 for GPT-4 and 99.69% for Jais in academic text, lower on social media.
- **Khairallah & Zubiaga, "ALHD" (arXiv 2510.03502, preprint for *Information Sciences*, Oct 2025; QMUL).** 405K samples; GPT-3.5-turbo, Gemini-2.5-flash and Command-R; news, social and reviews; MSA and dialect — [arXiv PDF](https://www.arxiv.org/pdf/2510.03502):
  - "GPT-3.5-T leans towards connective, adverb, and modality words like «بشكل», «يمكن», «دون», «مثل»." Human text instead favours formal news tokens and numerals («خلال», «العام», «مليون»).
  - Gemini and Command-R put dialect and conversational markers («اللي», «يا», «فيه/فيها») high when asked to imitate social text.
  - Detection is hardest for news, where LLM text "resemble[s] human texts in style".
- **Alshammari, El-Sayed & Elleithy (BDCC, 2024) and Alshammari (Information, 2024):**
  - Off-the-shelf detectors (GPTZero, the OpenAI classifier) perform poorly on Arabic. Diacritics in particular cause human text to be misclassified as AI — [DOAJ/BDCC](https://doaj.org/article/d25ece60f61445af9184c26dad0143db); [MDPI](https://www2.mdpi.com:443/2504-2289/8/3/32); [thesis](https://drepo.sdl.edu.sa/items/1353920e-22b1-41c0-875d-b0dab6073718/full).
  - Al-Shaibani & Ahmed summarise this line as AraELECTRA/XLM-R reaching 98.4% accuracy against GPTZero's 62.7% — [arXiv](https://arxiv.org/abs/2505.23276).
- **Cross-lingual background cited in Al-Shaibani & Ahmed:** Muñoz-Ortiz et al. found humans show "more varied sentence lengths, greater vocabulary diversity…" and stronger negative emotion, while LLM language is more "objective" — [arXiv](https://arxiv.org/abs/2505.23276). This was English news; the Arabic carry-over is assumed.

### Inferences
- Combining P8, P1 and the frequency tables gives data-backed lexical tells for MSA output: «بشكل + adj», «يمكن», «تعزيز», «تسليط الضوء على», «أهمية», «يتم», «تهدف إلى», «يبرز», «فهم أعمق». In practice, density matters more than presence: humans use «خلال» and «تم» heavily too.
- "Low burstiness" (uniform sentence length and narrow vocabulary) is documented in English and implied by the Zipf findings for Arabic. I found no Arabic paper reporting sentence-length variance directly.

### Gaps
- I found no 2023 to 2026 paper specifically on **Arabic translationese features** in LLM or MT output (connective counts, pronoun density, passive rate). The closest are a Biber-style comparison of an English story and its Arabic translation ([EJLE](https://ejle.journals.ekb.eg/article_59158.html)) and an MT post-editing corpus (Zaghouani et al., LREC 2016, [ACL](https://preview.aclanthology.org/menus/L16-1295/)). Neither yields AI-specific numbers.
- No Arabic paper quantified punctuation (em dashes, commas before «و»), emoji or bullet use in LLM Arabic.

## Q3. What do Arabic writers and Gulf commentators say about «كتابة الذكاء الاصطناعي» tells?

### Takeaway
Arabic-language coverage mostly translates English findings (em dashes, "delve", "not just X but Y"). It adds a few Arabic items: «من المهم أن نلاحظ», «كما رأينا», «علاوة على ذلك», «لذلك», «ومع ذلك», «الغوص», «الحيوي», «الشروع», «التفوق», and «ليس فقط … بل». I found **no** citable Arabic or Saudi commentary naming «رحلة», «اكتشف», «عالم», «أطلق العنان», «في عالمنا المتسارع», «حجر الزاوية» or «نسيج» as AI tells. They are presumably calques of English AI-slop words (journey, discover, world/realm, unleash/unlock, fast-paced world, cornerstone, tapestry), but that is an inference.

### Cited Findings

**What the press and blogs say**
- Al Bayan (UAE, c. March 2025) says ChatGPT Arabic is formal and slightly elaborate. Cited stock phrases: «كما رأينا», «من المهم أن نلاحظ», «الغوص في التفاصيل». Cited connectives: «لذلك», «ومع ذلك», «علاوة على ذلك». Overused Arabic words: «الغوص», «الحيوي», «الشروع», «التفوق», attributed to the TechnoPreneurship site — [Al Bayan](https://www.albayan.ae/technology/science-technology/artificial-intelligence/30879).
- Buzzinga (16 Dec 2025) summarises Reddit users' tells in Arabic — [buzzinga](https://buzzinga.ai/%D8%B9%D9%84%D8%A7%D9%85%D8%A7%D8%AA-%D8%AA%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D9%86%D8%B5%D9%88%D8%B5-%D8%A7%D9%84%D9%85%D9%83%D8%AA%D9%88%D8%A8%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7/):
  - em dashes
  - the fake-candour «وبصدق؟»
  - «بدون حشو»
  - strings of short fragments («هذا قوي للغاية. أنت لا تتغير فقط. أنت تتطور»)
  - «ليس كذا، بل كذا» («هذا ليس تذمرًا. إنه تأمل»)
  - over-signposting («أولًا», «ثانيًا», «النقطة الأساسية هي»)
  - generic engagement bait («أنا فضولي لمعرفة ما يفكر فيه الآخرون»)
- AIDalil (updated Nov 2025) translates a Washington Post analysis of 328,744 GPT-4o messages (mostly English). It covers em dashes in over half of responses, the emoji ✅ 🧠 🔹, «ليس فقط X، بل Y», and the words delve, ensure, crucial, core and modern — [aidalil](https://aidalil.com/%D9%83%D9%8A%D9%81-%D8%AA%D9%83%D8%AA%D8%B4%D9%81-%D9%83%D8%AA%D8%A7%D8%A8%D8%A9-chatgpt/).
- Al-Jarida (Kuwait, 18 Aug 2025), via dpa and Roger Kreuz in *The Conversation*: punctuation is "excessive" and vocabulary "rare" — [Al-Jarida](https://www.aljarida.com/article/106390).
- Akhbar al-Sabah, citing BBC: em-dash use has doubled since 2023, and no single sign is conclusive — see the search summary of [akhbaralsabah](https://www.akhbaralsabah.com/article23493.htm) (not fetched).
- studyshoot: the same transition words and openers repeat in every paragraph, with sentences of similar length and structure — [studyshoot](https://studyshoot.com/chatgpt-texts-with-a-human-tone/) (search summary only).
- A low-reliability opinion piece, duplicated across unrelated domains, says ChatGPT Arabic is grammatical but follows English logic and "translated thought patterns" — [example](https://m.fightcancer.org/article-125). **Weak.**
- Wamda (June 2026) argues that generative AI has largely solved producing "sound and natural" Arabic and that trust, not fluency, is now the problem. This is a counterpoint to the "AI Arabic is ركيك" narrative — [Wamda](https://www.wamda.com/2026/06/arabic-ai-trust-problem-language-problem-arabic).

**Catalogue: AI-flavoured vocabulary and templates**

- **P28. «من المهم أن نلاحظ / تجدر الإشارة إلى أن / كما رأينا»** [P]
  - Slop: «من المهم أن نلاحظ أن الأسعار قد ترتفع».
  - Rewrite: «قد ترتفع الأسعار», i.e. state the point.
  - Why: an empty meta-commentary frame (English "It's important to note").
  - Source: [Al Bayan](https://www.albayan.ae/technology/science-technology/artificial-intelligence/30879). For «تجدر الإشارة» I found no AI-specific source; it is an old journalistic cliché [W].

- **P29. «الغوص في (أعماق)…» ("delve into")** [P]
  - Slop: «دعونا نغوص في عالم التسويق الرقمي».
  - Rewrite: «نشرح هنا أساسيات التسويق الرقمي».
  - Source: [Al Bayan](https://www.albayan.ae/technology/science-technology/artificial-intelligence/30879).

- **P30. «تعزيز / تسليط الضوء على / يبرز / أهمية» density** [D]
  - Slop: «تهدف هذه المبادرة إلى تعزيز الوعي وتسليط الضوء على أهمية الاستدامة».
  - Rewrite: «تريد المبادرة أن يعرف الناس كيف…», with concrete verbs and specifics.
  - Source: [Al-Shaibani & Ahmed](https://arxiv.org/abs/2505.23276) frequency tables.

- **P31. Elevated "vital/pivotal" adjectives: «الحيوي», «المحوري», «الجوهري», «بالغ الأهمية»** [P/W]
  - Slop: «دور حيوي ومحوري في تعزيز…».
  - Rewrite: drop the adjective, or quantify the claim.
  - Source: «الحيوي» is listed by [Al Bayan](https://www.albayan.ae/technology/science-technology/artificial-intelligence/30879). «محوري/جوهري» are inferred from English "crucial/pivotal" lists [W].

- **P32. «ليس مجرد … بل …» / «ليس فقط … بل … أيضًا»** [P]
  - Slop: «هذا التطبيق ليس مجرد أداة، بل رفيقك اليومي».
  - Rewrite: «يذكّرك التطبيق بمواعيدك ويرتب مهامك».
  - Why: a contrastive reframe that is a known GPT signature.
  - Sources: [buzzinga](https://buzzinga.ai/%D8%B9%D9%84%D8%A7%D9%85%D8%A7%D8%AA-%D8%AA%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D9%86%D8%B5%D9%88%D8%B5-%D8%A7%D9%84%D9%85%D9%83%D8%AA%D9%88%D8%A8%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7/); [aidalil](https://aidalil.com/%D9%83%D9%8A%D9%81-%D8%AA%D9%83%D8%AA%D8%B4%D9%81-%D9%83%D8%AA%D8%A7%D8%A8%D8%A9-chatgpt/); [Pangram Arabic page](https://www.pangram.com/ar/signs-of-ai-writing) (vendor).

- **P33. Marketing-epic vocabulary: «رحلة», «انطلق في رحلة», «اكتشف», «عالم (التقنية/الجمال)», «أطلق العنان لـ», «في عالمنا المتسارع», «حجر الزاوية», «نسيج», «آفاق جديدة», «ارتقِ بـ»** [W]
  - Slop: «انطلق في رحلة لاكتشاف عالم القهوة المختصة وأطلق العنان لشغفك».
  - Rewrite: «جرّب ثلاث محاصيل إثيوبية هذا الشهر».
  - Why: these look like calques of English AI-slop words (journey, discover, world/realm, unleash/unlock, fast-paced world, cornerstone, tapestry, elevate).
  - Source: **none found in Arabic**. Searches for these exact phrases as AI tells returned nothing citable. Include only as clearly labelled practitioner inference.

- **P34. «في الختام / ختامًا / خلاصة القول» summary paragraph, and connective stacking («علاوة على ذلك», «بالإضافة إلى ذلك», «ومع ذلك»)** [P]
  - Slop: a final paragraph opening «في الختام، يمكن القول إن…» that restates the intro.
  - Rewrite: end on the last concrete point or a call to action.
  - Sources: [Al Bayan](https://www.albayan.ae/technology/science-technology/artificial-intelligence/30879) for the connectives; [humbot](https://humbot.ai/ar/hub/humanize-ai/how-to-make-chatgpt-sound-more-human) (vendor, weak) for «في الختام».

### Inferences
- The Arabic AI-tell discourse is young and largely imported. The genuinely Arabic-specific signals are the calques in Q1 plus the data-backed academic vocabulary in Q2.
- For Saudi readers, combining MSA marketing-epic vocabulary with English calques is a double tell: it reads neither as Saudi colloquial nor as good فصحى.

### Gaps
- I found no X threads, Thmanyah (ثمانية) pieces or Saudi op-eds that could be cited, and no posts from r/arabs or r/learnarabic surfaced. Search engines index Arabic X content poorly.
- The Al Arabiya interview with الذكير on literal-translation errors (2022, Saudi) returned HTTP 403 — [link](https://www.alarabiya.net/saudi-today/2022/01/29/%D8%A7%D9%84%D8%B0%D9%83%D9%8A%D8%B1-%D9%84%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9-%D9%86%D8%AA-%D8%A3%D8%AE%D8%B7%D8%A7%D8%A1-%D8%A7%D9%84%D8%AA%D8%B1%D8%AC%D9%85%D8%A9-%D8%A7%D9%84%D8%AD%D8%B1%D9%81%D9%8A%D8%A9-%D8%A3%D8%B5%D8%A8%D8%AD%D8%AA-%D9%85%D8%AF%D8%B9%D8%A7%D8%A9-%D9%84%D9%84%D8%B3%D8%AE%D8%B1%D9%8A%D8%A9). Its title is «أخطاء الترجمة الحرفية أصبحت مدعاة للسخرية».

## Q4. Discourse tells: rhetorical openers, triads, uniform paragraphs, «في الختام», emoji bullets, bolded lead words

### Takeaway
Structural tells are documented almost entirely in English-sourced material translated into Arabic: em dashes, emoji bullets, signposting, contrast reframes, short-fragment cadence, engagement bait and closing summaries. They apply to Arabic output because the models reuse the same templates. I found no Arabic-specific study.

### Cited Findings and catalogue
- **P35. Em dash (—) as a clause separator** [P]
  - Slop: «التقنية — كما نعلم — تغيّر كل شيء».
  - Rewrite: use commas, or «، إذ…».
  - Why: Arabic typographic convention rarely uses the em dash for parentheticals. Washington Post data via Arabic press: it appears in over half of GPT-4o responses.
  - Sources: [aidalil](https://aidalil.com/%D9%83%D9%8A%D9%81-%D8%AA%D9%83%D8%AA%D8%B4%D9%81-%D9%83%D8%AA%D8%A7%D8%A8%D8%A9-chatgpt/); [Al-Jarida](https://www.aljarida.com/article/106390).
- **P36. Emoji bullets (✅ 🔹 🧠 🚀) and bolded lead words in every bullet** [P for emoji; W for bolding]
  - Source: [aidalil](https://aidalil.com/%D9%83%D9%8A%D9%81-%D8%AA%D9%83%D8%AA%D8%B4%D9%81-%D9%83%D8%AA%D8%A7%D8%A8%D8%A9-chatgpt/).
  - Rewrite: use prose or plain lists, and bold only where scanning truly helps.
- **P37. Over-signposting («أولًا… ثانيًا… النقطة الأساسية هي…»)** [P]
  - Source: [buzzinga](https://buzzinga.ai/%D8%B9%D9%84%D8%A7%D9%85%D8%A7%D8%AA-%D8%AA%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D9%86%D8%B5%D9%88%D8%B5-%D8%A7%D9%84%D9%85%D9%83%D8%AA%D9%88%D8%A8%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7/).
- **P38. Short dramatic fragments and fake candour («وبصدق؟», «بدون حشو», «لن أكذب»)** [P]
  - Source: [buzzinga](https://buzzinga.ai/%D8%B9%D9%84%D8%A7%D9%85%D8%A7%D8%AA-%D8%AA%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D9%86%D8%B5%D9%88%D8%B5-%D8%A7%D9%84%D9%85%D9%83%D8%AA%D9%88%D8%A8%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7/).
- **P39. Uniform paragraphs, with the same opener and transition in each paragraph and similar sentence lengths** [P][D-adjacent]
  - Sources: [studyshoot](https://studyshoot.com/chatgpt-texts-with-a-human-tone/) (search summary). Human text has "more varied sentence lengths" (Muñoz-Ortiz, cited in [Al-Shaibani & Ahmed](https://arxiv.org/abs/2505.23276)).
- **P40. Rhetorical-question opener («هل تساءلت يومًا…؟», «هل تعلم أن…؟») and tricolon lists of three abstract nouns («الابتكار والتميز والاستدامة»)** [W]
  - Source: no Arabic source found. These come from English AI-tell lists (the [Pangram](https://www.pangram.com/ar/signs-of-ai-writing) Arabic page lists triads and the "not only X but also Y" construction).
- **Engagement-bait closer («شاركنا رأيك في التعليقات»)** [P]
  - Source: [buzzinga](https://buzzinga.ai/%D8%B9%D9%84%D8%A7%D9%85%D8%A7%D8%AA-%D8%AA%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D9%86%D8%B5%D9%88%D8%B5-%D8%A7%D9%84%D9%85%D9%83%D8%AA%D9%88%D8%A8%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7/).
- **Caveat** repeated by several sources: no single marker proves AI authorship. Clusters matter — [Pangram AR](https://www.pangram.com/ar/signs-of-ai-writing); [buzzinga](https://buzzinga.ai/%D8%B9%D9%84%D8%A7%D9%85%D8%A7%D8%AA-%D8%AA%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D9%86%D8%B5%D9%88%D8%B5-%D8%A7%D9%84%D9%85%D9%83%D8%AA%D9%88%D8%A8%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7/).

### Inferences
- A practical checklist for a Saudi-context skill should weight tells by evidence:
  1. **Strong:** authority-flagged calques (P1 to P5, P8 to P10, P16, P17, P19 to P22) and data-backed density words («بشكل», «تعزيز», «تسليط الضوء», «أهمية», «يمكن», «يتم»).
  2. **Medium:** imported discourse tells (P32, P34 to P39).
  3. **Weak:** epic marketing vocabulary (P33) and rhetorical-question or triad openers (P40). They are plausible but have no Arabic source.
- Some items common in AI Arabic are also normal in Gulf or Arab news prose («خلال», «تم», «تواجد», «اعتبر»). Flagging them alone would produce false positives against human writers.

### Gaps
- I found no Arabic data on the frequency of emoji bullets, bold lead words, triads or rhetorical-question openers in LLM Arabic output.
- I did not verify whether Arabic models such as ALLaM and Jais share GPT's discourse templates. Al-Shaibani & Ahmed show each model has a distinct lexical signature, with at least four unique top words per model except OpenAI, so the tells may differ by model.
- These items from the brief remain unsourced: «سوف» overuse (as opposed to «سوف لن»), «حيث» as an all-purpose connective, «أخذ بعين الاعتبار», «تحت رعاية», «في نهاية اليوم», «إضافة إلى», overused separate pronouns, and the copular «هو». All are plausible calques, but none is documented in the sources I could reach.
