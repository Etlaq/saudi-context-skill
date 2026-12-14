# Arabic NLP, models and test data

Arabic text processing, Arabic models, fonts, Hijri/prayer libraries, datasets, synthetic test
data and localisation QA. See also [developer resources](developer-resources.md). Checked 24–26
Oct 2026 unless noted.

## Arabic text processing

| Library | Source (checked) | Licence | Use |
|---|---|---|---|
| CAMeL Tools (NYUAD) | `github.com/CAMeL-Lab/camel_tools`; `camel-tools.readthedocs.io` | Code MIT; `camel_data` datasets terms unchecked (**unverified**) | Morphology, dialect ID, NER, transliteration |
| Farasa (QCRI) | `farasa.qcri.org` | **Academic/research only**; contact QCRI for other use | Segmentation, lemmatisation, POS, diacritisation; API/JAR |
| PyArabic | `github.com/linuxscout/pyarabic` | **GPL-3.0** (copyleft: check before proprietary shipping) | Strip tashkeel/tatweel, normalise, number words |

For search, apply the 5-step normaliser in `references/localization/search-and-discovery.md` first;
never write normalised or stemmed forms back to stored text.

Arabic generation: default to a frontier closed model (Claude or ChatGPT). Most open models are
weaker; only the largest open-weight frontier models come close (**inferred**, maintainer judgement,
not a demonstrated Saudi-dialect ranking). Test the actual Saudi task with native raters.

Saudi models and data (checked 24 Oct 2026, **verify** before use): HUMAIN's
`humain-ai/ALLaM-7B-Instruct-preview` on Hugging Face declares Apache-2.0 in metadata, but the
linked LICENSE file was not visible; IBM-hosted ALLaM 1 has its own agreement. SADA (SDAIA/NCAI
Saudi speech dataset, ~668 h, 435 labelled) is on Kaggle with no readable licence; a mirror's
CC-BY-NC-SA claim does not clear commercial training (**unverified**).

## Arabic models

- **Hosted APIs:** on 27 Nov 2026 the provider catalogues listed GPT-6.2 Sol and Astra, Claude Fable 5.2, Gemini 4 Carbon and Argon, and Grok 4.7. **Verify** the callable model ID, account access, region and retirement date in the vendor catalogue before deployment.
- **Open-weight examples from the October review:** Qwen3.8-2.4T-A95B (2.4T total, 95B active) and Kimi K3 (2.8T total);
  review custom licences (**verify**). Parameter count does not prove Saudi quality.
- **Regional:** ALLaM 34B powers HUMAIN Chat (distinct from ALLaM 7B preview); HUMAIN M3 is a
  limited preview; Jais 3, Fanar 2 and Falcon-H1-Arabic are Gulf families to test, not proven
  Saudi-dialect winners.
- **Benchmarks:** published Arabic leaderboards can be stale or vendor-run. A 31-prompt Saudi study
  tested older versions. BALSAM and OALL expose different tasks and inventories and are not
  interchangeable (**inferred**). Use live tables for dated comparisons (**verify**), not proof of
  dialect quality or licences. Evidence:
  [Arabic LLM landscape October 2026](https://github.com/Etlaq/saudi-context-skill/blob/main/research/reports/Arabic%20LLM%20landscape%20October%202026.md).
- **Hosting and residency:** `references/localization/cloud-and-ai-providers.md`; privacy:
  `references/compliance/data-protection.md`. No closed frontier endpoint was confirmed to process
  entirely in KSA.

## Arabic fonts and Hijri/prayer libraries

Open-source font families, licences and loading rules: [Arabic typography](arabic-typography.md).
29LT commercial foundry families require per-use licences (**unverified**). Riyal sign SVG:
`references/assets/saudi-riyal-symbol.svg`.

| Library | Source (checked) | Licence | Note |
|---|---|---|---|
| ICU / JS `Intl` (`islamic-umalqura`) | `github.com/unicode-org/icu` | ICU | Default for JS; bounds/fallback in `references/core/calendar-time.md` |
| hijridate (Python) | `github.com/dralshehri/hijridate` | MIT | 1343–1500 AH; disagrees with ICU on some dates |
| adhan-js | `github.com/batoulapps/adhan-js` | MIT | Umm al-Qura needs Ramadan Isha adjustment (`references/core/prayer-and-ramadan.md`) |
| adhanpy (Python) | `github.com/alphahm/adhanpy` | MIT | Community port listed by batoulapps; last push Apr 2024 |

There is no `adhan-python` from batoulapps (`pip install adhan` installs an unrelated LGPL library,
`hayalasalah/adhan.py`). Converter disagreement and religious dates as data:
`references/core/calendar-time.md`.

## Datasets

- Statistics and open data (GASTAT, National Open Data Portal): `references/core/tools.md`.
  `open.data.gov.sa` rejects requests from outside KSA.
- Regions, cities, nationalities: `references/localization/fields/lists.md`,
  `references/localization/fields/nationalities.md`. Bank codes (no official SAMA list):
  `references/localization/fields/business-and-money.md`.
- Holidays: no official API found; maintain per Hijri year from announcements
  (`references/core/calendar-time.md`).

## Synthetic test data

- **Never use real IDs, IBANs, phone numbers or names from production**
  (`references/compliance/data-protection.md`).
- No reserved/fictional range for mobiles, IDs or IBANs was found. Routing protects people:
  staging sends SMS, WhatsApp, email and OTP to a sink or allow-list, never live (**inferred**).
- Generate fixtures matching `references/localization/forms-and-fields.md`,
  `references/localization/forms-validation-and-ux.md` and `references/localization/fields/`
  (`1000000008` citizen, `2000000006` resident). ID Luhn is **de facto**; test `1000000000`
  (soft warning `id.checksum`).
- **IBANs:** SAMA examples `SA0380000000608010167519` and `SA3915000999103143430001` are for tests
  only, never payout defaults. `SA2480000000000000000000` passes mod-97 under bank code 80. Codes
  `00`/`99` cannot be called unallocated (digital-bank codes **not publicly documented**).
- **VAT:** `300000000000003` (`references/localization/arabic-ui.md`) is shape-valid only; ZATCA
  sandbox has its own rules.
- **Email:** use reserved `example.com`, `*.example`, `*.test` (RFC 2606, RFC 6761). `example.sa`
  is not reserved.
- **Personas:** Saudis get 4 name parts + `1…` ID; residents get passport-style name, nationality
  + `2…` Iqama (`references/localization/fields/identity.md`). Include mononyms, long Arabic names,
  women/men, regions; avoid stereotypes (`references/business/cultural-differences.md`).

## Localisation QA checklist

Before translation, pseudo-localise with padded RTL text (Arabic markers or reversed string inside
RLI…PDI) to expose hard-coded strings, physical CSS and truncation (**inferred**). On real devices
in both languages, verify: RTL layout/mirroring/overlays (`references/localization/arabic-ui.md`);
all 6 Arabic plural forms (`references/language/termbase-and-ui-strings.md`,
`references/language/transcreation.md`); Hijri/Gregorian and pinned converter
(`references/core/calendar-time.md`, `references/localization/forms-and-fields.md`); single digit
display system and 3-set input (`references/localization/arabic-ui.md`); riyal sign + fallback
(`references/localization/arabic-ui.md`); width budget (`references/language/copywriting.md`); mixed
bidi fixtures (`references/localization/arabic-ui.md`); VoiceOver/TalkBack
(`references/localization/digital-product-launch.md`); and framework direction providers
(`references/localization/rtl-frameworks-and-testing.md`).

## Sources

[Sources for this guide](../citations/localization/arabic-nlp-and-test-data.md)
