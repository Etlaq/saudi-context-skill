# Speech technology: Arabic speech-to-text and text-to-speech

Speech-to-text (ASR) and text-to-speech (TTS) for products (voice agents, transcription, IVR) and content (dubbing, narration, subtitles). Choose by language register and channel rather than vendor ranking, because no independent public benchmark ranks Saudi-dialect accuracy, so every vendor claim here is **secondary-only** unless an independent source is named.

Voice-over workflow, creator licensing, AI-media review and subtitle RTL handling: `references/business/content-production.md`. Voice and recording consent: PDPL (`references/compliance/data-protection.md`).

## Defaults

- Settle the register before the vendor: MSA for official or formal audio, Saudi spoken Arabic for conversational or marketing audio (`references/language/dialects.md`). Most services expose "Arabic" or specific locales, not a "Saudi dialect" switch.
- Locale codes differ per provider and mean different things: `ar-SA`, `ar-AE` (Gulf), `ar-EG`, `ar-XA`/`ar-001` (MSA, generic). An `ar-SA` voice is not proof of Saudi dialect quality; test it.
- Batch transcription, realtime/streaming and subtitles are different jobs with different models and pricing. Check which mode a documented feature covers.
- Telephony (8 kHz) and studio audio need different models. Some providers ship a dedicated telephony model.
- For products serving Saudis, run a small in-house eval set of your own audio before choosing a vendor (below). Vendor accuracy percentages are **secondary-only**.
- Voice-over for campaigns: human casting, direction and native review (`references/business/content-production.md`). Synthetic voice is an option where disclosure and consent rules are met.
- Never clone a real person's voice without documented consent; providers gate cloning features and PDPL treats voiceprints as sensitive data (below).

## Decision guide

- Call-centre transcription or IVR over phone audio → check for an 8 kHz/telephony model and speaker diarization before testing anything else.
- Voice agent or live assistant → need streaming ASR and streaming TTS with low latency plus code-switching (Arabic-English mid-sentence). Test code-switching explicitly.
- Media subtitling or dubbing → batch ASR plus human review; export/segment per `references/business/content-production.md`.
- Content needing a Saudi voice → prefer a voice documented as Saudi/Gulf (`ar-SA`, vendor-labelled Najdi/Hijazi, or a Saudi voice actor via `references/business/content-production.md`). Where only `ar-XA`/`ar-001` (MSA) exists, do not claim Saudi dialect output.
- Quranic or religious recitation evaluation → a general ASR model is a poor fit; dedicated Quranic ASR exists (below) because tajweed and diacritics change the error surface.
- Voice cloning of a real person → consent contract first, then provider verification flow; keep provenance records and a takedown path.
- Saudi data residency required → verify residency per provider contract; vendor marketing claims alone are **secondary-only**.

**Ask the user when:** the audio channel (phone vs studio) is unknown; the required register (MSA vs dialect) is unclear; a real person's voice will be cloned; or the output must be marketed as "Saudi dialect" without a test pass.

## Core knowledge

### Vendor list (all vendor-sourced claims are **secondary-only**)

Speech-to-text:

| Provider | Saudi/Gulf Arabic support | Notes |
| --- | --- | --- |
| HUMAIN Voice (Saudi, PIF-backed) | Use `bayan_ar` for Arabic or `bayan_cs_ar_en` for mixed speech. The latter follows the latest release. The 8 kHz telephony model `nida_8k_ar` accepts batch requests only. Realtime selects by language. | Arabic-first vendor; Saudi data residency and SAR pricing are vendor claims; model guide documents SDK 0.18.1 on 27 Nov 2026 (**verify** installed version) |
| Voho (voho.ai, Saudi) | STT endpoint with `ar-SA` and realtime WebSocket; open model "Voho Saudi STT Small" (Whisper-small base trained on SADA, CC BY-NC-SA, non-commercial licence) | LiveKit plugin documented. Accuracy figures are vendor claims |
| Intella (Riyadh-founded) | intellaVX ASR advertises 25+ Arabic dialects incl. Gulf/Saudi with dialect detection before transcription; call-analytics and media-subtitling products; on-prem and private-cloud options | Marketing claims 95.73% accuracy while a product page cites 89-93% on its own 10K-sample set; all figures are vendor claims |
| Microsoft Azure Speech | `ar-SA` supported for speech-to-text; telephony, diarization and custom speech documented | Provider docs |
| Google Cloud Speech-to-Text V2 | `ar-SA` listed for Chirp-family batch recognition | Provider docs |
| AWS Transcribe | `ar-AE` (Gulf Arabic) and `ar-SA` (labelled "Modern Standard Arabic" in AWS docs) | The ar-SA label is MSA-oriented; test dialect on your own audio |
| Deepgram | Nova-3 monolingual Arabic with general `ar` and 16 regional codes including `ar-SA` (released Jan 2026); self-hosted option | Vendor claim of ~40% lower WER is not independent |
| Speechmatics | `ar` (Global, incl. Gulf) and bilingual `ar_en` for code-switching; on-prem option | Provider docs |
| OpenAI | `gpt-transcribe` for files and `gpt-live-transcribe` for live audio. Use the Arabic language hint where supported and test dialect accuracy | No published Saudi accuracy figures |
| Open models | Whisper, SeamlessM4T v2; community checkpoints trained on SADA | Fine-tuning is the usual route to Saudi dialect quality (**inferred**) |

Text-to-speech:

| Provider | Saudi/Gulf Arabic support | Notes |
| --- | --- | --- |
| HUMAIN Voice | TTS model `nebula`. Retrieve multilingual profiles with `listVoices()` or `list_voices()`, or supply an audio reference and transcript | Voice list may carry dialect metadata; verify per voice |
| Voho | TTS models `sada-1`, `nabra-1`; voices tagged by dialect (e.g. "layla" Najdi) | Vendor claims |
| Microsoft Azure Speech | `ar-SA-HamedNeural` (male), `ar-SA-ZariyahNeural` (female); Custom Neural Voice requires a voice-talent consent statement | The only global cloud listing `ar-SA`-tagged neural voices among the pages read 26 Oct 2026 |
| Google Cloud TTS | Arabic voices are `ar-XA` only, documented as Modern Standard Arabic (`ar-001`); Chirp 3 HD Arabic voices are also `ar-XA` | No Saudi-specific voice; do not market output as Saudi dialect |
| AWS Polly | `arb` Zeina (standard), `ar-AE` Hala and Zayd (neural, Gulf) | No `ar-SA` voice |
| ElevenLabs | Arabic supported in Multilingual v2 and v3; support docs list "Arabic (Saudi Arabia, UAE)" for cloning; voice library carries Saudi-tagged voices | Accent comes from the chosen voice and script, not a dialect flag; library is dynamic |
| Lahajati (lahajati.ai, Saudi consumer product) | Advertises 600+ voices, 192+ Arabic dialects, STT "99% accuracy", diarization, SRT export, voice profile cloning | High-volume marketing claims; unproven until tested |

### Testing a Saudi deployment

Build a fixed eval set from your own recordings and rerun it per vendor release:

- Register: neutral spoken Arabic plus any regional variants your audience uses (Najdi, Hijazi, Eastern, Southern) where relevant (`references/language/dialects.md`). Include MSA passages for comparison.
- Code-switching: Arabic-English mid-sentence (product names, URLs, email, Latin brand names).
- Numbers and dates spoken: prices in SAR, phone numbers (+966 forms), IBAN-like strings, dates in both calendars (`references/core/calendar-time.md`).
- Diacritics: fully vocalised vs unvocalised text in TTS input; measure wrong-diacritic rate on ambiguous words.
- Acoustics: telephony 8 kHz, laptop mic, noisy environment, overlapping speakers; check diarization speaker counts.
- Named entities: city and region names, ministries, brand names.
- Output formatting: how the model emits digits, punctuation and numerals (inverse text normalization differs per provider).
- Metrics: word error rate on unvocalised Arabic; separate error count on entities and numbers; latency for streaming.

Independent and semi-independent benchmarks and corpora (not vendor rankings):

- Open Universal Arabic ASR Leaderboard (Elm, Interspeech 2025): public leaderboard evaluating models on SADA, Common Voice, MASC, FLEURS and Elm sets; includes an MSA track. Useful for shortlisting, still check the Saudi-dialect slices yourself.
- SADA dataset (SDAIA/NCAI with Saudi Broadcasting Authority): 668 hours of Saudi TV audio with dialect labels, used in Saudi ASR evaluation. **Verify** the publisher’s licence before training or redistribution; third-party catalogue labels disagree.
- CARDAMOM (arXiv, Sept 2026): a micro-dialectal Arabic speech dataset for ASR evaluation; check which Saudi varieties it covers before relying on it.
- SawtArabi (HUMAIN/SDAIA/KTH/QCRI, Interspeech 2025): 4-hour Arabic-English TTS benchmark corpus with MSA, Egyptian and code-switching; not Saudi dialect coverage.
- Tarteel: dedicated Quranic recitation ASR (mistake detection); vendor cites 4% WER via an NVIDIA case study (**secondary-only**). The niche exists because general models score poorly on tajweed.

### Consent, cloning and law

- Voice is personal data under PDPL; a voiceprint used to identify someone is biometric and therefore sensitive data, needing explicit consent (`references/compliance/data-protection.md`). Store consent text, time and version.
- Article 3 of the Anti-Cyber Crime Law covers unlawful interception of network transmissions and invasions of privacy through misuse of camera-equipped phones or similar devices. Disclose call recording in IVR flows and **verify** the legal basis for collection, retention and use with counsel.
- Provider gating: Azure Custom Neural Voice requires a recorded voice-talent statement of consent; ElevenLabs Professional Voice Cloning requires voice verification; HUMAIN cloning is by audio reference (consent responsibility sits with you, **verify** per contract).
- Synthetic-voice content needs disclosure and must not fake real people without consent; SDAIA Deepfakes Guidelines and platform rules apply (`references/business/content-production.md`).
- Keep provenance records (source recording, consent doc, model, date) and a takedown/retention procedure for every cloned voice.

### Subtitles and SRT/VTT

RTL rendering mechanics, cue formatting and native review (U+200F, Latin-run isolation, per-player testing): `references/business/content-production.md`. Speech-specific points:

- RTL is a rendering/layout problem in the player; keep SRT/VTT files UTF-8 with logical-order Arabic rather than reversing text.
- Check timestamp granularity and subtitle export per model. OpenAI documents direct SRT/VTT export for legacy `whisper-1`, scheduled for shutdown on 26 Feb 2027 (**verify**). Test replacement cue timing before migration.
- Test the actual output file in the target players with Arabic-Latin mixed runs, numerals and punctuation; players differ on bidi handling.

## Check before delivering

- [ ] In-house eval run on target channel (8 kHz vs studio) with dialect and code-switching samples; vendor claims in deliverables labelled **secondary-only**.
- [ ] Consent and provenance stored for recorded or cloned voices (`references/compliance/data-protection.md`); synthetic-speech disclosure and contract-backed data residency confirmed where claimed.
- [ ] Subtitles reviewed by a native reader in the target player (`references/business/content-production.md`).

## Sources

[Sources for this guide](../citations/language/speech-technology.md)
