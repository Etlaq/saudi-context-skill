# Saudi/Gulf-specific failures of AI-generated and machine-translated Arabic

Scope: KSA focus, 2022–2026. Research run 2026-10-20, 16 tool calls. Legend: **[weak]** = vendor blog, single anecdote, or not independently verified. **[unsourced]** = researcher's own linguistic knowledge, not backed by a source found in this run. The report writer should treat [unsourced] items as hypotheses to state carefully, or drop them.

## Q1. How do LLMs handle Saudi/Gulf dialect (leakage, over-correction, stereotyping), and what do benchmarks show?

### Takeaway
Every Saudi-specific benchmark from 2025–2026 finds Saudi dialect competence weak. Frontier models score about 43–53% on an expert rubric (Beyond Fluency, 2026), and open Arabic models score 39–50% on multiple-choice Saudi dialect items (Absher). The main failures are register distortion and flattened pragmatics, a fallback to MSA or a "formal hybrid", a bias toward urban Riyadh/Jeddah, and very poor coverage of Southern and Eastern dialects. Leakage of named Egyptian or Levantine forms into Saudi output is widely assumed by practitioners, but I found no paper that quantifies it.

### Cited Findings
- **Beyond Fluency (arXiv 2608.29990, Aug 2026).** Built from 31 expert-written Saudi dialect prompts covering idiomatic, pragmatic, lexical and cultural phenomena, each with expert ground truth, and scored on a rubric that subtracts points for errors the model introduces. It tested Claude Opus 5, Gemini 3.7, GPT-5.6 and Kimi K3. The 124 evaluations produced 466 error instances. Macro-averages fall between 42.7% and 53.1%, no model passes 55%, and every model scored below zero on at least one prompt. The commonest error was "Ambiguous Framing" (37.3% of errors), with hallucination at 11.2%. The authors say models fail "less by stating falsehoods than by distorting register and flattening pragmatic nuance" and that Saudi dialectal competence "remains broadly unsolved". They also argue that standard benchmarks reward MSA fluency and do not measure dialect competence. — [arXiv 2608.29990](https://arxiv.org/abs/2608.29990v1) (abstract only; the error taxonomy details were not read)
- **Absher benchmark (arXiv 2507.10216; Alexandria Engineering Journal).** About 18,564 multiple-choice and true/false questions built from Saudi words, phrases and proverbs across five regions. Average accuracy: Qwen2.5-7B 50.35%, Mistral-7B 45.93%, ALLaM-7B 43.78%, LLaMA-3-8B 43.34%, Jais-13B 42.14%, AceGPT-7B 38.88%. Chance is 25% for four-option items and 50% for true/false. ALLaM did best on proverbs (48.74%, and 60% on cultural interpretation). Jais and AceGPT read some proverbs literally where ALLaM chose the metaphorical meaning. — [arXiv 2507.10216v2](https://arxiv.org/html/2507.10216v2); [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1110016825012487)
- **Absher failure modes.** Southern and Eastern content was hardest, and all six models failed a Southern proverb fill-in item. On an item that belonged to Al-Qassim, models defaulted to Riyadh or Jeddah, which the authors call "urban-centric bias". The paper has no dialect-confusion matrix. It also contains small internal inconsistencies, such as text and table disagreeing on Qwen's true/false score. — [arXiv 2507.10216v2](https://arxiv.org/html/2507.10216v2)
- **SaudiCulture (arXiv 2503.17485).** Tested GPT-4, Llama 3.3, FANAR, Jais and AceGPT on Saudi culture across five regions and on general questions. All models showed "significant performance declines" on highly specialized or region-specific questions, with the steepest drops on items with multiple correct answers. — [arXiv 2503.17485](https://arxiv.org/abs/2503.17485)
- **ALLaM-34B via HUMAIN Chat (Nacar, arXiv 2508.17378, Aug 2025).** Najdi, Hijazi and Egyptian each scored about 3.8/5, Moroccan 3.3 and Levantine 2.73. Failure modes:
  - Hijazi prompts got long MSA "news bulletin" answers.
  - Answers often landed in a "formal hybrid" register.
  - A Najdi weather question got an English answer ("The weather in Riyadh today is mostly sunny…").
  - The author says this drift "reduces cultural authenticity".

  Limitations: only 23 prompts, scoring by LLM judges, and the paper describes the dialect category inconsistently. — [arXiv 2508.17378 (HTML)](https://arxiv.org/html/2508.17378)
- **AraDiCE (COLING 2025).** Benchmarks Gulf, Egyptian and Levantine dialects plus cultural knowledge. Arabic-specific models (Jais, AceGPT) beat multilingual models on dialect tasks, but "significant challenges persist in dialect identification, generation, and translation". — [ACL Anthology](https://aclanthology.org/2025.coling-main.283/); [arXiv 2409.11404](https://arxiv.org/abs/2409.11404)
- **DialectalArabicMMLU.** Argues that earlier benchmarks treat dialects as secondary to MSA and builds a parallel dialect benchmark. It tests understanding, not generation. — [arXiv 2510.27543](https://arxiv.org/html/2510.27543v1)
- **Prestige bias within a dialect group (2026).** LLMs judge Sa'idi Egyptian features less acceptable than Cairene and do worse on MMLU with Sa'idi input. This is Egyptian-only evidence, but it supports the general claim that LLMs favour the prestige or urban variety. — [arXiv 2609.23955](https://arxiv.org/abs/2609.23955)
- **Speech/ASR, SADA corpus.** NVIDIA says its ASR model's error rate on a Najdi + Hijazi test fell from 55.05% to 29.96% after training on SDAIA/SBA's «صدى» (SADA) dataset, while MSA WER improved slightly (12.67% to 11.41%). One Arabic outlet noted these are company figures it could not verify. This is speech recognition, not text generation. — [Sra7h](https://www.sra7h.com/%D8%A5%D9%86%D9%81%D9%8A%D8%AF%D9%8A%D8%A7-%D8%AA%D8%B3%D8%AA%D8%AE%D8%AF%D9%85-%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%B5%D8%AF%D9%89-%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9/); [Jawlah](https://jawlah.co/65672) **[weak: vendor-reported]**
- **Practitioner view.** Saudi readers understand Egyptian dialect easily but notice "immediately that it was not written for them". In trust-led categories (clinics, legal, real estate, finance) the source says this "costs the sale". For Saudi copy, the source suggests the safest register is "clean modern standard Arabic carrying Saudi vocabulary". Saudi-targeted dialect copy should pick Najdi (Riyadh) or Hijazi (Jeddah/Makkah). — probably [aelaany.com](https://aelaany.com/blog/digital-marketing-in-saudi-arabia/) (Najdi/Hijazi advice possibly [Saudisoft](https://localization.saudisoft.com/arabic-dialects-business-guide/)); the search summary did not say which page each quote came from, so verify before citing **[weak: vendor blogs, attribution uncertain]**
- **Saudi creators.** TikTok carries a genre of "how to make ChatGPT talk Saudi" tutorials and Saudi-accent roast prompts, which suggests users find the default output not Saudi. — [TikTok discover page](https://www.tiktok.com/discover/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82-chatgpt-%D9%83%D9%8A%D9%81-%D8%A7%D8%AE%D9%84%D9%8A%D9%87-%D9%8A%D8%AA%D9%83%D9%84%D9%85-%D8%B3%D8%B9%D9%88%D8%AF%D9%8A) **[weak: aggregator page, content not verified]**

### Inferences
- Across all sources, the most consistent failure is not wrong slang. It is register: models fall back to MSA, a formal hybrid, or English when asked for Saudi dialect, and they lose pragmatic nuance. A Saudi-context skill should treat register control as the main problem and lexical leakage as secondary.
- Urban-centric bias in comprehension (Absher) plausibly carries over to generation. "Saudi dialect" from an LLM will probably be a flattened, Riyadh-flavoured white dialect («بيضاء») with no Southern, Eastern or Northern texture. Prompts should name the region or ask for neutral Saudi «بيضاء». [unsourced: "white" / «بيضاء» as a register label is not documented in any source reached.]
- **[unsourced]** Leakage markers to flag, with Saudi equivalents:
  - Egyptian «عايز/عاوز» → Saudi «أبغى/أبي/ودّي»
  - «مش» → «مو/مب»
  - «إزاي» → «كيف»
  - «دلوقتي» → «الحين/ذحين»
  - «كده» → «كذا»
  - future «هـ» (Egyptian/Levantine-flavoured) → «بـ/راح»; note that «حـ» is genuine Hijazi (e.g. «حنرسلك»), not a leak — do not flag it
  - Levantine «هيك» → «كذا»
  - «شو» → «وش/إيش»
  - «هلق/هلأ» → «الحين»
  - «كتير» → «مرة/وايد» (note: «وايد» is more Kuwaiti/Emirati/Eastern than Najdi)
  - «منيح» → «زين»
  - The «اتـ» passive (e.g. «اتعمل») is Egyptian/Levantine. Saudi uses «انـ» or «تـ» forms (e.g. «انسوى/تسوّى»).
- **[unsourced]** Over-correction risk: models often reach for Kuwaiti/Emirati markers («وايد»، «شلونك»، «جي» for «كذا»، «ﭼ») when asked for "Gulf", which reads as non-Saudi to Najdi/Hijazi readers. Over-use of Bedouin or Najdi poetic vocabulary («يا بعد حيي»، «ابشر بعزك» in every line) reads as caricature. No empirical paper was found on this. It is practitioner folk knowledge.

### Gaps
- I found no paper that quantifies Egyptian or Levantine lexical leakage in LLM output requested as Saudi. AraDiCE and Absher do not report confusion matrices.
- I did not retrieve NADI 2023–2025 shared-task results on Saudi/Gulf identification, or SADA text-generation results.
- I did not read the full Beyond Fluency error taxonomy beyond the abstract (nine categories, including "Ambiguous Framing" and hallucination).
- I found no documented examples of "invented Saudi slang" or Bedouin caricature in LLM output. Such examples are anecdotal only.

## Q2. Formality errors (honorifics, «عزيزي العميل», «حضرتك», MSA vs casual)

### Takeaway
Sources agree that MSA reads as "academic and impersonal" in Saudi consumer marketing, while Saudi users read official, authoritative language as a trust signal. The register has to match the channel: dialect or light-MSA with Saudi vocabulary for social and ads, formal MSA for government, legal and finance. I found no sourced discussion of «عزيزي العميل» or «حضرتك» as AI calques. Those points rest on unsourced expertise.

### Cited Findings
- MSA "can feel emotionally distant in consumer products". "In Saudi Arabia, brand authority and official-sounding language build trust", compared with social proof in Egypt and warmth in Jordan. Gulf directness drives push-notification opens but "may feel aggressive in the Levant". Careem built Khaleeji-level localization, and talabat ran separate copy decks per Gulf market. — [Nemer Al-Qarout (webook.com), Product-Led Alliance, Jun 2026](https://www.productledalliance.com/3-ways-product-teams-get-arabic-localization-wrong/)
- **Anecdote.** A Saudi campaign in pure MSA was "flawless" grammatically but felt "academic and impersonal" and got lukewarm engagement. A Gulf Arabic follow-up "performed significantly better". — from one of these localization-vendor pages; the search summary did not say which page, so verify before citing: [Teck Language Solutions](https://www.teck-translations.com/arabic-translation-is-never-one-size-fits-all/), [Lingoservice](https://lingoservice.com/blog/arabic-dialects-why-translator-dialect-matters), [Tomedes](https://www.tomedes.com/translator-hub/arabic-dialect-translation) **[weak: unnamed case, vendor, attribution uncertain]**
- Saudi columnist Zainab Hawsawi (Okaz, 18 Dec 2024) reviewed an English press release translated with AI. She found it "grammatically correct but did not reflect the cultural meaning" and called it «ركيك». She also stresses the need for human review in newsrooms. — [Okaz](https://www.okaz.com.sa/articles/authors/2176377)
- **Saudi details that MT/LLM copy misses:** «جوال» rather than "mobile"; "White Friday" rather than Black Friday; prices shown in SAR including 15% VAT; Mada and Tabby at checkout. — [aelaany.com](https://aelaany.com/blog/digital-marketing-in-saudi-arabia/) **[weak: vendor blog]**

### Inferences
- **[unsourced]** «حضرتك» is Egyptian (and Levantine) polite address and reads as non-Saudi. Saudi polite address uses «أنت» with honorific phrases such as «الله يحييك»، «أبشر»، «طال عمرك» (the last is older and deferential, risky in brand copy), or MSA «سعادتكم/حضراتكم» only in very formal letters.
- **[unsourced]** «عزيزي العميل» is a calque of "Dear Customer" and very common in Saudi SMS and bank messages, so it is not wrong. But it is generic, masculine-default and stiff. Saudi brands often use «عميلنا العزيز» or open with the name, or with «حيّاك» / «أهلاً» in casual brands.
- **[unsourced]** The opposite error, too casual in government text: Saudi government platforms (Absher, Tawakkalna, Nafath) use concise formal MSA, and dialect there reads as unprofessional. Some government social accounts do use light dialect.

### Gaps
- I found no Arabic news or X thread that specifically criticizes «عزيزي العميل» or «حضرتك» in AI copy. The Arabic search returned only translation-tool marketing.
- I found no corpus study of honorific use in Saudi brand copy.

## Q3. Gender defaults in addressing users

### Takeaway
The masculine generic is the norm in Arabic and in AI/MT output. Research shows it disadvantages women, for example in job ads. Product precedents for feminine options exist, such as an "Arabic (feminine)" language setting reported at Twitter and Aramex, but I found no sourced data on what Saudi apps actually do.

### Cited Findings
- Masculine generics "symbolically construct men as the standard category of reference" in Saudi university online discourse. — [Tandfonline 2025](https://www.tandfonline.com/doi/full/10.1080/23311983.2025.2539718)
- In a hiring simulation, Arabic masculine-gendered job ads hurt evaluations of women applicants. The authors recommend gender-inclusive language in formal Arabic. — [Soliman et al., EJSP](https://onlinelibrary.wiley.com/doi/10.1002/ejsp.70055?af=R)
- Because of grammatical gender, feminization (adding feminine forms) is the main inclusive strategy, and it is more visible than neutralization. Twitter and Aramex reportedly offered an "Arabic (feminine)" UI language. — [Arabic for Nerds](https://arabic-for-nerds.com/guest-articles/is-arabic-a-gender-inclusive-language/) **[weak: secondary blog]**
- The User-Aware Arabic Gender Rewriter (a research tool) rewrites text into masculine or feminine forms for the speaker and the addressee. — [ACL Anthology 2023](https://aclanthology.org/2023.gitt-1.1/)
- Okaz columnist Hawsawi named gender agreement as a key reason an AI-translated press release read badly. — [Okaz](https://www.okaz.com.sa/articles/authors/2176377)

### Inferences
- **[unsourced]** Observed Saudi practice:
  - Imperative-free or nominal phrasing avoids gender: «تسجيل الدخول» rather than «سجّل دخولك»; «إدخال رقم الجوال» rather than «أدخل»; «تم الحفظ».
  - Slash forms («سجّل/ي»، «عزيزي/عزيزتي») appear in forms and HR or university notices but look clunky in consumer apps.
  - Some apps personalize by the gender in the user's profile, and Saudi national ID/Nafath data includes gender.
- Recommendation for the skill: prefer nominal or masdar constructions in UI copy. Use plural «-كم» only in formal broadcast messages. Do not default to masculine singular imperatives in content aimed at women, such as beauty or women's health.

### Gaps
- I found no audit of gendered copy in Absher, Tawakkalna, STC, Jahez or other Saudi apps. This needs screenshots or a targeted study.

## Q4. Dialect spelling conventions in written Saudi Arabic and Arabizi

### Takeaway
Saudi/Gulf dialect has no standard orthography. Writers are inconsistent even with themselves. The research standard is CODA (with a Gulf extension, CODA-Gulf, Khalifa et al. 2016, unified as CODA*). LLMs therefore inherit noisy spellings, and the right target for copy is conventional, MSA-anchored spelling of dialect words.

### Cited Findings
- CODA started as Egyptian-specific. CODA-Gulf is one extension, and each extension kept its own list of exceptional spellings for closed-class words. CODA* unified them. Spelling follows dialect phonology in specified cases, such as Gulf /j/ → /y/. — [CAMeL CODA* guidelines](https://camel-guidelines.readthedocs.io/en/latest/orthography/); [CODA* LREC 2018](https://camel.abudhabi.nyu.edu/madar/static/pdfs/2018-LREC-CODA-STAR.pdf)
- There is no standard dialect orthography "since there are no Arabic dialect academies". Gulf writers are "often inconsistent with others and even with themselves", and they write in both Latin and Arabic script. — [Large Scale Corpus of Gulf Arabic, arXiv 1609.02960](https://arxiv.org/pdf/1609.02960)
- In Arabizi, Gulf /tʃ/ is written "ch", while in Arabic script it is written with ك. That gives many-to-one mappings. — [arXiv 2407.03020](https://arxiv.org/pdf/2407.03020)
- A spelling-correction corpus exists for multiple dialects, including Gulf. — [LREC 2020](https://aclanthology.org/2020.lrec-1.508.pdf)

### Inferences
- **[unsourced]** Saudi written conventions on social media:
  - Najdi/Bedouin /g/ is written with ق (e.g. «قهوة»، «قال») or occasionally گ. گ reads as Iraqi/Kuwaiti/Persian-influenced and is rare in Saudi brand copy.
  - «كذا» is standard. «جذي/چذي» is Kuwaiti.
  - «إيش/ايش/وش» all occur. Brand copy tends to drop the hamza («ايش»), but the hamza on «أبغى» is usually kept or dropped inconsistently.
  - «ة» vs «ه» confusion at word end is common in informal writing and should not be imitated in brand copy.
- **[unsourced]** Arabizi is used in Saudi informal chat but has declined with Arabic keyboards and is essentially absent from Saudi brand or government copy. English-Arabic code-switching (e.g. «سويت أبديت») is more common among young urban users.

### Gaps
- I did not retrieve the CODA-Gulf paper itself or any Saudi-specific spelling list. The ق/گ, hamza and ة claims above are unsourced.
- I found no recent (2022–2026) data on Arabizi prevalence in KSA.

## Q5. What Saudi users, creators and media say about AI-written Arabic

### Takeaway
Saudi media commentary, such as Okaz, describes AI Arabic as grammatical but culturally hollow, «ركيك», and lacking creativity, and it calls for human review. The main media story is SDAIA/SADA and NVIDIA work on Saudi dialect speech recognition. I found little direct sourcing of X/Twitter threads.

### Cited Findings
- **Okaz (Zainab Hawsawi, 18 Dec 2024), «صناعة المحتوى العربي في عصر الذكاء الاصطناعي»:**
  - AI output "often lacks creative touches".
  - An AI-translated press release was «ركيك» despite correct grammar.
  - She says no unified dialect grammar exists.
  - She notes cross-regional meaning shifts, e.g. «عافية» means "health" in the Gulf but "fire" in Moroccan.
  - Human oversight is needed to avoid cultural bias.

  — [Okaz](https://www.okaz.com.sa/articles/authors/2176377)
- Al-Yaum, Sayidaty and Jawlah covered NVIDIA's use of Saudi dialect data (SADA) to cut speech-recognition errors. — [Al-Yaum](https://www.alyaum.com/articles/6685260/%D8%A7%D9%84%D8%AD%D9%8A%D8%A7%D8%A9/%D8%AA%D9%83%D9%86%D9%88%D9%84%D9%88%D8%AC%D9%8A%D8%A7/%D8%B5%D9%88%D8%AA-%D8%B9%D8%A7%D9%84%D9%85%D9%8A-%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85-%D8%A7%D9%84%D9%84%D9%87%D8%AC%D8%A7%D8%AA-%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%B9%D8%B1%D9%81-%D8%B9%D9%84%D9%89-%D8%A7%D9%84%D9%83%D9%84%D8%A7%D9%85-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1-%D8%A7%D9%84%D8%A7%D8%B5%D8%B7%D9%86%D8%A7%D8%B9%D9%8A); [Jawlah](https://jawlah.co/65672)
- A Saudi chatbot vendor blog explains how bots must handle Saudi dialect. — [Hala AI](https://halaai.sa/blog/ai-arabic-nlp-saudi) **[weak: vendor, not read in full]**

### Inferences
- Saudi critique centres on cultural hollowness and stiffness more than on Egyptian leakage. This matches the "register distortion" finding in Beyond Fluency.

### Gaps
- I found no X threads, or Sabq, Al Riyadh or Asharq Al-Awsat articles, that specifically discuss AI Arabic slop. The searches returned TikTok aggregators and tool marketing. A targeted X search («شات جي بي تي» + «لهجة» / «ركيك» / «يتكلم مصري») would be needed.

## Q6. What SDAIA/ALLaM and Saudi institutions have said about Arabic quality and cultural alignment

### Takeaway
SDAIA presents ALLaM as built for Arabic language and cultural alignment. It reports strong MSA benchmark results (MMLU-Arabic, ACVA, Arabic Exams) and a synthetic "Arabic Cultural Alignment" (araCA) test. Independent tests show ALLaM is no better than generic models on Saudi dialect comprehension (Absher: 43.8%), though it reads Saudi proverbs better.

### Cited Findings
- The ALLaM paper (NCAI/SDAIA, ICLR 2025) describes training "with attention to language alignment and knowledge transfer" and reports state-of-the-art results on MMLU-Arabic, ACVA and Arabic Exams. — [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/54c15a3033686e7999aecd2740c5a7c4-Paper-Conference.pdf)
- The ALLaM-1-13b-instruct model card lists an "Arabic Cultural Alignment" (araCA) benchmark: 8,710 true/false questions across 58 areas, generated with gpt-3.5-turbo, so the dataset is synthetic. — [IBM-hosted model card](https://ibm.com/docs/en/SSYOK8/wsj/analyze-data/assets/ALLaM-1-13b-instruct-model-card.pdf)
- An independent UI-level evaluation of ALLaM-34B on HUMAIN Chat calls it "culturally grounded" but documents MSA, hybrid and English drift on Najdi and Hijazi prompts. — [arXiv 2508.17378](https://arxiv.org/html/2508.17378)
- SDAIA and the Saudi Broadcasting Authority released the SADA Saudi-dialect speech dataset, which NVIDIA used for ASR. — [Jawlah](https://jawlah.co/65672)

### Inferences
- Even the national Saudi model does not reliably produce Saudi dialect. Model choice alone does not fix register, so explicit prompting or skill guidance is still needed.
- The cultural-alignment claims rest partly on a synthetic, GPT-generated test, which is a weak basis for claims about Saudi cultural fidelity.

### Gaps
- I did not find official SDAIA or HUMAIN statements from 2025–2026 on dialect output quality, or the HUMAIN Chat launch materials.
- I did not find the Jais or AceGPT papers' own Gulf dialect generation numbers, or ALLaM's NADI results.
