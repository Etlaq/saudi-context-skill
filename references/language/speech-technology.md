# Speech technology: Arabic speech-to-text and text-to-speech

Speech-to-text (ASR) and text-to-speech (TTS) for Saudi work, for products (voice agents, transcription, IVR) and content (dubbing, narration, subtitles). Pick by language register and channel, not by vendor ranking: no independent public benchmark ranks Saudi-dialect accuracy, so every vendor claim here is **secondary-only** unless an independent source is named.

Voice-over workflow, creator licensing, AI-media review and subtitle RTL handling are owned by `../business/content-production.md`; point there rather than duplicating. Voice and recording consent sit under PDPL (`../compliance/data-protection.md`).

## Defaults

- Choose the register before the vendor: MSA for official or formal audio, Saudi spoken Arabic for conversational or marketing audio (`dialects.md`). Most services expose "Arabic" or specific locales, not a "Saudi dialect" switch.
- Locale codes differ per provider and mean different things: `ar-SA`, `ar-AE` (Gulf), `ar-EG`, `ar-XA`/`ar-001` (MSA, generic). An `ar-SA` voice is not proof of Saudi dialect quality; test it.
- Batch transcription, realtime/streaming and subtitles are different jobs with different models and pricing. Check which mode a documented feature applies to.
- Telephony (8 kHz) and studio audio need different models. Some providers ship a dedicated telephony model.
- For products serving Saudis, run a small in-house eval set of your own audio before choosing a vendor (below). Vendor accuracy percentages are **secondary-only**.
- Voice-over for campaigns: human casting, direction and native review are covered in `../business/content-production.md`. Synthetic voice is an option where disclosure and consent rules are met.
- Never clone a real person's voice without documented consent; providers gate cloning features and PDPL treats voiceprints as sensitive data (below).

## Decision guide

- Call-centre transcription or IVR over phone audio → check for an 8 kHz/telephony model and speaker diarization before testing anything else.
- Voice agent or live assistant → need streaming ASR and streaming TTS with low latency plus code-switching (Arabic-English mid-sentence). Test code-switching explicitly.
- Media subtitling or dubbing → batch ASR plus human review; export/segment per `../business/content-production.md`.
- Content needing a Saudi voice → prefer a voice documented as Saudi/Gulf (`ar-SA`, vendor-labelled Najdi/Hijazi, or a Saudi voice actor via `../business/content-production.md`). Where only `ar-XA`/`ar-001` (MSA) exists, do not claim Saudi dialect output.
- Quranic or religious recitation evaluation → a general ASR model is a poor fit; dedicated Quranic ASR exists (below) because tajweed and diacritics change the error surface.
- Voice cloning of a real person → consent contract first, then provider verification flow; keep provenance records and a takedown path.
- Saudi data residency required → verify residency per provider contract; vendor marketing claims alone are **secondary-only**.

**Ask the user when:** the audio channel (phone vs studio) is unknown; the required register (MSA vs dialect) is unclear; a real person's voice will be cloned; or the output must be marketed as "Saudi dialect" without a test pass.

## Core knowledge

### Vendor landscape (all vendor-sourced claims are secondary-only)

Speech-to-text:

| Provider | Saudi/Gulf Arabic support | Notes |
| --- | --- | --- |
| HUMAIN Voice (Saudi, PIF-backed) | ASR models `nida_ar`, `nida_8k_ar` (telephony), `bayan_ar`, and `bayan_cs_ar_en` for Arabic-English code-switching; realtime picks a language (`ar`, `en`, `ar-en`), not a model; speaker diarization documented | Arabic-first vendor; Saudi data residency and SAR pricing are vendor claims; docs SDK 0.18.0 (read 26 Oct 2026) |
| Voho (voho.ai, Saudi) | STT endpoint with `ar-SA` and realtime WebSocket; open model "Voho Saudi STT Small" (Whisper-small base trained on SADA, CC BY-NC-SA, non-commercial licence) | LiveKit plugin documented. Accuracy figures are vendor claims |
| Intella (Riyadh-founded) | intellaVX ASR advertises 25+ Arabic dialects incl. Gulf/Saudi with dialect detection before transcription; call-analytics and media-subtitling products; on-prem and private-cloud options | Marketing claims 95.73% accuracy while a product page cites 89-93% on its own 10K-sample set; treat all figures as vendor claims |
| Microsoft Azure Speech | `ar-SA` supported for speech-to-text; telephony, diarization and custom speech documented | Provider docs |
| Google Cloud Speech-to-Text V2 | `ar-SA` listed for Chirp-family batch recognition | Provider docs |
| AWS Transcribe | `ar-AE` (Gulf Arabic) and `ar-SA` (labelled "Modern Standard Arabic" in AWS docs) | The ar-SA label is MSA-oriented; test dialect on your own audio |
| Deepgram | Nova-3 monolingual Arabic `ar` with 17 variants incl. `ar-SA` (released Jan 2026); self-hosted option | Vendor claim of ~40% lower WER is not independent |
| Speechmatics | `ar` (Global, incl. Gulf) and bilingual `ar_en` for code-switching; on-prem option | Provider docs |
| OpenAI (gpt-transcribe, Whisper, Realtime API) | ISO-639-1 `ar` language hint, no dialect parameter; transcription API can emit SRT/VTT | No published Saudi accuracy figures |
| Open models | Whisper, SeamlessM4T v2; community checkpoints trained on SADA | Fine-tuning is the usual route to Saudi dialect quality (**inferred**) |

Text-to-speech:

| Provider | Saudi/Gulf Arabic support | Notes |
| --- | --- | --- |
| HUMAIN Voice | TTS model `nebula`, 7 multilingual voice profiles; voice cloning via audio reference; speech-to-speech | Voice list may carry dialect metadata; verify per voice |
| Voho | TTS models `sada-1`, `nabra-1`; voices tagged by dialect (e.g. "layla" Najdi) | Vendor claims |
| Microsoft Azure Speech | `ar-SA-HamedNeural` (male), `ar-SA-ZariyahNeural` (female); Custom Neural Voice requires a voice-talent consent statement | The only global cloud listing `ar-SA`-tagged neural voices among the pages read 26 Oct 2026 |
| Google Cloud TTS | Arabic voices are `ar-XA` only, documented as Modern Standard Arabic (`ar-001`); Chirp 3 HD Arabic voices are also `ar-XA` | No Saudi-specific voice; do not market output as Saudi dialect |
| AWS Polly | `arb` Zeina (standard), `ar-AE` Hala (neural, Gulf) | No `ar-SA` voice |
| ElevenLabs | Arabic supported in Multilingual v2 and v3; support docs list "Arabic (Saudi Arabia, UAE)" for cloning; voice library carries Saudi-tagged voices | Accent comes from the chosen voice and script, not a dialect flag; library is dynamic |
| Lahajati (lahajati.ai, Saudi consumer product) | Advertises 600+ voices, 192+ Arabic dialects, STT "99% accuracy", diarization, SRT export, voice profile cloning | High-volume marketing claims; treat as unproven until tested |

### Testing a Saudi deployment

Build a fixed eval set from your own recordings and rerun it per vendor release:

- Register: neutral Saudi spoken Arabic plus any regional variants your audience uses (Najdi, Hijazi, Eastern, Southern) where relevant (`dialects.md`). Include MSA passages for comparison.
- Code-switching: Arabic-English mid-sentence (product names, URLs, email, Latin brand names).
- Numbers and dates spoken: prices in SAR, phone numbers (+966 forms), IBAN-like strings, dates in both calendars (`../core/calendar-time.md`).
- Diacritics: fully vocalised vs unvocalised text in TTS input; measure wrong-diacritic rate on ambiguous words.
- Acoustics: telephony 8 kHz, laptop mic, noisy environment, overlapping speakers; check diarization speaker counts.
- Named entities: Saudi city/region names, ministries, brand names.
- Output formatting: how the model emits digits, punctuation and numerals (inverse text normalization differs per provider).
- Metrics: word error rate on unvocalised Arabic; separate error count on entities and numbers; latency for streaming.

Independent and semi-independent resources for orientation (not rankings):

- Open Universal Arabic ASR Leaderboard (Elm, Interspeech 2025): public leaderboard evaluating models on SADA, Common Voice, MASC, FLEURS and Elm sets; includes an MSA track. Useful for shortlisting, still check Saudi-dialect slices yourself.
- SADA dataset (SDAIA/NCAI with Saudi Broadcasting Authority): 668 hours of Saudi TV audio with dialect labels, CC BY-NC-SA 4.0 (non-commercial); the standard Saudi training/eval corpus.
- CARDAMOM (arXiv, Sept 2026): a micro-dialectal Arabic speech dataset for ASR evaluation; check which Saudi varieties it covers before relying on it.
- SawtArabi (HUMAIN/SDAIA/KTH/QCRI, Interspeech 2025): 4-hour Arabic-English TTS benchmark corpus with MSA, Egyptian and code-switching; not Saudi dialect coverage.
- Tarteel: dedicated Quranic recitation ASR (mistake detection); vendor cites 4% WER via an NVIDIA case study (**secondary-only**). The niche exists because general models score poorly on tajweed.

### Consent, cloning and law

- Voice is personal data under PDPL; a voiceprint used to identify someone is biometric and therefore sensitive data, needing explicit consent (`../compliance/data-protection.md`). Store consent text, time and version.
- Recording calls or people without consent is a privacy offence under the Anti-Cyber Crime Law (Art. 3); disclose recording in IVR flows (**verify** local implementation with counsel).
- Provider gating: Azure Custom Neural Voice requires a recorded voice-talent statement of consent; ElevenLabs Professional Voice Cloning requires voice verification; HUMAIN cloning is by audio reference (consent responsibility sits with you, **verify** per contract).
- Synthetic-voice content needs disclosure and must not fake real people without consent; SDAIA Deepfakes Guidelines and platform rules apply (`../business/content-production.md`).
- Keep provenance records (source recording, consent doc, model, date) and a takedown/retention procedure for every cloned voice.

### Subtitles and SRT/VTT

RTL rendering mechanics, cue formatting and native review are owned by `../business/content-production.md` (it covers U+200F, Latin-run isolation and per-player testing). Speech-specific points:

- RTL is a rendering/layout problem in the player; keep SRT/VTT files UTF-8 with logical-order Arabic rather than reversing text.
- Many ASR APIs return per-word timestamps (and OpenAI can emit SRT/VTT directly); use them for cue timing rather than re-segmenting after the fact.
- Test the actual output file in the target players with Arabic-Latin mixed runs, numerals and punctuation; players differ on bidi handling.

## Check before delivering

- [ ] Register chosen and stated (MSA / Saudi spoken / regional), with reviewer or eval evidence.
- [ ] Vendor claims in deliverables labelled **secondary-only**; no unsourced rankings.
- [ ] Eval run on target channel (telephony vs studio) with dialect and code-switching samples.
- [ ] Consent document stored for any cloned or recorded voice; disclosure plan for synthetic speech.
- [ ] PDPL review done where voice data or recordings are retained (`../compliance/data-protection.md`).
- [ ] Diarization and latency verified on real calls, if applicable.
- [ ] Subtitles reviewed by a native reader in the target player (`../business/content-production.md`).
- [ ] Data-residency requirement confirmed by contract where claimed, not by marketing page.

## Sources

- HUMAIN Voice product and docs: https://voice.humain.com/ , https://docs.voice.humain.com/en/models (read 26 Oct 2026).
- SawtArabi TTS benchmark paper (HUMAIN, SDAIA, KTH, QCRI): https://www.isca-archive.org/interspeech_2025/lodagala25_interspeech.pdf (read 26 Oct 2026).
- Lahajati vendor site: https://lahajati.ai/ (read 26 Oct 2026).
- Voho vendor docs and open model card: https://docs.voho.ai/ , https://voho.ai/models/voho-saudi-stt-small (read 26 Oct 2026).
- Microsoft Azure Speech language support (ar-SA voices, STT locales, CNV consent): https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support (read 26 Oct 2026).
- Google Cloud Speech-to-Text Chirp 3 model and TTS voice list: https://cloud.google.com/speech-to-text/v2/docs/chirp_3-model , https://cloud.google.com/text-to-speech/docs/voices (read 26 Oct 2026).
- ElevenLabs Arabic TTS and language support: https://elevenlabs.io/text-to-speech/arabic , https://help.elevenlabs.io/hc/en-us/articles/13313366263441-What-languages-do-you-support (read 26 Oct 2026).
- AWS Transcribe language codes and Polly voices (provider docs): https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html , https://docs.aws.amazon.com/polly/latest/dg/voices-in-language.html (read 26 Oct 2026).
- Deepgram Nova-3 Arabic changelog and announcement (vendor): https://developers.deepgram.com/changelog/2026/1/27.md , https://deepgram.com/learn/nova-3-arabic-speech-to-text-production-grade-stt (read 26 Oct 2026).
- Speechmatics supported languages (provider docs): https://docs.speechmatics.com/speech-to-text/languages (read 26 Oct 2026).
- OpenAI speech-to-text guide and API reference (provider docs): https://developers.openai.com/api/docs/guides/speech-to-text (read 26 Oct 2026).
- Open Universal Arabic ASR Leaderboard (Elm, Interspeech 2025): https://www.isca-archive.org/interspeech_2025/wang25_interspeech.pdf (read 26 Oct 2026).
- SADA dataset (SDAIA/NCAI, 668 h Saudi TV audio, CC BY-NC-SA 4.0): https://doi.org/10.34740/kaggle/ds/2750028 , IEEE ICASSP 2024 description https://doi.org/10.1109/icassp48485.2024.10446243 (read 26 Oct 2026).
- CARDAMOM benchmark (arXiv, Sept 2026): https://arxiv.org/abs/2609.34481 (read 26 Oct 2026).
- Intella vendor site and product pages: https://intella.me/en , https://intellahq.com/ (read 26 Oct 2026).
- Tarteel app and NVIDIA case study: https://tarteel.ai/ , https://www.nvidia.com/en-us/case-studies/automating-real-time-arabic-speech-recognition/ (read 26 Oct 2026).
- Existing owner files: `../business/content-production.md` (production workflow, voice casting, captions, AI media), `../compliance/data-protection.md` (PDPL consent and sensitive data), `dialects.md` (register selection).
