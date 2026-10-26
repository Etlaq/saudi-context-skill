# Arabic LLM landscape, October 2026

Review date: 25 October 2026. For maintainers choosing models for Saudi copy, customer service, translation and software. This is an evidence synthesis, not a benchmark run or a certification of Arabic quality.

## Follow-up correction, 26 October 2026

Google's current model documentation lists `gemini-4-argon` as a stable flagship reasoning model, updated October 2026: https://ai.google.dev/gemini-api/docs/models/gemini-4-argon . The model list also says Gemini 2.5 models are not deprecated and will continue to be served until further notice, with access limited to users who previously used them: https://ai.google.dev/gemini-api/docs/models . These vendor pages were checked through indexed text on 26 October. They supersede the older research note's restricted-Argon and completed-2.5-shutdown claims and correct the incomplete Gemini candidate list below. They do not establish a Saudi-generation ranking or Saudi processing location. The original 25 October synthesis is retained below as a historical record.

## Recommendation and its limits

Default to a frontier closed model for Arabic generation. The maintainer's judgement is that most open models, including Arabic-focused models, are noticeably weaker and only the largest open-weight frontier models come close (**inferred**). This is a starting preference, not a demonstrated ranking of current models on Saudi dialect. Test competing models on the team's own Saudi tasks with native Saudi raters before committing to one.

Open weights, self-hosting, contractual terms, cost and in-Kingdom processing can change the choice. A small specialised model may suit a narrow task after testing. Neither parameter count nor an Arabic brand establishes quality. A hosted API for an open-weight model does not make its processing local.

The three research notes below are the frozen inputs to this synthesis. Their labels are not the reference-file label vocabulary. This report uses the labels in `references/core/sources.md`: **secondary-only** for secondary coverage, **unverified** for unresolved claims and **inferred** for recommendations. A vendor publication establishes what the vendor offers or reports, not an independent performance result.

## Current closed-model landscape

| Family | Evidence available on 25 October | What it does not establish |
|---|---|---|
| Claude | Anthropic's newsroom lists Mythos/Fable 5.1, Opus 5.5, Sonnet 5.5 and Haiku 5.5. The Opus page confirms Opus 5.5 availability on Claude and the API. | No current Saudi-dialect comparison or Arabic-specific score was established by this review. Check access separately for restricted tiers. |
| GPT | OpenAI's release index dates GPT-6.1 Sol to 29 September 2026. Its announcement describes it alongside GPT-6 Astra and GPT-6 Luna. | General coding and professional-work scores do not rank Saudi writing. Access to each tier and deployment region must be checked. |
| Gemini | Google's model documentation lists stable `gemini-3.8-flash` and preview `gemini-3.1-pro-preview`. The Flash page dates its latest update to September 2026. | A stable Flash endpoint is not evidence that a rumoured Gemini 4 Pro is publicly available, or that Gemini runs in Dammam. |
| Grok | The Grok 4.7 announcement and model card, dated 21 September 2026, establish a current release. | The sources reviewed do not establish Saudi-dialect leadership. |

The follow-up primary-source checks resolve some gaps in the notes: the GPT-6.1 Sol and Gemini 3.8 Flash pages are publicly indexed, and Grok 4.7 has a primary model card. Search-index text was available in this session; that is not a full audit of each system card. Do not carry forward the notes' blanket claim that these lineups have only secondary support.

## Open-weight frontier models

| Candidate | Established or reported status | Remaining qualification |
|---|---|---|
| Qwen3.8-2.4T-A95B | Qwen's Hugging Face model page states 2.4T total and 95B active parameters. Its LICENSE is titled Qwen3.8-Max License. The note's official organisation listing also records an FP8 build. | The licence is custom, not a blanket Apache clearance. Indexed terms include attribution and a separate-licence condition for certain larger model-service or AI-work-assistant businesses. Review the full current licence for the actual deployment (**verify**); the notes' alleged regional ban remains **unverified**. |
| Kimi K3 | Moonshot's model page describes an open-weight native multimodal model with 2.8T total parameters and up to a one-million-token context, under the Kimi K3 License. | The conflicting revenue and attribution thresholds in secondary comparisons are not settled here. Read the actual licence before commercial use (**verify**). |
| DeepSeek V4 / V4.1, GLM-5.3, MiniMax M3 | Current candidates reported in the notes, with secondary accounts of versions, sizes and licences (**secondary-only**). | Primary checkpoint cards and exact terms were not established in this synthesis. Do not promote the notes' size or licence claims into production requirements. |
| Mistral Large 3, gpt-oss, smaller Qwen and other local candidates | Useful families to consider where self-hosting matters; the notes contain dated secondary coverage (**secondary-only**). | There is no current Saudi-generation head-to-head across all these candidates in the evidence reviewed. |

The Qwen3 blog names Najdi among supported languages and dialects, but it describes the 2025 Qwen3 generation. It is not a Saudi-quality measurement for Qwen3.8. Coding or general-reasoning rankings for Qwen and Kimi are not Arabic-copy rankings.

Large MoE models are not small local models because few experts activate per token. Deployment needs sizing for the full checkpoint, quantisation, cache, context length and concurrency (**inferred**). This report makes no GPU-count or latency promise.

## Saudi and Gulf models

| Family | Evidence and availability | Practical caution |
|---|---|---|
| ALLaM / HUMAIN Chat, Saudi Arabia | SPA's 25 August 2025 announcement identifies ALLaM 34B as powering HUMAIN Chat. HUMAIN's Hugging Face organisation lists ALLaM-7B-Instruct-preview. | The open 7B card's metadata says Apache-2.0 while its body points to a LICENSE file. That file was not established in the earlier licence review. Do not replace this uncertainty with the notes' categorical “research-only” claim (**unverified** terms). The hosted 34B product is not the 7B checkpoint. |
| HUMAIN M3, Saudi Arabia | HUMAIN's 3 September 2026 announcement describes a 428B MoE on the MiniMax-M3 lineage, further pretrained on over one trillion Arabic-native tokens. Node offers `humain-m3` as a research/limited preview through a playground and an OpenAI-compatible API. | Its claimed advantage on seven public Arabic benchmarks is vendor-run, not an independent Saudi-dialect result. No M3 checkpoint was found on HUMAIN's Hugging Face organisation in the notes; that is not proof no weights exist anywhere. |
| Jais, UAE | Jais 2 has an MBZUAI release announcement and a paper. The current Jais-3-32B card describes a 32B-class dense model with a 512K context and publishes its own comparison table. | Treat that table as developer evaluation, not independent replication. Confirm the exact checkpoint, licence and serving requirements before adoption (**verify**). |
| Fanar, Qatar | QCRI's Fanar-2-27B-Instruct card identifies a 27B Gemma-3-derived model, a 32,768-token context and Apache 2.0. It claims MSA and Gulf, Levantine and Egyptian dialect support. | Dialect support is a vendor claim, not proof of Saudi copy quality. Check the checkpoint and base-model terms together (**verify**). |
| Falcon, UAE | TII's 5 January 2026 Falcon-H1-Arabic announcement describes 3B, 7B and 34B hybrid Mamba-Transformer models. | Its claimed benchmark leadership is vendor evidence. Do not apply the base Falcon-H1 licence to an Arabic checkpoint without checking that checkpoint's terms (**verify**). |

Fanar scores quoted by QCRI differ substantially from those in the Jais comparison, as recorded in the notes. Different harnesses, settings and task versions can produce different results; this review does not identify the cause. Do not select one table silently or imply misconduct.

## Saudi-dialect evidence

The clearest generation-specific study in the notes is *Beyond Fluency* (30 August 2026). Its abstract confirms 31 expert-authored Saudi prompts and 124 model-prompt evaluations across Claude Opus 5, Gemini 3.7, GPT-5.6 and Kimi K3. Macro scores range from 42.7% to 53.1%; none exceeds 55% on that study's rubric. Ambiguous framing accounts for 37.3% of recorded errors and hallucination for 11.2%.

These are rubric scores, not population accuracy or a probability that an answer is acceptable. The study is small, authored by a commercial data-services team, and tests older closed-model versions. The notes flag prompt pre-screening and missing inter-rater reliability. It does not establish that current Claude is worst, that any current model is reliably good, or that Kimi and the other models are statistically tied.

Other evidence measures different things:

- SAFIR (ArabicNLP 2026) studies Saudi-to-English translation, not generation. Its abstract reports strong aggregate results for Gemini 2.5 Pro and GPT-5. That cannot establish today's best marketing-copy model.
- The Absher benchmark uses synthetic multiple-choice items and older small open models; the notes record limited human review and uneven regional coverage. Do not treat the study title as an MOI endorsement or the dataset as an Absher integration.
- The 2025 ALLaM studies report register drift toward MSA or improvement after task-specific fine-tuning. They do not evaluate HUMAIN M3 or today's whole frontier.
- ArabCulture-Dialogue covers multiple countries and dialects. Its dialect-versus-MSA finding is a warning about generalisation, not a Saudi vendor ranking.

No independent comparison of all current closed models, the largest open checkpoints and current Gulf releases on Saudi generation was established. That gap is why the maintainer preference stays **inferred**.

## In-Kingdom processing

The research did not confirm a closed frontier model processing requests entirely inside Saudi Arabia. That is a limit of the evidence, not a claim that such a deployment is impossible or unavailable.

Google's Dammam region exists, with access conditions documented by Google, but region existence does not establish Gemini availability there. Microsoft announced Saudi Arabia East for November 2026 and AWS a Saudi region target of December 2026; both are future relative to this review. Oracle and other Saudi infrastructure are relevant hosting options, but this review did not confirm a specific frontier-model endpoint on them.

HUMAIN Node is an available preview access route. A Saudi provider name or local GPU announcement is not, by itself, evidence that a particular request, log, backup and support workflow stay in-country. For either a managed API or self-hosting, obtain model/service-region documentation, contractual processing locations and retention/subprocessor details before promising local processing (**verify**).

PDPL transfer safeguards and sector-specific cloud requirements are owned by `references/compliance/data-protection.md`. Do not imply that PDPL universally requires local hosting, that local hosting alone establishes compliance, or that “OpenAI-compatible” means a service is hosted by OpenAI.

## Why evals lag or mislead

- Version lag and missing candidates: the May 2026 HELM Arabic Enterprise article lists older GPT, Claude and Gemini versions. A score belongs to its dated checkpoint and settings, not its vendor's newest model.
- Task mismatch: MSA multiple-choice knowledge is not Saudi dialect generation, transcreation, poetry or customer service. HELM Enterprise's legal tasks cover UAE law, not Saudi law; its finance questions were machine-translated.
- Reasoning and prompting: thinking modes, token budgets, option labels, quantisation and serving settings can change comparisons. The notes record disabled thinking modes in HELM.
- Evaluator incentives: Stanford's HELM Arabic work was co-developed with Arabic.AI, whose model appears in the comparison. Inception, a Jais developer, co-runs AraGen. These affiliations should be visible; they do not automatically invalidate results.
- Judge reliability: AraGen's launch article reports limited judge-human agreement, including a best Cohen's kappa of 0.46. That is a finding for that judge setup, not every current Arabic evaluator.
- Public datasets can be contaminated, and translated or synthetic items can have quality problems. This is a risk, not evidence that a particular checkpoint cheated. BALSAM's blind sets and AraGen's delayed release address part of that risk.
- BALSAM's official report index lists October 2026 reports, but their model-level tables were not read in the research. Do not call that index stale merely because its current results were unavailable. OALL's live ranking and refresh date also remain unconfirmed.

Published leaderboards can lag and are often vendor-run or co-run. Use them to shortlist, with date, owner, model version and settings attached. Test on the team's own Saudi tasks with native raters. Blind comparisons should cover the actual audience, register, region and domain, with domain experts for consequential content. Retain outputs and settings, compare quality with cost and latency, and retest when model versions change (**inferred** recommendation). This report defines no scoring threshold or automated evaluation pipeline.

## Sources and unresolved checks

Research inputs, including detailed citations and access limitations:

- `research/research_notes/Arabic LLM landscape October 2026/frontier_closed_models.md`
- `research/research_notes/Arabic LLM landscape October 2026/open_and_arabic_models.md`
- `research/research_notes/Arabic LLM landscape October 2026/arabic_evals_and_limits.md`

Primary follow-up pages read through indexed text on 25 October 2026:

- Anthropic: https://www.anthropic.com/news ; https://www.anthropic.com/claude/opus
- OpenAI: https://openai.com/index/introducing-gpt-6-1-sol/ ; https://openai.com/research/index/release/
- Google: https://ai.google.dev/gemini-api/docs/models ; https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash
- Grok: https://x.ai/news/grok-4-7 ; https://media.x.ai/v1/website/4p7card-5eccc980.pdf
- Qwen: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B ; licence: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/raw/main/LICENSE
- Moonshot: https://www.kimi.ai/ai-models/kimi-k3
- ALLaM: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview/raw/main/README.md
- HUMAIN: https://node.humain.com/ ; https://www.humain.com/en/news/humain-unveils-humain-m3--a-frontier-arabic-language.html
- Jais: https://huggingface.co/inception42/Jais-3-32B
- Fanar: https://huggingface.co/QCRI/Fanar-2-27B-Instruct
- Falcon: https://huggingface.co/blog/tiiuae/falcon-h1-arabic
- Beyond Fluency: https://arxiv.org/abs/2608.29990 ; https://arxiv.org/pdf/2608.29990
- HELM Arabic Enterprise: https://crfm.stanford.edu/2026/05/26/helm-arabic-enterprise.html

Other key sources recorded in the notes:

- SPA, HUMAIN Chat: https://www.spa.gov.sa/en/N2385004
- Qwen3 dialect list: https://qwenlm.github.io/blog/qwen3/
- SAFIR: https://aclanthology.org/2026.arabicnlp-main.20/
- Absher: https://arxiv.org/abs/2507.10216v2
- ALLaM qualitative study: https://arxiv.org/html/2508.17378 ; dialect fine-tuning: https://arxiv.org/pdf/2508.13525
- ArabCulture-Dialogue: https://arxiv.org/abs/2605.00119v1
- BALSAM reports: https://benchmarks.ksaa.gov.sa/reports ; paper: https://aclanthology.org/2025.arabicnlp-main.21.pdf
- AraGen methodology: https://huggingface.co/blog/leaderboard-3c3h-aragen
- OALL: https://huggingface.co/spaces/OALL/Open-Arabic-LLM-Leaderboard
- Arabic evaluation survey: https://arxiv.org/html/2510.13430v2

Still open: current BALSAM report contents; live OALL rankings; complete checkpoint licences; independently replicated Saudi-generation results; model-specific Saudi serving locations; current pricing, production SLAs and capacity. Do not fill these gaps from a brand name, a roadmap or a general leaderboard.
