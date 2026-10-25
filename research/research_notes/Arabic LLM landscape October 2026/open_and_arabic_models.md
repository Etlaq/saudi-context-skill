# Open-weight and Arabic-native AI models (as of 25 October 2026)

Research date: 25 October 2026. Labels: **[official]** = vendor/government primary announcement or model card; **[vendor]** = vendor-run benchmark or vendor claim relayed by press; **[independent eval]** = peer-reviewed or third-party benchmark; **[practitioner]** = blog/practitioner/aggregator comparison; **[inferred]** = my reasoning, not sourced.

Source-quality warning: much of the late-2026 coverage reachable by search is secondary (aggregator blogs, router/inference-vendor comparison pages, Wikipedia). Primary Hugging Face cards for Qwen3.8, Kimi K3, Jais 3 and Falcon-H1 Arabic were not fetched directly in this pass. Parameter counts and licence wording below should be checked against the model cards before the skill states them as hard facts.

## 1. Largest and strongest open-weight frontier releases (Oct 2026)

### Takeaway
By October 2026 the open-weight frontier consists of trillion-parameter-class Chinese MoE models: Kimi K3 (~2.8T, open since late July 2026), Qwen3.8-Max (2.4T / 95B active, weights on HF since ~12 Aug 2026 as Qwen3.8-2.4T-A95B), DeepSeek V4 Pro (1.6T, MIT), GLM-5.3 (~753B) and MiniMax M3. Western open releases (Mistral Large 3 at 675B, gpt-oss-120b) are smaller. Yes, there is a ~2.4T Qwen: Qwen3.8-Max. None of these models' Arabic quality has been independently measured for Saudi dialect. Licences vary a lot and need checking per model: Kimi's terms are disputed, and one reading of Qwen3.8's terms restricts use by region.

### Cited Findings
**Qwen (Alibaba)**
- Qwen3.8-Max is described by Alibaba as a 2.4T-parameter model. Alibaba said open weights would follow "next week". At the time of Latent Space's 4 Aug 2026 write-up (covering 25–27 Jul 2026) the weights were not yet downloadable. [official claim relayed by practitioner] — [Latent Space AINews, 4 Aug 2026](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new)
- Active parameters: ~95B per token (secondary source ZhihuFrontier, not an Alibaba spec sheet); 1M-token context; 128k max output (Vals AI). [practitioner] — [Latent Space](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new); OpenRouter also lists it as an open-weight sparse MoE with 95B active of 2.4T — [OpenRouter Qwen](https://openrouter.ai/qwen)
- Licence unresolved: OstrisAI read the Qwen3.8-Max terms as prohibiting use in the USA, EU, UK and Korea. Latent Space found no clarifying Qwen statement. [practitioner] — [Latent Space](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new)
- A distilled Qwen3.8-27B was released under a more permissive Apache licence. [practitioner/encyclopedic] — [Wikipedia: Qwen](https://en.wikipedia.org/wiki/Qwen). Unsloth's claim that it runs in ~17 GB VRAM is unverified and probably refers to a quantized build. — [Latent Space](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new)
- **Weights are public (checked 25 Oct 2026).** The official Qwen Hugging Face org lists the following. [official]
  - Qwen3.8-2.4T-A95B and Qwen3.8-2.4T-A95B-FP8 (text, 2.4T; updated Aug 12).
  - Qwen3.8-27B and its FP8 build (image-text-to-text, 28B; updated Aug 14).
  - Qwen3.8-Flash-Next and its FP8 build (180B; updated Aug 27/31).

  The Hub listing does not use the name "Max". That the 2.4T-A95B checkpoint is the same model as Qwen3.8-Max is inferred from matching size and active parameters. The licence and any access gating were not visible on the listing. — [Hugging Face: Qwen org](https://huggingface.co/Qwen)
- Wikipedia calls the 2.4T Qwen3.8 the "second largest and second most powerful open weights LLM" released by 12 Aug 2026, after Kimi K3. The body of Wikipedia's Open-source AI article still says "expected to be released", which is stale given the HF listing above. [practitioner] — [Wikipedia: Qwen](https://en.wikipedia.org/wiki/Qwen); [Wikipedia: Open-source AI](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence)
- Arabic support claim, from the Qwen3 generation (29 Apr 2025), which predates 3.8: Qwen3 covers "119 languages and dialects", including "Arabic (Standard, Najdi, Levantine, Egyptian, Moroccan, Mesopotamian, Ta'izzi-Adeni, Tunisian)". Najdi is named; Gulf and Hijazi are not. [vendor] — [Qwen3 blog](https://qwenlm.github.io/blog/qwen3/)
- Vals AI scores: Vals Index 66.1 (#2 among open-weight models), SWE-bench 87.3%, Terminal-Bench 2.1 67.4. Vals notes that Alibaba's own Terminal-Bench numbers used modified timeouts. [independent eval, coding/agentic only] — [Latent Space](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new)
- API price is quoted at $2/M input and $6/M output tokens. [practitioner] — same source
- Earlier large open Qwen models: Qwen3-Coder 480B and Qwen3-235B-A22B. [practitioner] — [Second Talent, Sep 2026](https://www.secondtalent.com/resources/every-qwen-ai-model-explained-compared/)
- Latent Space makes no Arabic-specific claim for Qwen3.8. — [Latent Space](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new)

**Kimi (Moonshot AI)**
- Kimi K3 is the largest open-weight LLM released as of July 2026, at 2.8T parameters (Reuters, 17 Jul 2026, cited by Wikipedia). [encyclopedic] — [Wikipedia: Open-source AI](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence)
- Reported as 2.8T total / 104B active with a 1,048,576-token context. One Medium piece says ~50B active (896 experts, 16 active), which conflicts. Weights were reportedly open-sourced on 27 July. [practitioner, conflicting] — [DeepInfra comparison](https://deepinfra.com/blog/kimi-k3-vs-deepseek-v4-pro-vs-glm-5-2); [Medium](https://medium.com/data-science-in-your-pocket/deepseek-v4-1-flash-vs-kimi-k3-vs-glm-5-3-best-open-weight-llm-right-now-f2dc15a0a137)
- Licence is disputed. One account describes a bespoke "Kimi K3 License" that requires a commercial agreement above US$20M revenue in any 12 months. DeepInfra calls it a Modified MIT with an attribution clause above 100M MAU. [practitioner, conflicting] — [DeepInfra](https://deepinfra.com/blog/kimi-k3-vs-deepseek-v4-pro-vs-glm-5-2); [Morph](https://www.morphllm.com/best-open-source-coding-model-2026)
- K3.1 Pro was promised by 4 Nov 2026 and had not been published at the time of writing. [practitioner] — [Taskade, Oct 2026](https://www.taskade.com/blog/open-source-llms)

**DeepSeek**
- V4 shipped 24 Apr 2026 and reached GA on 19 Jul 2026, under MIT, in two variants: V4 Pro (1.6T total / 49B active) and V4 Flash (284B / 13B active). [practitioner] — [DeepInfra](https://deepinfra.com/blog/kimi-k3-vs-deepseek-v4-pro-vs-glm-5-2); [Morph](https://www.morphllm.com/best-open-source-coding-model-2026)
- On 17 Oct 2026 DeepSeek released checkpoint V4.1 Flash-1017 (MIT weights, no architecture change). DeepSeek reports DeepSWE 77.0, up from 74.2. [vendor] — [Taskade, Oct 2026](https://www.taskade.com/blog/open-source-llms)
- R1 (20 Jan 2025) and V3 (Dec 2024) were released as open weights under MIT. [encyclopedic] — [Wikipedia: Open-source AI](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence)

**GLM (Zhipu / Z.ai)**
- GLM-5.3 weights have reportedly been available since 25 Aug 2026, at ~753B total / 40B active (one source omits the active count), with a smaller GLM-5.3-Flash under MIT. Artificial Analysis reportedly ranks GLM-5.3 at 45, #2 among open-weight models behind Xiaomi MiMo-V2.6-Pro (46). [practitioner relaying independent index] — [Taskade](https://www.taskade.com/blog/open-source-llms); [BenchLM, Oct 2026](https://benchlm.ai/best/chinese-models)

**MiniMax**
- MiniMax M3 shipped with open weights on 1 Jun 2026. An M3.1 Flash is listed in rankings but has no details. [practitioner] — [Taskade](https://www.taskade.com/blog/open-source-llms)
- HUMAIN's Arabic model humain-m3 is built on the MiniMax-M3 lineage (see section 2). — [Superpower Daily, 3 Sep 2026](https://superpowerdaily.com/posts/humain-releases-arabic-ai-preview-built-on-minimax-s-m3-lineage)

**Western and other labs**
- Mistral Large 3: released 2 Dec 2025, sparse MoE with 675B total / 41B active, open-weight. Check the licence before redistributing. [practitioner] — [DocsBot comparison](https://docsbot.ai/models/compare/mistral-large-3/gpt-oss)
- OpenAI gpt-oss-20b and gpt-oss-120b: Apache 2.0, released Aug 2025, knowledge cutoff listed as April 2024. [practitioner] — [DocsBot](https://docsbot.ai/models/compare/mistral-large-3/gpt-oss); release coverage cited as Reuters 5 Aug 2025 in [Wikipedia: Open-source AI](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence)
- Llama: Llama 3.1 405B is source-available with restrictions, and its acceptable-use policy bars military use outside the US. [encyclopedic] — [Wikipedia: Open-source AI](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence)
- In the Jais 2 paper's Arabic benchmark table, gpt-oss-20b scores low overall and Gemma-3-27B trails Jais. Exact figures were not verified because of garbled extraction, and the evaluator is a vendor (Inception/MBZUAI). [vendor eval] — [Jais 2 paper, arXiv 2608.13580](https://arxiv.org/pdf/2608.13580)
- Openness: Chinese frontier open-weight models "broadly score under 50%" on the Artificial Analysis Openness Index, against 83% for Nvidia Nemotron. This measures openness, not capability. [independent index via encyclopedic] — [Wikipedia: Open-source AI](https://en.wikipedia.org/wiki/Open-source_artificial_intelligence)

### Inferences
- [inferred] For a Saudi advisory skill, the realistic open-weight candidates for "frontier-ish quality" are DeepSeek V4 (cleanest licence: MIT), GLM-5.x (MIT on Flash), and Qwen3.8-27B (Apache, small enough to self-host). Kimi K3 and Qwen3.8-Max need a licence review before commercial use in KSA.
- [inferred] None of the sources give Arabic-specific benchmark results for Kimi K3, Qwen3.8, DeepSeek V4 or GLM-5.3. Their Arabic quality is assumed from general multilingual capability, not demonstrated for Saudi dialect.
- [inferred] Leaderboard positions change month to month, so the skill should name model families and tell users to check current versions rather than hard-code ranks.

### Gaps
- No primary model card fetched for Qwen3.8-Max, Kimi K3, GLM-5.3 or MiniMax M3. Parameter counts and licences come from secondary sources and conflict in places (K3 active parameters; K3 licence; GLM active parameters).
- Qwen3.8 2.4T licence text not read. The OstrisAI regional-restriction reading is unverified.
- No 2026 information found on Gemma 4, a new Llama release, or Xiaomi MiMo-V2.6-Pro details (size, licence).
- No vendor Arabic-support claims (language lists) found for Kimi K3, DeepSeek V4, GLM-5.3 or MiniMax M3. Qwen's list is from Qwen3 (2025) and may not carry over to 3.8 unchanged.

## 2. Arabic-native and Gulf-built models

### Takeaway
Saudi Arabia's current models (ALLaM 34B in HUMAIN Chat, and humain-m3, a 428B MoE built on MiniMax-M3) are hosted only; the sole open ALLaM is a 2025 7B research preview, and humain-m3 is still absent from HUMAIN's Hugging Face org on 25 Oct 2026. The open-weight Gulf options are the UAE's Jais 3 (32B Apache 2.0, Sep 2026; family up to 375B) and Falcon-H1 Arabic, plus Qatar's Fanar-2-27B (Apache 2.0, Gemma-based), and nearly all quality claims for them come from the vendors.

### Cited Findings
**ALLaM / HUMAIN (Saudi Arabia, PIF-owned HUMAIN; ALLaM originated at SDAIA)**
- HUMAIN Chat launched 25 Aug 2025 on web, iOS and Android, starting in Saudi Arabia and powered by ALLaM 34B. Features include web search, Arabic speech input across dialects, and Arabic/English switching. [official] — [SPA, 25 Aug 2025](https://www.spa.gov.sa/en/N2385004); [HUMAIN on X](https://x.com/HUMAINAI/status/1959973811442356595)
- HUMAIN says Cohere benchmarked ALLaM 34B as "the most advanced Arabic LLM developed in the Arab world". [vendor] — [Economy Middle East](https://economymiddleeast.com/news/saudi-arabia-leads-in-arabic-ai-with-launch-of-humain-chat-and-allam-34b-model/)
- The ALLaM family spans 7B, 13B, 34B and 70B. SDAIA initiated it. [official/press] — [Saudi Gazette](https://saudigazette.com.sa/article/654444/SAUDI-ARABIA/HUMAIN-launches-Arabic-first-AI-app-HUMAIN-Chat-powered-by-ALLAM-34B); paper: [ALLaM, arXiv 2407.15390](https://arxiv.org/pdf/2407.15390)
- Open weights exist only for ALLaM-7B-Instruct-preview: trained from scratch, 4,096-token context, 4T English tokens followed by 1.2T mixed Arabic/English tokens. It is on Hugging Face (ALLaM-AI / humain-ai), dated around 13 Feb 2025, under a research licence. [official model card + aggregator] — [HF model card](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview); [LMMarketCap](https://lmmarketcap.com/model/allam-7b-instruct-preview)
- ALLaM 13B is available as a closed managed API on IBM watsonx.ai. The 70B has no open weights (as of Apr 2026). [practitioner/aggregator] — [LMMarketCap ALLaM report](https://lmmarketcap.com/reports/allam)
- **humain-m3:** an Arabic-focused research preview on HUMAIN Node (playground plus OpenAI-compatible API). It is a 428B MoE with ~23B active parameters, handles text, image and video, was commissioned by HUMAIN and delivered by MiniMax on the MiniMax-M3 lineage, and was further trained on more than 1 trillion Arabic tokens. There are two tiers: Research (thinking, tools, computer use) and Limited (Saudi alignment guardrails, no thinking or streaming). [vendor via press] — [Superpower Daily, 3 Sep 2026](https://superpowerdaily.com/posts/humain-releases-arabic-ai-preview-built-on-minimax-s-m3-lineage)
- HUMAIN's own evaluation of the preview checkpoint averages 89.37% across seven public Arabic benchmarks, against 80.34% for the MiniMax M3 reference, 87.30% for "GPT-5.6 SOL" and 87.34% for "Opus 5". [vendor, preview checkpoint, not independent] — [Superpower Daily](https://superpowerdaily.com/posts/humain-releases-arabic-ai-preview-built-on-minimax-s-m3-lineage)
- Weights: HUMAIN said they "could follow next month under the MiniMax Community License", conditional on safety and alignment work. As of 8 Sep 2026 there was no HF card, checkpoint or licence. HUMAIN's Model Terms (effective 31 Aug 2026) state the preview supplies no weights and does not commit HUMAIN to an open-weight release. [practitioner reading official terms] — [WaveSpeed, 8 Sep 2026](https://wavespeed.ai/blog/ai-news/humain-m3-open-weights/)
- Checked 25 Oct 2026: the humain-ai Hugging Face org lists only ALLaM-7B-Instruct-preview (last updated 14 Jul 2025). There is no humain-m3 checkpoint there. [official] — [Hugging Face: humain-ai](https://huggingface.co/humain-ai)

**Jais (Inception / G42, MBZUAI, Cerebras — UAE)**
- Jais 2 was announced 9 Dec 2025 as a 70B model built from scratch (some sources also list an 8B), available on Inception's Hugging Face. [official] — [MBZUAI announcement](https://mbzuai.ac.ae/news/inception-cerebras-and-mbzuai-release-jais-2-the-next-generation-of-the-worlds-leading-arabic-open-weight-llm/); [Khaleej Times](https://www.khaleejtimes.com/uae/largest-arabic-ai-model-jais-2-what-it-can-do). Training-token figures conflict between sources (1.6T vs 2.6T). — [Annota8](https://annota8.ai/blog/arabic-llm-benchmark-landscape-2026.html)
- The Jais 2 paper is published at EMNLP 2026 (Budapest). [official/peer-reviewed] — [ACL Anthology](https://aclanthology.org/2026.emnlp-main.657/)
- **Jais 3:** Jais-3-32B is a dense model with up to 524,288-token context, under Apache 2.0, with weights published 29 Sep 2026. The family has six base checkpoints from 0.9B to 375B, including two MoE models. It uses a custom architecture (needs remote code) and is served with TP=2 in bf16 on vLLM/SGLang, with reasoning and tool-call parsers. No dialect focus is stated. [practitioner reading official card] — [OrcaRouter, 16 Oct 2026](https://www.orcarouter.ai/blog/jais-3-vs-fanar-2)

**Falcon (TII — UAE)**
- Falcon Arabic was announced 21 May 2025 and built on Falcon 3-7B. Falcon-H1 Arabic followed on 5 Jan 2026 in 3B, 7B and 34B. [press/aggregator] — [Annota8](https://annota8.ai/blog/arabic-llm-benchmark-landscape-2026.html); [Middle East AI News](https://www.middleeastainews.com/p/falcon-3-arabic-ai-model-released)
- Falcon-H1 base models (hybrid attention/Mamba) carry the "Falcon-LLM License", which TII describes as Apache-2.0-based with a responsible-use clause. The licence for the Arabic 34B checkpoint itself was not confirmed. [official] — [HF Falcon-H1-34B-Instruct](https://huggingface.co/tiiuae/Falcon-H1-34B-Instruct); [TII blog](https://huggingface.co/blog/tiiuae/falcon-h1)
- One aggregator lists Falcon Arabic as "announced but not obtainable", which conflicts with reports that it is hosted under tiiuae on HF. [practitioner, conflicting] — [Annota8](https://annota8.ai/blog/arabic-llm-benchmark-landscape-2026.html)

**Fanar (QCRI / HBKU — Qatar)**
- Fanar-2-27B-Instruct: released March 2026, 27B dense, 32,768-token context, Apache 2.0. It was continually pretrained from google/gemma-3-27b-pt on ~166B Arabic and English tokens, then post-trained on ~4M SFT instructions, 280K DPO pairs and ~250K Arabic chain-of-thought reasoning examples. Fanar 2.0 is multimodal (speech, image, poetry), with apps and an API behind an access request. [practitioner reading official card] — [OrcaRouter](https://www.orcarouter.ai/blog/jais-3-vs-fanar-2)

### Inferences
- [inferred] "Saudi-built" and "open weights" do not currently overlap at useful scale. The open ALLaM is a 2025 7B preview under a research licence. The current Saudi flagships (ALLaM 34B in HUMAIN Chat, humain-m3) are hosted only.
- [inferred] The most deployable open Arabic-centric models for self-hosting are Jais 3 (Apache 2.0; 32B fits on 2 GPUs) and Fanar-2-27B (Apache 2.0). Note that Fanar inherits Gemma's base, and humain-m3 is a MiniMax derivative. "Arabic-native" often means an Arabic fine-tune of a foreign base.

### Gaps
- humain-m3 weights are not on HUMAIN's HF org as of 25 Oct 2026. Whether they were published elsewhere (for example under a MiniMax org) was not checked.
- No primary Hugging Face card was fetched for Jais 3 or Falcon-H1 Arabic. Jais 3 details come from a single router-company blog.
- Nothing found on SILMA (SILMA.AI), Noon, or other Saudi startups. The search index returned no relevant results.
- No current ALLaM 34B/70B open-weight plans found.

## 3. Real performance on Saudi dialect, copy and reasoning vs closed frontier models

### Takeaway
There is no independent, current head-to-head of Gulf models against closed frontier models on Saudi dialect generation. The best independent evidence is narrow:
- SAFIR (Oct 2026; 610 Saudi→English translation pairs) found closed models (Gemini 2.5 Pro, GPT-5) strongest overall.
- An Aug 2025 qualitative study found ALLaM 34B drifting to MSA or a hybrid formal register.
- A LoRA study found ALLaM-7B-Instruct produced Saudi dialect for only ~48% of prompts before fine-tuning.

Vendor benchmarks conflict (Jais vs Fanar) or cover preview checkpoints (humain-m3).

### Cited Findings
- **SAFIR** (ArabicNLP 2026, Oct 2026): 610 Saudi–English pairs written by native speakers across Najdi, Hijazi, Southern, Northern and Eastern varieties, with 235 double-reviewed and 12 systems tested zero-shot. Closed-weight LLMs gave the strongest aggregate results: Gemini 2.5 Pro had the top BLEU (34.41) and GPT-5 the top BERTScore (83.60). Rankings vary by split, and Southern varieties are hardest. The abstract does not name the open models tested; Claude, Jais and ALLaM are not mentioned. It tests comprehension/translation, not generation. [independent eval] — [ACL Anthology](https://aclanthology.org/2026.arabicnlp-main.20/)
- **ALLaM 34B via HUMAIN Chat** (arXiv 2508.17378, Aug 2025): a qualitative UI-level evaluation. Najdi and Hijazi performed similarly, but the model tends to reply in MSA or a hybrid formal style where dialect data is sparse. This predates humain-m3. [independent eval, qualitative, small sample] — [arXiv 2508.17378](https://arxiv.org/html/2508.17378)
- **Saudi-Dialect-ALLaM** (arXiv 2508.13525, Aug 2025): baseline ALLaM-7B-Instruct answered in Saudi dialect 47.97% of the time with 32.63% MSA leakage. LoRA fine-tuning on a private Hijazi/Najdi set raised this to 84.21% dialect and 6.21% MSA. Baselines included Jais-13B-Chat, Falcon, Llama-3.1-8B, Qwen-2.5-7B and AceGPT-v2-8B. These are small, old models. [independent academic; figures via Bayanat Labs summary] — [arXiv 2508.13525](https://arxiv.org/pdf/2508.13525); [Bayanat Labs](https://www.bayanatlabs.com/insights/saudi-arabic-dialects-ai)
- **Absher benchmark** (ScienceDirect, 2025): more than 18,000 multiple-choice questions on Saudi regional dialects and proverbs across six task types, testing multilingual and Arabic-specific LLMs zero-shot. Model-level results were not retrieved. [independent eval] — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1110016825012487)
- **Vendor disagreement:** QCRI reports Fanar-2-27B at ArabicMMLU 74.67, Belebele 86.81 and IFEval 82.97. Inception/IFM's card reports the same model at 66.3, 61.8 and 49.8 using its own harness. IFM's agentic table shows Jais-3-32B far ahead of Fanar-2 (e.g., SWE-bench Verified 72.4 vs 0.4), but Fanar was not built for agentic work. Neither model has an Artificial Analysis entry, an arena score or independent replication. Run dates are not given. [vendor, conflicting] — [OrcaRouter, 16 Oct 2026](https://www.orcarouter.ai/blog/jais-3-vs-fanar-2)
- **humain-m3** claims beating closed frontier models on seven Arabic benchmarks (89.37 vs ~87.3). This is a vendor-run evaluation of a preview checkpoint on public benchmarks, which carry contamination risk. [vendor] — [Superpower Daily](https://superpowerdaily.com/posts/humain-releases-arabic-ai-preview-built-on-minimax-s-m3-lineage)

### Inferences
- [inferred] Public multiple-choice Arabic benchmarks (ArabicMMLU, Belebele) are saturated and probably contaminated. They also measure MSA comprehension, not Saudi-dialect copywriting. Vendor gaps of a few points say little about marketing-copy quality.
- [inferred] For Saudi dialect copy and reasoning, the evidence still favours closed frontier models, with Arabic-native models competitive mainly on MSA knowledge and cultural alignment. Any open-model choice for Saudi-facing copy should be validated with native-speaker review on the actual task.
- [inferred] Arabic-native models' main documented failure mode is register drift to MSA, so prompts should state the dialect explicitly and outputs should be checked for it.

### Gaps
- No independent 2026 study comparing Jais 3, Fanar 2, Falcon-H1 Arabic, humain-m3 and closed frontier models on Saudi dialect generation.
- No practitioner tests with stated sample sizes found for marketing or copy tasks.
- SAFIR's full model list (whether Jais, ALLaM or Qwen were included) was not retrieved.

## 4. Hosting in KSA and hardware needs

### Takeaway
HUMAIN is the main in-Kingdom option: AMD MI355X GPU-as-a-service is live, Nvidia GB300 sites in Riyadh and Dammam were targeted for Q2 2026, a Qualcomm inference build-out began in 2026, and humain-m3 is offered as a hosted API on HUMAIN Node. Capacity figures and export-licence status remain partly unconfirmed. The 1T+-class open models need datacenter multi-GPU nodes, which rules out on-prem servers for most Saudi SMEs.

### Cited Findings
- AMD Instinct MI355X infrastructure on Cisco networking is running in Saudi Arabia and serving HUMAIN customers as GPU-as-a-service for training and inference. [official] — [AMD Newsroom](https://newsroom.amd.com/news/amd-cisco-humain-expand-saudi-arabia-ai-infrastructure/)
- HUMAIN and Qualcomm plan 200 MW of AI200/AI250 inference racks starting in 2026, serving the Kingdom and global customers. [official] — [Qualcomm, Oct 2025](https://www.qualcomm.com/news/releases/2025/10/humain-and-qualcomm-to-deploy-ai-infrastructure-in-saudi-arabia-)
- Riyadh and Dammam data centres were targeted for early/Q2 2026 at an initial ~100 MW each. One tracker reports 18,000 Nvidia GB300 chips, but no public statement confirms they are running at that scale. Export licences were reported as pending US approval. [press/practitioner] — [Al Arabiya, Aug 2025](https://english.alarabiya.net/News/saudi-arabia/2025/08/26/saudi-arabia-s-humain-to-open-data-centers-with-us-chips-in-early-2026); [Safeguard analysis](https://safeguard.sh/resources/blog/saudi-arabia-humain-vision-2030-ai-data-centres-power-and-chips)
- HUMAIN secured 211 plots of land for data centres (Mar 2026). Capacity targets conflict: 1.9 GW by 2030 vs 1 GW by 2027 and 6 GW by 2030. [press] — [DCD](https://www.datacenterdynamics.com/en/news/humain-secures-211-plots-of-land-in-saudi-arabia-for-data-centers/)
- humain-m3 is available as a hosted, OpenAI-compatible API on HUMAIN Node (limited preview). [vendor] — [Superpower Daily](https://superpowerdaily.com/posts/humain-releases-arabic-ai-preview-built-on-minimax-s-m3-lineage)
- Hardware: Kimi K3 needs more than 1 TB just for weights and at least 8 H100/B200 GPUs, and a 2.4T MoE "is not a commodity local model" (Jamin Ball). The 27B Qwen is the practical local option. [practitioner] — [Latent Space](https://latent.space/p/ainews-qwen-38-max24t-and-27b-new). Caveat [inferred]: 8× H100 is only 640 GB, so ">1 TB of weights on 8 H100s" works only with heavy quantization. Read the claim as 8× B200/H200-class.
- Qwen ships official FP8 builds of Qwen3.8-2.4T and 27B, which roughly halves memory against bf16. [official] — [Hugging Face: Qwen org](https://huggingface.co/Qwen)
- Jais-3-32B serves in bf16 with tensor parallelism 2, i.e. two GPUs. [practitioner reading official card] — [OrcaRouter](https://www.orcarouter.ai/blog/jais-3-vs-fanar-2)

### Inferences
- [inferred] Rough rule from weight sizes: about 2 bytes per parameter at bf16, 1 at FP8 and about 0.5 at 4-bit, plus KV-cache headroom.
  - **27–35B** (Jais-3-32B, Fanar-2-27B, Qwen3.8-27B): ~55–70 GB at bf16, so one 80 GB GPU is tight and two are comfortable. One GPU at FP8 or 4-bit is easy.
  - **70B:** ~140 GB at bf16 needs 2× 80 GB. One 80 GB GPU at FP8 (~70 GB) leaves almost no KV-cache room. 4-bit (~35–40 GB) is the comfortable single-GPU option.
  - **~430B MoE** (humain-m3): ~430 GB at FP8 fits one 8× H100 node (640 GB).
  - **675–753B** (Mistral Large 3, GLM-5.3): ~0.7–0.75 TB at FP8 does not fit 8× H100. It needs 8× H200 (~1.1 TB), 8× B200, or 4-bit on H100s.
  - **1.6–2.8T** (DeepSeek V4 Pro, Qwen3.8-2.4T, Kimi K3): ~1.6–2.8 TB at FP8 needs multiple nodes. At ~4-bit (~0.8–1.4 TB), one 8× B200 node (~1.4 TB) works, and 8× H200 is borderline at the top end.
  - MoE active parameters set speed and cost per token, not memory. All experts must be resident.
- [inferred] For in-Kingdom processing under PDPL data-residency concerns, the options are: (a) HUMAIN-hosted APIs or GPU-as-a-service; (b) self-hosting a 27–70B Apache-licensed Arabic model (Jais 3, Fanar 2, Qwen3.8-27B) on local cloud GPUs; (c) frontier closed models via in-region cloud regions, a topic not researched here.

### Gaps
- No pricing or availability details found for HUMAIN's GPU-as-a-service or HUMAIN Node API.
- No data gathered on other Saudi GPU clouds (e.g., stc/center3, Saudi hyperscaler regions from Google, Microsoft, Oracle or AWS) offering open-model hosting.
- Whether the GB300 Riyadh/Dammam sites are actually live as of Oct 2026 is unconfirmed.
- Hardware guidance above is my own arithmetic, not from a sizing source, apart from the Kimi K3 and Jais 3 notes.
