# Arabic anti-slop / unslop research (2026-11-26)

Author: unslop-research. Extends `research/notes/arabic-ai-slop-and-poetry/` and `skills/saudi-context/references/language/arabic-slop.md`. It does not repeat them.

## Method and trust level

- **Primary-verified** means I fetched the paper's abstract or PDF text directly (arXiv, Al Jazeera PDF) on 2026-11-26. These claims carry a confidence of high or medium.
- **Search-summary-only** means the `search_web` tool returned a synthesised summary with opaque redirect links. Treat these as **unverified** leads. In this session several such summaries contained invented-looking detail (a benchmark described from memory, a typo'd Arabic phrase presented as a quote). None of them may be cited in a guide without a fetched primary source.
- Tags follow `arabic-slop.md`: **[A]** language authority or style guide, **[D]** measured in detection research, **[P]** practitioner or press, **[W]** practice only. Source labels follow `core/sources.md` (**verify**, **unverified**, **secondary-only**, **inferred**).
- Not done: no newsroom guide other than Al Jazeera's was fetched. BBC Arabic, Asharq, Okaz, Al Riyadh and academy sources were not reachable through the tools used, so they are **unverified** gaps. arXiv's API rate-limited (HTTP 429) late in the session, so a few planned queries were skipped.

## 1. Detection and human-likeness evidence

| # | Finding | Source | Date | Confidence |
|---|---|---|---|---|
| D1 | ALHD (405K+ samples, news, social media and reviews, MSA and dialect, 3 LLMs). Fine-tuned BERT averages about 0.89–0.91 accuracy. Zero-shot and few-shot LLM judges sit at chance, about 0.45–0.51 accuracy (ALLaM-7B few-shot 0.510, gpt-oss-20b 0.50, Gemma-3-12B zero-shot 0.39). More data does not help the prompted LLMs (flat at 0.499). BERT drops to 0.617 on the SANAD+ANAD cross-genre split. | [arXiv 2510.03502](https://arxiv.org/abs/2510.03502), Tables 10 and §9.6–9.7 | 2025-10-03 | High [D]. Models only, not readers. |
| D2 | The Arabic AI Fingerprint: formal abstracts reach 99.7–99.9 F1 (Jais, GPT-4). Social-media detection is weaker. Multi-class F1 on social posts: Llama 95.4, Jais 94.2 precision and 80.7 recall, OpenAI 81.5, ALLaM 66.5. LLM social posts are 25–72% of human length. Top-word repetition: LLM abstracts exceed 3,000 occurrences for the top words versus under 2,000 for human ones. Title-only generation repeats most. Polishing human text resembles human text most. | [arXiv 2505.23276](https://arxiv.org/abs/2505.23276), §5.1–6.2 (published in *Expert Systems with Applications*, DOI 10.1016/j.eswa.2025.130644) | 2025-05-29 | High [D]. |
| D3 | The same paper cites an Arabic detector at 98.4% accuracy against GPTZero's 62.7%, and diacritics breaking detectors. The Fingerprint paper reports these figures second-hand (its refs 16 and 17). | arXiv 2505.23276 §2 | 2025 | Medium. The figure is already in `translationese-and-llm-tells.md`; I did not fetch the original AIRABIC paper. |
| D4 | AbjadGenEval shared task (2026): the best simple system (E5-large with mean pooling) reached F1 0.75 on the test set. Human texts average 632 words and machine texts 303, so length is a strong confound. | [arXiv 2603.10007](https://arxiv.org/abs/2603.10007) | 2026-02-17 | Medium. A team paper, not the task overview. |
| D5 | Detectors are unreliable across languages. English-language evidence: they flag non-native English as AI, and paraphrasing evades them. Arabic-specific replication of the non-native bias was not found. | [2304.02819](https://arxiv.org/abs/2304.02819), [2303.13408](https://arxiv.org/abs/2303.13408), [2303.11156](https://arxiv.org/abs/2303.11156) | 2023 | High for English, **inferred** for Arabic. |
| D6 | Dialect and cultural benchmarks measure model competence, not naturalness: Absher ([2507.10216](https://arxiv.org/abs/2507.10216)), SaudiCulture ([2503.17485](https://arxiv.org/abs/2503.17485)), DialectalArabicMMLU (Saudi included; 19 open models of 1B–13B show large dialect gaps; [2510.27543](https://arxiv.org/abs/2510.27543)), Alexandria (13 countries, city-level, human-translated, 107K turns; [2601.13099](https://arxiv.org/abs/2601.13099)), EN→dialect MT on MADAR with 16 dialects, with the authors flagging contamination and weak automatic metrics ([2611.02271](https://arxiv.org/abs/2611.02271)). | arXiv abstracts | 2025–2026 | High that they exist, high that none grades prose naturalness. |
| D7 | I found no published native-reader preference study for Arabic LLM prose, and no Arabic study that tests a rewrite pass (humaniser) against readers. | Searches on arXiv, ACL Anthology (indirect) | 2026-11-26 | Absence of evidence, **unverified**. |

**Reading D1–D7:** a detector is not a quality gate. Prompted LLM judges are at chance. Trained detectors fail outside their genre. Length alone separates samples. Polished human text is the hardest case. For delivery, native review is the gate. The repo's tags [D] measure models and say nothing about reader taste; keep that caveat.

## 2. Additional tells

Only items with a primary or editorial source are tagged [A] or [D]. Items from search summaries are [W] or **unverified**.

| Tell | Evidence | Tag | Proposed action |
|---|---|---|---|
| Passive voice. CORRECTION: a search summary said Al Jazeera's guide defends the passive. The PDF says the opposite for news: «نتفادى صيغة المبني للمجهول إلا للضرورة» (avoid the passive except of necessity; it hides the actor), p. 29. | Al Jazeera Institute guide (PDF, 2025), fetched and checked. The summary's «من طرف» and comma quotes were not found in the PDF. | [A] for the avoid-passive rule in news; **unverified** for the rest | Keep «يتم» row. Add the news-copy caveat only. |
| Comma before the last «و» (Latin serial comma carried over) | Already in the guide. | [A] | No change. |
| Latin `,` and `?` mixed into Arabic text, straight quotes, English-style `—` em dashes | A search summary asserted this is a reliable tell. No primary source found. The em-dash habit is attested for English; I did not verify it for Arabic output. | [W] **unverified** | Do not add as a tell. Add as a mechanical check (`،` `؟` `؛`, guillemets or the project's quote style). The typography owner is `localization/arabic-ui.md`. |
| Redundant pronoun («هو»/«هي»), literal connectors, prepositional interference | Generic translationese literature summary, no Arabic primary source fetched. | [W] **unverified** | Candidate, hold until a primary source is found. |
| Structure: intro, three headed points, summary conclusion; bold-heading and bullet scaffolding | Search summaries and the existing [P] rows. Existing guide has «في الختام» and uniform paragraphs. | [P] | Add one row for "headed-bullet scaffolding where prose would do" with a [P] tag. |
| Emoji and exclamation habit | No Arabic source found. | [W] **unverified** | Do not add. |
| Fake-dialect: MSA grammar with a few dialect particles; MSA–dialect hybrid | Already covered at the 31-prompt benchmark in the guide and `saudi-dialect-register-failures.md`. | [D] | No change. |
| Saj' abuse and repeated parallelism | No primary source found. Existing poetry and marketing notes touch rhyme. | [W] | Optional [W] row: «سجع» used as filler in slogans. |

## 3. Workflow: what is supported

| Practice | Evidence | Confidence |
|---|---|---|
| Draft in Arabic from facts, not translate English copy. Rationale: multilingual models route through English-like internal representations (Llama-2 study), and translation inherits source syntax. | [arXiv 2402.10588](https://arxiv.org/abs/2402.10588), 2024 (Llama-2 only). The leap to "Arabic output is more translationese when drafted in English" is **inferred**, not tested for Arabic. | Medium for the mechanism, low for the Arabic-specific effect |
| Human post-editing and review as the final stage | Wikimedia practice (raw machine translation is not acceptable) came from a search summary only. The repo's translation workflow already has LISA-style QA in `research/reports/translation-workflow-2026-11-22.md`. | **secondary-only**, **unverified** |
| Termbase locks, glossary and number or entity preservation | Standard localisation practice, already in repo; no Arabic-LLM-specific study. | [W] |
| Few-shot with native text | ALHD: few-shot did not rescue LLM detectors (D1). That is about detection, not generation. No Arabic generation study found. | **unverified** |
| Back-translation as a check | No Arabic evidence found. It catches meaning drift, not tone. | [W], **inferred** |
| Generic "sound human" prompts | No supporting Arabic evidence. D2 shows polishing human text preserves human-like statistics, which supports "edit human text" over "generate then disguise". | **inferred** |
| Rewrite or humaniser passes | English evidence says paraphrasing defeats detectors (D5), so a rewrite pass changes detectability. It does not show the result reads better to a native reader. Do not equate "passes a detector" with "reads well". | High for English detection, none for Arabic quality |
| Native Arabic prompts | A search summary gave a plausible prompt template (role, task, register, constraints). No benchmark supports it. | **unverified**, [W] |

## 4. Saudi specifics (only where different)

- Official letters: the repo already holds the formulas in `examples/b2g-letter.md`, `language/dialects.md` and `communication-defaults.md`. Two search summaries (citing momah.gov.sa and ksu.edu.sa) gave **different** closing formulas by rank («ولمعاليكم تحياتي»، «وتقبلوا أطيب تحياتي»، «وتفضلوا بقبول فائق التحية والتقدير»). The links did not resolve to a document I could read. Do not add formulas from this note. Treat as **unverified**; if the owner wants a rank table, fetch the ministry's correspondence guide directly.
- Register risk: the 31-prompt Saudi-dialect benchmark finding (about half marks, hybrid MSA–dialect) is already in the guide. Absher and SaudiCulture test comprehension, not generation. Do not generalise from them to "models write Saudi well or badly".
- Do not claim Najdi or Hejazi tells without a source. Word-level regional markers in `dialects.md` stay owner-reviewed.

## 5. Open resources and what to borrow

- English-language lists of AI-writing signs (Wikipedia "Signs of AI writing", WikiProject AI Cleanup): a model for evidence-graded tells. There is no Arabic equivalent I could verify. Borrow the structure: tell, example, how reliable.
- ALHD dataset and code, and the Fingerprint paper's word-frequency method: borrow the method to build a **Saudi corpus check** (top-word repetition versus a native sample), not a detector.
- Alexandria (human-translated, city metadata, public prompts and guidelines): borrow its translation and revision guidelines as a native-review protocol template.
- Arabic "humanizer" prompts and tools on the web and GitHub: only search-summary evidence, and the prompt shown mixed English-style advice with Arabic examples. Not endorsed.

## 6. Ten strongest findings

1. Prompted LLM detectors are at chance on Arabic (ALHD, about 0.45–0.51); more data does not help them.
2. Trained detectors reach about 0.9 but fall to 0.617 on a cross-genre split.
3. Formal abstracts are detectable at 99%+; casual social text is much harder (ALLaM 66.5 F1).
4. Polishing human text resembles human text most; title-only generation repeats words most.
5. Machine text is shorter than human text in social media (25–72%), and length confounds detection (AbjadGenEval, 303 vs 632 words).
6. Commercial detector GPTZero scored 62.7% on Arabic in a cited study, and diacritics break detectors (second-hand).
7. In English, detectors flag non-native writing and paraphrase defeats them. Arabic replication was not found.
8. Al Jazeera's guide says to avoid the passive in news except of necessity (p. 29). A search summary claimed the opposite and was wrong.
9. No Arabic reader-preference study of LLM prose or of rewrite passes exists in what I could reach.
10. Dialect benchmarks (Absher, DialectalArabicMMLU, Alexandria, MADAR MT) test understanding or translation, not natural prose.

## 7. Suggested changes to `arabic-slop.md`

- **Add:** a note under "Defaults" that detectors are not a quality gate (D1, D2, D4). Add the news-copy passive caveat (Al Jazeera, p. 29). Add one [P] row for headed-bullet scaffolding. Add a mechanical typography check (Arabic comma, question mark, quotes) pointing to `arabic-ui.md`, labelled **unverified**.
- **Change:** the "Density words" paragraph can cite the 3,000 vs 2,000 repetition figure from the Fingerprint paper, tagged [D].
- **Cut:** nothing has enough evidence to cut. The [W] rows stay as they are.
- **Do not add:** emoji and exclamation habits, saj' abuse, Latin-punctuation-as-proof, "native Arabic prompt" templates, official-letter closings from search summaries.

## 8. Unverified claims to keep out of the guide

- Any claim from `search_web` summaries about overused connectors, punctuation, native prompts, Wikimedia policy and ministry closing formulas.
- The original AIRABIC paper (GPTZero 62.7%, diacritics dropping accuracy to about 30%): second-hand only.
- "LLMs omit pronouns less than Arabic speakers do" and other translationese statistics: no Arabic primary source.
- Efficacy of any rewrite pass, few-shot native text, back-translation or Arabic-first drafting for Arabic reader preference.
