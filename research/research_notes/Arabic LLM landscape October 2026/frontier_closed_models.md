# Frontier closed AI models and Arabic / Saudi-dialect ability (as of 25 October 2026)

Follow-up, 26 October 2026: the official Google model documentation now establishes stable Gemini 4 Argon and continued, access-limited Gemini 2.5 service. This supersedes this note's Argon restriction and completed-shutdown claims. See `../../reports/Arabic LLM landscape October 2026.md`, “Follow-up correction”. Original research findings and access limits are retained below.

Research date: 2026-10-25. Labels used on every claim: **[official]** = vendor's own page; **[vendor-reported via press]** = vendor claim relayed by news/aggregator; **[independent eval]** = third-party systematic testing; **[practitioner anecdote]**; **[secondary/aggregator]** = blog/tracker of uncertain reliability; **[inferred]** = my reasoning.

Mapping to the five requested labels: [vendor-reported via press] = **vendor**; [secondary/aggregator] = unverified third-party reporting. Treat it as weaker than vendor, and never as independent eval.

Method caveat: about 28 search/fetch calls. The fetches that succeeded were anthropic.com/news, the arXiv abstract and full PDF for 2608.29990, the presenc.ai Gemini tracker, Wikipedia "2026 in AI", and an aitoolly article. Several fetches failed: openai.com/news and openai.com/ar/index/gpt-6-astra/ returned 403, and the arXiv HTML version returned 404. No system card for any current model was located. openai.com/news and x.ai/news returned HTTP 403 to the fetch tool, and I found no Google blog primary post for the latest Gemini, so the OpenAI, Google and xAI lineups rest on news outlets and trackers. Anthropic's lineup comes from anthropic.com/news directly. Several search results were SEO or aggregator pages that contradict each other. Those are flagged as such.

## 1. Latest released models per lab (Oct 2026): flagship vs fast tiers

### Takeaway
As of 25 Oct 2026 the current closed lineups are:
- **Anthropic:** Claude Mythos / Fable 5.1 (top tier, 15 Sep), Opus 5.5 (22 Sep), Sonnet 5.5 (28 Sep) and Haiku 5.5 (7 Oct).
- **OpenAI:** GPT-6 Astra (3–4 Sep, gated) and GPT-6.1 Sol (29 Sep; Astra 6.1 withheld). GPT-5.6 Sol/Terra/Luna (July) is the previous generation.
- **Google:** the latest stable public model is Gemini 3.8 Flash (2 Sep). The newest developer Pro is still Gemini 3.1 Pro (preview). Gemini 4 "Argon" is limited to vetted cyber defenders. A public Gemini 4 Pro is rumoured but not confirmed.
- **xAI:** Grok 4.7 (21 Sep). Grok 5 has not been released.

Several frontier tiers (GPT-6 Astra, Gemini 4 Argon, and Claude Mythos/Fable by name) are gated or restricted on safety and cyber grounds. The model a Saudi team can actually call is often one tier below the headline model.

### Cited Findings
**Anthropic (Claude)**
- [official] Claude Mythos and Fable 5.1 were announced on 15 Sep 2026 as "among the most advanced models for coding and knowledge work". Claude Opus 5.5 followed on 22 Sep 2026, described as leading in agentic coding and knowledge work at lower running cost than Opus 5. Claude Sonnet 5.5 came on 28 Sep 2026, described as faster and cheaper than Sonnet 5. Claude Haiku 5.5 came on 7 Oct 2026, described as "our fastest, most capable small model". — [Anthropic News](https://www.anthropic.com/news)
- [vendor-reported via press] Opus 5 was released on 24 Jul 2026 and pitched as approaching Fable on many tasks. It was Anthropic's fourth Claude 5 model in under two months. — [Biztoc relaying Axios](https://biztoc.com/x/2e96ebcd48b59058)
- [secondary/aggregator] Claude Fable 5 and Mythos 5 launched on 9 Jun 2026 — [Manifold](https://manifold.markets/event/will-anthropic-release-claude-5-opu). Export restrictions on Fable 5 and Mythos 5 were lifted on 30 Jun 2026 — [Wikipedia: 2026 in AI](https://en.wikipedia.org/wiki/2026_in_artificial_intelligence) (the page carries a "needs factual verification" tag).
- [secondary/aggregator] Opus 5.5 is said to perform close to Fable 5.1 on most work at about 40% lower cost than Opus 5 — [gori.me](https://gori.me/?p=170548); [technews.tw](https://technews.tw/2026/09/23/anthropic-upgrades-claude-with-new-opus-5-5-model/).
- [secondary/aggregator] On 5 Oct 2026 the US Department of Defense said it had "ceased the use of Anthropic products" (BBC, as cited) — [Wikipedia: 2026 in AI](https://en.wikipedia.org/wiki/2026_in_artificial_intelligence). This bears on procurement perception, not on Arabic ability.

**OpenAI (GPT)**
- [vendor-reported via press] OpenAI launched GPT-6 Astra on 3 Sep 2026. It first rolled out to enterprise customers in the gated "Daybreak" programme, with ChatGPT Plus/Pro/Business/Enterprise, the API and AWS to follow "in the coming days". It is OpenAI's first model to reach its "Critical" internal cybersecurity threshold, so advanced capabilities are access-limited. — [CNBC, 3 Sep 2026](https://www.cnbc.com/2026/09/03/open-ai-astra-gpt-6-cyber.html); [VentureBeat](https://venturebeat.com/technology/welcome-to-the-agi-era-openai-launches-gpt-6-astra); [The New Stack](https://thenewstack.io/openai-gpt6-astra-benchmarks/); [OpenAI Dev Community](https://community.openai.com/t/introducing-gpt-6-astra-the-most-intelligent-and-aligned-model-in-the-world/1394703)
- [secondary/aggregator] On 29 Sep 2026 OpenAI released GPT-6.1 Sol and withheld GPT-6.1 Astra over safety concerns (BBC, as cited) — [Wikipedia: 2026 in AI](https://en.wikipedia.org/wiki/2026_in_artificial_intelligence). Another source says Sol and Luna variants followed on 22 Sep and that GPT-6 became the ChatGPT default on 7 Oct. This is unverified, and its dates conflict with the BBC-cited 29 Sep — [Yotta Labs](https://www.yottalabs.ai/post/gpt-6-release-date-rumors-what-is-known-2026).
- [secondary/aggregator] The API id `gpt-6-astra` is priced at $10 / $50 per million tokens, according to lower-authority guides only — [Layer3Labs](https://www.layer3labs.io/guides/openai-astra-release-date); [Overchat](https://overchat.ai/ai-hub/gpt-6-astra).
- [vendor-reported via press] GPT-5.6 (tiers Sol = flagship, Terra, Luna) and ChatGPT Work were released on 9 Jul 2026, after a staggered preview requested by the US administration — [LetsDataScience](https://letsdatascience.com/news/openai-releases-gpt-56-and-chatgpt-work-025f6cb2); [Bloomberg Gov](https://news.bgov.com/artificial-intelligence/us-asks-openai-to-stagger-release-of-new-model-information). Earlier releases were GPT-5.4 (5 Mar 2026) and GPT-5.5 (Apr 2026) — [DataLearner](https://www.datalearner.com/en/ai-organizations/open-ai).

**Google (Gemini)**
- [secondary/aggregator; status as of 1 Oct 2026] Tracker of 2026 releases:
  - Gemini 3.1 Pro (19 Feb, still preview)
  - Gemini 3.1 Flash-Lite (3 Mar)
  - Gemini 3.5 Flash (19 May, stable)
  - Gemini 3.5 Pro (announced 19 May, not released)
  - Gemini 3.6 Flash and 3.5 Flash-Lite (21 Jul)
  - Gemini 3.7 Flash (13 Aug)
  - Gemini 3.8 Flash (2 Sep, the latest stable model)
  - Gemini 4 Argon (30 Sep, limited preview for vetted cyber defenders via the "Fairwind Program")

  Source: [presenc.ai Gemini lineage](https://presenc.ai/research/google-gemini-model-lineage-2026)
- [secondary/aggregator] Wikipedia infoboxes conflict on Gemini 4 Argon: one gives 13 Oct 2026, the other 30 Sep 2026. Neither cites Google — [Google Gemini (Wikipedia)](https://en.wikipedia.org/wiki/Google_Gemini); [Gemini (language model)](https://en.wikipedia.org/wiki/Gemini_(language_model)). Gemini 4 Pro has an "October" release target, but only from leaks and rumour — [Geeky Gadgets](https://www.geeky-gadgets.com/gemini-4-delay-fable-5/); [Digg](https://digg.com/tech/grj6d8yz). No official Google launch post was found.
- [secondary/aggregator] Gemini 2.5 models were scheduled to shut down on 16 Oct 2026, according to a mid-2026 page describing a planned date — [aguidetocloud](https://claw.aguidetocloud.com/google/gemini-api/models/).

**xAI (Grok)**
- [vendor-reported via press] Grok 4.7 was released on 21 Sep 2026. It has a 500K context, takes text and image input, and offers low/medium/high/xhigh reasoning. It costs $2/$6 per M tokens, or $4/$12 when a request exceeds 200K tokens. A Fast variant is exclusive to Cursor and Grok Build. — [LetsDataScience](https://letsdatascience.com/news/xai-releases-grok-47-with-500k-context-43aa2021); [AI Weekly (FR)](https://aiweekly.co/fr/alerts/xai-lance-grok-47-2-1m-input-463-sur-cursorbench-40-et-71-sur-deepswe-v11); [Epoch AI](https://epoch.ai/models/grok-4-7)
- [secondary/aggregator] Grok 5 is still unreleased. Musk said on 5 Aug that it would come at year end, and Grok 4.8 is reported to be in training. — [orcarouter (NL)](https://www.orcarouter.ai/nl/blog/grok-5-release-date); [BornCity](https://borncity.com/news/grok-4-7-xai-bringt-ki-mit-21-billionen-parametern/)

**Other closed contenders**
- [independent eval] Kimi K3 (Moonshot) was evaluated alongside the US frontier models on a Saudi-dialect benchmark (see §3) — [arXiv 2608.29990](https://arxiv.org/abs/2608.29990). It is unclear whether K3 is closed or open-weight.

### Inferences
- [inferred] For a skill making recommendations, the practical tiers are:
  - **Flagship, generally available:** Claude Opus 5.5 / Fable 5.1, GPT-6.1 Sol (or GPT-6 Astra where access is granted), Gemini 3.1 Pro (preview) or Gemini 3.8 Flash, and Grok 4.7.
  - **Fast/cheap:** Claude Haiku 5.5 / Sonnet 5.5, GPT-5.6 Luna or GPT-6 Luna (if real), and the Gemini Flash/Flash-Lite line.
- [inferred] The lineups changed every 2–6 weeks through Jun–Oct 2026, so the skill should name model families and tell the agent to check the current version, not hard-code versions.

### Gaps
- No primary OpenAI page could be fetched (403). The GPT-6.1 Sol and Luna details and the ChatGPT default switch are unconfirmed.
- I could not get a primary Google blog post for Gemini 3.8 Flash or Gemini 4 Argon, and Gemini 4 Argon's date is in conflict.
- x.ai/news returned 403, so the official Grok model list is unconfirmed.
- I did not look at Mistral, Cohere (Command A Arabic), G42/Inception or other closed Arabic-focused contenders. Another researcher may cover regional models.

## 2. What vendors claim about Arabic

### Takeaway
I found no vendor-published Arabic-specific figure (such as MMMLU-Arabic) for any of the current Oct 2026 models. The latest vendor multilingual number found is Anthropic's Claude Sonnet 4.6 system card (17 Feb 2026), which reports an 89.3% MMMLU average across non-English languages with no separate Arabic figure. Vendor release pages for the Sep/Oct 2026 models do not mention Arabic.

### Cited Findings
- [official] Claude Sonnet 4.6 system card (17 Feb 2026): "89.3% averaged over 10 trials on all non-English language pairings" on MMMLU. Arabic is listed among high-resource languages in a Global MMLU evaluation. — [Anthropic system card PDF](https://www-cdn.anthropic.com/78073f739564e986ff3e28522761a7a0b4484f84.pdf). **Stale:** this covers a model three generations behind Opus/Sonnet 5.5.
- [official] Anthropic's news page entries for Mythos/Fable 5.1, Opus 5.5, Sonnet 5.5 and Haiku 5.5 do not mention multilingual or Arabic performance — [Anthropic News](https://www.anthropic.com/news).
- [secondary/aggregator] An Opus 5.5 benchmark listing shows a Global MMLU aggregate attributed to the Claude Opus 4.8 card, not 5.5, with no Arabic breakdown. "SWE-bench Multilingual 93.9%" is about programming languages, not natural languages. — [benchlm.ai](https://benchlm.ai/md/models/claude-opus-5-5.md); [metricnexus.ai](https://metricnexus.ai/blog/claude-opus-5-5-benchmarks-pricing)
- [secondary/aggregator] MMMLU covers 14 languages including Arabic, with professional human translation (one per language per question) commissioned by OpenAI — [aiwiki MMMLU](https://aiwiki.ai/wiki/mmmlu).
- [independent eval, stale] On a third-party MMMLU-Arabic leaderboard, Gemini 2.5 Pro scores 87.8%, the top of 13 listed models. Gemini 2.5 was shut down on 16 Oct 2026. — [leaderboard.cn MMMLU-ar](https://leaderboard.cn/en/benchmarks/mmmlu-ar)
- [vendor-reported via press] Coverage of GPT-6 Astra and Grok 4.7 contains no Arabic or multilingual claims. The aitoolly write-up on Astra explicitly has none. — [aitoolly](https://aitoolly.com/en/ai-news/article/2026-09-04-openai-unveils-gpt-6-astra-a-new-era-for-the-generative-pre-trained-transformer-series)

### Inferences
- [inferred] MMMLU-Arabic is a translated-MSA knowledge test. It says nothing about Saudi dialect, copy naturalness, tashkeel or RTL formatting. Frontier models have clustered near its ceiling (high-80s%) since 2025, so even if current figures exist they would not separate the candidates.
- [inferred] Vendors have stopped using Arabic as a headline differentiator. Model choice for Saudi work has to rest on independent or in-house testing.

### Gaps
- I searched for the GPT-6 Astra and Opus 5.5 system cards and found neither. The openai.com Astra page returned 403. Search snippets of the localized Astra pages list only headline benchmarks (FrontierMath, ARC-AGI-3, ExploitBench) and no MMMLU. The same snippets say rollout covers the API, Azure and AWS Bedrock ([openai.com/ar Astra page, snippet only](https://openai.com/ar/index/gpt-6-astra/)). A third-party summary says the Opus 5.5 system card was published on 22 Sep 2026 ([techjacksolutions](https://techjacksolutions.com/?p=89313)).
- I did not read the system cards for Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable/Mythos 5.1, GPT-6 Astra, GPT-6.1 Sol, Gemini 3.x or Grok 4.7. Any per-language MMMLU tables in them are unverified. A follow-up should open each card PDF and search for "Arabic" or "MMMLU".

## 3. Practitioner and independent reports on Saudi dialect, copy, tashkeel, poetry and transcreation

### Takeaway
The only systematic Saudi-dialect evaluation of recent frontier models that I found is arXiv 2608.29990 (submitted 30 Aug 2026, PDF dated 1 Sep 2026). It tested Claude Opus 5, Gemini 3.7, GPT-5.6 and Kimi K3, all of which already predate the current Oct 2026 versions.
- **Scores:** Kimi K3 53.1, GPT-5.6 52.6, Gemini 3.7 50.7, Claude Opus 5 42.7 (macro %). The top three are statistically indistinguishable on 31 prompts. Opus 5 is about 8–10 points behind and had the most errors.
- **No model is reliably competent:** none exceeds 55%.
- **Error profiles differ more than scores:**
  - GPT-5.6 has the highest peaks but is the most volatile. It hallucinates least and makes the most formatting and omission errors.
  - Gemini 3.7 is the most consistent and mostly mis-frames register.
  - Opus 5 over-elaborates, with the most irrelevant additions, cultural misattributions and instruction violations.

I found no credible practitioner anecdotes, from Arabic media or X, specific to Saudi dialect, tashkeel, poetry or transcreation for the current models.

### Cited Findings
- [independent eval] "Beyond Fluency: A Rubric-Based Benchmark for Evaluating Saudi Dialect and Cultural Competence in LLMs" by Al-Sumaidaee, Abdoli, Rashad and Legg, submitted 30 Aug 2026. The PDF footer reads "© 2026 Perle", so the authors are affiliated with a company and this is not academic work. — [arXiv 2608.29990](https://arxiv.org/abs/2608.29990); figures below are from the full PDF ([pdf](https://arxiv.org/pdf/2608.29990)).
  - **Design:** 31 prompts authored by native Saudi subject-matter experts, covering idiomatic, pragmatic, lexical and culturally embedded phenomena. Each has an expert ground truth, atomic positive criteria, and model-specific negative criteria. There were 124 model-prompt evaluations and 466 errors, sorted into 9 categories.
  - **Leaderboard (Table 4, ranked by macro %):**

    | Model | Macro % | SD | Micro % | Median | Min | Max | Prompts ≥50% | Negative prompts |
    |---|---|---|---|---|---|---|---|---|
    | Kimi K3 | 53.1 | 22.7 | 52.9 | 58.3 | −21.2 | 80.6 | 22/31 | 2 |
    | GPT-5.6 | 52.6 | 33.7 | 54.3 | 61.5 | −44.8 | 88.9 | 24/31 | 3 |
    | Gemini 3.7 | 50.7 | 16.6 | 51.5 | 54.2 | −6.2 | 79.4 | 19/31 | 1 |
    | Claude Opus 5 | 42.7 | 29.2 | 43.0 | 55.2 | −24.2 | 76.5 | 20/31 | 4 |

  - **Consistency versus ceiling:** "GPT-5.6 attains the highest median (61.5%) and the highest single-prompt score (88.9%) but also the widest dispersion (SD 33.7) and the worst single failure (−44.8%)... Gemini 3.7... is the most consistent system (SD 16.6) with only one negative prompt, despite a lower ceiling. Claude Opus 5 combines a moderate median with heavy left-tail risk (four negative prompts, SD 29.2)."
  - **Error counts:** GPT-5.6 103 (fewest), Kimi K3 114, Gemini 3.7 117, Claude Opus 5 132 (most).
  - **Error types:** Ambiguous Framing (wrong register, mixing formal and informal) 174 (37.3%), Omission 84 (18.0%), Irrelevant Addition 63 (13.5%), Hallucination 52 (11.2%), Formatting 47 (10.1%), Language Mixing (e.g., drifting into MSA or English when Saudi dialect was required) 21 (4.5%), Cultural Misattribution 16 (3.4%), Instruction Violation 8 (1.7%), Rendering Failure (broken Arabic script) 1 (0.2%).
  - **Signatures (authors' labels):**
    - "Gemini 3.7—the framer": 46.2% of its errors are Ambiguous Framing.
    - "GPT-5.6—the literalist minimiser": lowest hallucination share (5.8%), zero language-mixing, highest formatting and omission shares.
    - "Claude Opus 5—the over-elaborator": highest irrelevant-addition (22), cultural-misattribution (7) and instruction-violation (5) counts.
    - "Kimi K3—the framer-elaborator hybrid".
  - **Authors' conclusion:** "Selecting a model for a Saudi-facing product is therefore not a matter of a single leaderboard number but of matching an error signature to a use case."
  - **Caveats (from the authors and me):**
    - The authors themselves say 31 prompts should be read "as indicative signatures, not precise population estimates".
    - Ambiguous Framing is the category most dependent on evaluator judgement, and no inter-rater reliability is reported.
    - Prompts were pre-screened against "a model" and dropped if answered perfectly. The paper does not say which model, so the selection could bias against it.
    - Version note: everything tested is superseded by Opus 5.5, GPT-6/6.1 and Gemini 3.8.
    - Rendering Failure (broken Arabic script) occurred only once in 124 outputs, so script rendering is no longer a meaningful problem.
- [independent eval, older] Absher, a Saudi-dialect benchmark with 18,000+ multiple-choice questions across 6 categories (regional words, phrases, proverbs), CC-BY-4.0. Its largest gaps were in cultural inference and contextual tasks. It was evaluated on 2025-era models. — [arXiv 2507.10216](https://arxiv.org/abs/2507.10216v2); [HF dataset](https://huggingface.co/datasets/Renad10/Absher-Benchmark/blob/main/README.md)
- [independent eval, older] DialectalArabicMMLU (LREC 2026) covers 5 dialects including Saudi, with about 3K translated questions per dialect — [ACL Anthology](https://aclanthology.org/2026.lrec-1.251/)
- [independent eval] QuranicMMLU (ArabicNLP 2026) is a benchmark for Quranic linguistic knowledge, relevant to tashkeel and classical Arabic — [ACL Anthology](https://aclanthology.org/2026.arabicnlp-main.21/). I did not get its model results.
- [secondary/aggregator] Arabic-language "ChatGPT vs Claude vs Gemini 2026" comparison pages give only generic advice: GPT as an all-rounder, Gemini for Workspace users, and Claude "very strong for long, polished writing". Some cite non-existent or confused model names. None tests dialect. — [mecanik.dev (AR)](https://mecanik.dev/ar/posts/chatgpt-vs-gemini-vs-claude-which-is-best-in-2026/); [omidsaffari (AR)](https://omidsaffari.com/ar/blog/chatgpt-vs-claude-vs-gemini-vs-grok-ar)
- [secondary/aggregator] An Arabic LLM leaderboard overview (2026) focuses on Falcon, ALLaM and Fanar. It is useful context for regional open models, not for the closed frontier. — [annota8.ai](https://annota8.ai/blog/arabic-llm-benchmark-landscape-2026.html)

### Inferences
- [inferred] For Saudi-dialect copy, the skill should not claim any US vendor is clearly best. On this one small eval, GPT-5.6, Gemini 3.7 and Kimi K3 are tied within noise, and Claude Opus 5 trailed. Every frontier model still needs a native Saudi reviewer for dialect, idiom and cultural framing. The dominant failure, "Ambiguous Framing", suggests prompts should state the register, region (Najdi, Hijazi or general "white" Saudi), audience and intent explicitly.
- [inferred] The error signatures map to use cases:
  - **Gemini:** the steadiest choice for bulk dialect drafts.
  - **GPT:** lowest fabrication risk for factual or cultural Q&A, but check for omissions and formatting.
  - **Claude:** ask it for terse output and no unrequested additions, and check cultural attributions.

  Whether these signatures carry over to Opus 5.5, GPT-6.x and Gemini 3.8 is untested.
- [inferred] Long Arabic documents favour large-context models. Grok 4.7's 500K is press-reported. GPT-6 Astra's ~1.05–1.1M comes from third-party listings only ([CometAPI](https://www.cometapi.com/ru/models/openai/gpt-6-astra/); [CloudPrice](https://cloudprice.net/models/gpt-6-astra)). The Claude and Gemini context sizes for current versions were not verified (sources conflict or are leaks). I found no Arabic-specific long-context evaluation.

### Gaps
- I found no practitioner reports (X threads, Aitnews, Argaam, Arab News tech) on current-model Saudi dialect, Arabic copy naturalness, tashkeel accuracy, poetry (meter/qafiya) or transcreation. Searches in Arabic surfaced only generic SEO comparisons.
- I found no independent evaluation of RTL-aware output (mixed bidi, numerals, punctuation in Markdown/HTML).
- I found no Saudi-dialect eval of the current versions (Opus 5.5, Sonnet 5.5, GPT-6 Astra or 6.1 Sol, Gemini 3.8 Flash, Grok 4.7). Grok was not in the arXiv study at all.

## 4. Data residency: in-Kingdom availability and regulator guidance

### Takeaway
As of late Oct 2026 I could confirm **no closed frontier model (Claude, GPT, Gemini or Grok) as generally served from inside KSA**:
- **Google:** has had a Dammam region (me-central2) since Nov 2023, but it is restricted to KSA customers contracting through CNTXT. Gemini availability there is unconfirmed, and the $10B PIF AI hub near Dammam is still subject to approvals.
- **Microsoft:** the Azure Saudi Arabia East region is due in Q4 2026 (about Nov). Azure OpenAI availability there is unconfirmed.
- **AWS:** the Saudi region is due Dec 2026 and the HUMAIN "AI Zone" in 2028. Bedrock is promised, but no Claude in-Kingdom commitment was found.
- **HUMAIN:** hosts open-weight gpt-oss, not the closed GPT models.
- **SDAIA:** its generative-AI guidelines are non-binding. Sending personal data to a foreign LLM API is treated as a PDPL cross-border transfer requiring a lawful basis and safeguards such as SDAIA's SCCs.

### Cited Findings
- [official/vendor] Google Cloud's Dammam region (me-central2) launched in Nov 2023. Access is "available only to KSA-based customers that have signed up to purchase cloud services through CNTXT". The Google–PIF AI hub ($10B) near Dammam would offer Gemini, Imagen and Veo and include joint Arabic-model research, subject to regulatory approvals. — [Google Cloud press corner, 13 May 2025](https://www.googlecloudpresscorner.com/2025-05-13-Google-Cloud-and-PIF-Advance-AI-Hub-in-Saudi-Arabia); [DCD](https://www.datacenterdynamics.com/en/news/google-cloud-to-develop-ai-hub-in-saudi-arabia/)
- [secondary/aggregator] me-central2 has a reduced catalogue: 274 of 519 machine types and no A100/H100/B200-class accelerators — [vision2030.ai](https://vision2030.ai/sectors/technology/saudi-arabia-cloud-regions/). [inferred] This makes in-region hosting of frontier Gemini less likely than routing to other regions.
- [official/vendor via forum] Google staff advise using Gemini through Vertex AI rather than the Gemini API when residency matters. Gemini Enterprise's in-country region list (Tokyo, London, AU, CA, IN) shows no Saudi region in the excerpts seen. — [Google AI forum](https://discuss.ai.google.dev/t/gemini-api-data-zones/78584); [Gemini Enterprise locations](https://docs.cloud.google.com/gemini/enterprise/docs/locations?authuser=3)
- [vendor-reported via press] The Microsoft Azure Saudi Arabia East region (Eastern Province, 3 AZs) goes live in Q4 2026, with some reports saying Nov 2026, and possible sovereign-cloud services. — [MEA Tech Watch](https://meatechwatch.com/?p=46224); [CRN Asia](https://www.crnasia.com/news/2026/data-center/microsoft-sets-2026-launch-window-for-saudi-data-center-regi); [MENA Startup Digest](https://menastartupdigest.com/?p=50008). A Microsoft Q&A answer from Aug 2025 says there is no in-country region until it launches. — [Microsoft Learn Q&A](https://learn.microsoft.com/en-us/answers/questions/5496214/data-residency-requirements-for-azure-services-uae)
- [vendor-reported via press] The AWS Saudi region is "on track" for Dec 2026 (3 AZs, $5.3B). The AWS–HUMAIN AI Zone in Riyadh (up to 150K GB300/Trainium accelerators) is now slated for 2028 and will offer Amazon Bedrock, AgentCore and SageMaker. HUMAIN's ALLaM Arabic model will be on Bedrock. No source names Claude for in-Kingdom Bedrock. — [About Amazon](https://www.aboutamazon.com/news/company-news/amazon-aws-humain-ai-investment-in-saudi-arabia); [Developing Telecoms](https://newsite.developingtelecoms.com/telecom-technology/data-centres-networks/20766-aws-expands-humain-ai-zone-plans-saudi-arabia-cloud-region-on-track.html); [AI Business](https://aibusiness.com/data-centers/aws-humain-expand-partnership-saudi-ai-infrastructure); [iamsterdam](https://startupmap.iamsterdam.com/news/note/aws-commits-5-3b-to-saudi-cloud-region-launching-december-2026)
- [vendor-reported via press] HUMAIN and Groq serve OpenAI's open-weight gpt-oss-120B/20B from Saudi data centres, which is not the closed GPT models. HUMAIN's Riyadh and Dammam DCs (100MW each) were expected to go live in Q2 2026, and chip timing depends on US approval. — [RCR Wireless](https://www.rcrwireless.com/20250826/ai-infrastructure/humain-dcs); [DCD](https://www.datacenterdynamics.com/en/news/humain-breaks-ground-two-data-centers-with-first-facilities-expected-to-go-live-in-q2-2026/). Together AI has a 250MW Saudi DC with HUMAIN (LEAP 2026). — [Sharikat Mubasher](https://sharikatmubasher.com/media-hub/news/21571663/humain-together-ai-to-build-new-250-mw-data-center-in-kingdom)
- [vendor-reported via press] GPT-6 Astra API availability includes AWS — [CNBC](https://www.cnbc.com/2026/09/03/open-ai-astra-gpt-6-cyber.html). [inferred] This could eventually put GPT on AWS's Saudi region, but nothing confirms it.
- [secondary/aggregator, law-firm commentary] SDAIA's generative-AI guidelines (separate versions for government and the public) are non-binding "soft law" covering transparency, accountability, privacy, human oversight and risk management. The PDPL transfer rules were amended in Sep 2024: without adequacy, transfers need safeguards such as SDAIA-issued SCCs, BCRs or accreditation. The Global AI Hub Law is still a draft. — [Clyde & Co, Feb 2025](https://clydeco.com/en/insights/2025/02/10-legal-updates-ksa-tech-and-data-laws); [Middle East Briefing](https://www.middleeastbriefing.com/news/saudi-arabias-evolving-regulatory-framework-for-the-technology-and-data-economy); [CMS AI regulation scanner](https://cms.law/en/int/expert-guides/ai-regulation-scanner/kingdom-of-saudi-arabia)
- [secondary/aggregator, vendor blog] Sending personal data to a foreign LLM API counts as a PDPL cross-border transfer (Art. 29), and SDAIA has not published an approved-jurisdictions (adequacy) list. Its "48 enforcement decisions" figure is unsourced and should be ignored. — [Noqta](https://noqta.tn/en/blog/saudi-pdpl-cross-border-ai-data-transfer-2026)

### Inferences
- [inferred] Recommended skill guidance: for public, non-personal content work (marketing copy, translation of public material), the residency of a foreign API is generally a low-stakes PDPL question. For personal or regulated data, the agent should flag PDPL cross-border rules and SCCs. Government or critical-sector work should note that in-Kingdom closed-model hosting was not confirmed as of Oct 2026, and NCA cloud rules may apply. NCA rules were not researched here.
- [inferred] The new Azure (Nov 2026) and AWS (Dec 2026) Saudi regions mean this answer may change within weeks. Treat it as time-sensitive.

### Gaps
- I could not confirm Gemini or Vertex AI model availability in me-central2.
- Azure OpenAI and Microsoft Foundry model lists for Saudi Arabia East are unpublished or unfound.
- I found no Claude-in-KSA commitment from Anthropic, AWS or HUMAIN.
- I did not research Oracle's Riyadh/Jeddah regions and OCI GenAI models.
- I did not research NCA Cloud Cybersecurity Controls or government-entity rules on foreign AI.
- I found no primary SDAIA text on foreign AI APIs.

## 5. Pricing (only where it bears on choice)

### Takeaway
Prices are spread widely: Grok 4.7 costs $2/$6 per M tokens, while GPT-6 Astra is reportedly $10/$50. Opus 5.5 is reportedly about 40% cheaper than Opus 5. Since independent Saudi-dialect quality is roughly at parity, price and access are legitimate tie-breakers.

### Cited Findings
- [vendor-reported via press] Grok 4.7: $2/$6 per M tokens, or $4/$12 for requests over 200K tokens, applied to the whole request — [LetsDataScience](https://letsdatascience.com/news/xai-releases-grok-47-with-500k-context-43aa2021)
- [secondary/aggregator] GPT-6 Astra: $10/$50 per M tokens — [Layer3Labs](https://www.layer3labs.io/guides/openai-astra-release-date)
- [secondary/aggregator] Opus 5.5 runs about 40% cheaper than Opus 5 at default settings — [gori.me](https://gori.me/?p=170548). Anthropic's own webinar page says "about 40% less than Opus 5 on typical workloads" — [claude.com webinar](https://claude.com/es/resources/webinars/opus-5-5-for-work). Per-token prices conflict: $4/$20 vs $2/$10 per M tokens (the latter likely batch pricing) — [haimaker](https://haimaker.ai/models/anthropic/claude-opus-5-5); [cloudprice batch](https://cloudprice.net/models/anthropic-claude-5-5-opus-batch)

### Inferences
- [inferred] For high-volume Arabic copy variants, the fast tiers (Haiku 5.5, Gemini Flash, GPT Luna) are the cost-sensible default, with a native-speaker review pass. Flagships are worth it for long documents, legal or formal MSA, and transcreation, where reasoning matters.

### Gaps
- I have no verified official per-token prices for Opus/Sonnet/Haiku 5.5, GPT-6.1 Sol, or Gemini 3.8 Flash / 3.1 Pro.
