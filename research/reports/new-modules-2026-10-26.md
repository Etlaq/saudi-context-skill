# New modules report, 26 October 2026

Scope: three new deliverables built from web research, per request. No existing files were edited; nothing committed.

## What was built

| File | Contents |
| --- | --- |
| `references/language/speech-technology.md` | Saudi/Gulf ASR and TTS vendor landscape (HUMAIN Voice, Voho, Intella, Lahajati, Azure, Google, AWS, Deepgram, Speechmatics, OpenAI), selection by use case, an in-house eval-set recipe, consent/voice-cloning rules, SRT/VTT notes, pointers to `business/content-production.md`. All vendor claims labelled secondary-only; no rankings. |
| `references/business/energy-utilities.md` | Regulator history (ECRA → WERA → SERA), providers (Saudi Energy, Marafiq, SPPC), full electricity tariff tables current-until-31-Dec-2026 and amended-from-1-Jan-2027, connection charges and billing, small-scale solar PV and self-consumption frameworks, NWC water tariffs effective 1 Jan 2027, district cooling scope. Figures carry **verify** plus as-of dates. |
| `data/regions.csv` | 13 regions: ISO 3166-2:SA code, Arabic name, ISO English name, common Saudi English name, capital. Documents that ISO skips SA-13 (Asir = SA-14), resolving the inconsistency flagged in `references/localization/fields/lists.md`. |
| `data/bank-codes.csv` | The 14 two-digit IBAN bank codes from `scripts/saudi_fields.py` with per-code caveats (legacy merged-bank codes 40/50, unverified Arabic names). Marked secondary-only; SAMA publishes no official list. |
| `data/holidays.csv` | 12 rows: Founding Day, National Day, Eid al-Fitr and Eid al-Adha for 2026-2028 with Gregorian and Umm al-Qura Hijri dates, `announced`/`provisional` status, basis and source tag. |
| `data/README.md` | Per-file description, owner reference, sources, as-of dates, refresh routines; private vs public-sector holiday leave lengths (sourced). |

## Key findings

- Electricity regulator: WERA was renamed **Saudi Electricity Regulatory Authority (SERA)** by Council of Ministers Decision 918 (announced 7 May 2024); water regulation moved to MEWA and SWCC became the Saudi Water Authority. ECRA (2001) → WERA (CoM 263, Dec 2020) → SERA (May 2024). The old names survive in frameworks and documents.
- Electricity distributor: Saudi Electricity Company is now **Saudi Energy Company** (se.com.sa); it announced the 1 Jan 2027 tariff adjustment on 24 Oct 2026 (SPA w2709800).
- A major electricity tariff restructuring takes effect 1 Jan 2027: a fixed monthly tariff by breaker-ampere band replaces the meter-reading fee, on top of new consumption rates (commercial 25/35 halala/kWh, industrial 23 flat, fixed commercial/industrial/government SAR 350-900/month). Current rates (to 31 Dec 2026): commercial 22/32, industrial 20 flat.
- NWC announced an adjusted water/wastewater tariff effective 1 Jan 2027: single non-residential consumption tier plus fixed monthly fees by meter diameter (SPA N2709804, 25 Oct 2026).
- Speech tech: Azure is the only global cloud listing `ar-SA` neural TTS voices (Hamed, Zariyah) among pages read; Google TTS is `ar-XA` (MSA) only; AWS Polly is `arb`/`ar-AE` only. STT is better covered (`ar-SA` on Azure, Google Chirp, AWS Transcribe, Deepgram Nova-3 since Jan 2026). Saudi vendors (HUMAIN Voice, Voho, Intella) ship dialect-labelled models; all accuracy numbers are vendor claims.
- 2026 Eids were verified against Supreme Court/SPA announcements and match ICU Umm al-Qura exactly (Eid al-Fitr 20 Mar 2026, Eid al-Adha 27 May 2026). 2027-2028 Eids are ICU-computed and marked provisional.

## Could not confirm (left unverified or omitted)

- Pre-2027 NWC non-residential water tariff: NWC's live tariff page was not reachable; the announced 2027 figures (SAR 8/m³ water, SAR 4/m³ wastewater, fixed fees by meter size) come from official-linked tariff material and are labelled **verify**.
- Whether the cloud-computing and high-intensity electricity tariffs persist after 1 Jan 2027 (not shown on SERA's amended page).
- Whether SERA approves individual district-cooling provider tariffs.
- Official SAMA machine-readable bank-code list: does not exist publicly; SAMA site and IBAN checker returned error pages. `data/bank-codes.csv` is therefore secondary-only and mirrors `scripts/saudi_fields.py`.
- Exact in-force text of the small-scale solar PV framework (decision numbers from secondary/legal-mirror sources; thresholds **verify**) and current digital-bank IBAN codes (**not publicly documented**).
- Precise annual public-sector (civil-service) Eid leave spans: announced per occasion; only the 4-5 working-day range for government entities staffed under the Labor Law is gazetted.
- Lahajati's marketing claims (192+ dialects, 99% STT accuracy): recorded as vendor claims, not verified.

## Sources used

- SERA: current consumption tariff page; amended consumption-and-fixed tariff page; connection-fee page; rename news post; district-cooling code PDF; my.gov.sa agency/service listings.
- Saudi Energy: 2027 tariff-adjustment announcement (se.com.sa; SPA w2709800).
- NWC adjusted tariff page; SPA N2709803/N2709804 (25 Oct 2026).
- Solar: NCC istitlaa page hosting the adopted self-consumption framework; SERA awareness announcement; shamsi.gov.sa.
- Speech: HUMAIN Voice site + docs; voho.ai model card + docs; intella.me / intellahq.com; lahajati.ai; Azure, Google, AWS, Deepgram, Speechmatics, OpenAI provider docs; ElevenLabs docs; SawtArabi (Interspeech 2025), Open Universal Arabic ASR Leaderboard (ISCA), CARDAMOM (arXiv 2609.34481), SADA (Kaggle DOI 10.34740/kaggle/ds/2750028; ICASSP 2024), Tarteel + NVIDIA case study.
- Holidays: SPA Royal Order 2324646/2324647 (Founding Day, A/371); SPA N2541040 (Eid al-Fitr 1447) and N2587986 (Eid al-Adha 1447); HRSD Implementing Regulations PDF and hrsd.gov.sa article 322; uqn.gov.sa/details?p=24401 (government-entity Eid leave range); ICU `islamic-umalqura` for computed dates.
- Regions: ISO 3166-2:SA entry (via Wikipedia mirror).

## Suggested pointers into existing files (not edited, per instructions)

- `SKILL.md` / `README.md` routing table: add `references/language/speech-technology.md` (trigger: ASR/TTS, voice-over vs synthetic, voice cloning, subtitles) and `references/business/energy-utilities.md` (trigger: electricity/water bills, tariffs, connection, rooftop solar, district cooling); add a `data/` bullet listing the three CSVs.
- `research/coverage-gaps.md`: mark covered (energy/utilities for business, Arabic speech technology, datasets for regions/bank codes/holidays).
- `references/business/content-production.md`: add a one-line pointer to `../language/speech-technology.md` from the "Arabic voice-over, audio and subtitles" section for vendor selection detail; its speech-vendor block remains authoritative.
- `references/core/calendar-time.md`: add a pointer to `../../data/holidays.csv` as the machine-readable companion for holiday dates; note no official holiday API exists.
- `references/localization/fields/lists.md`: add a pointer to `../../data/regions.csv`; reconcile its region table with the ISO note (SA-13 does not exist; Asir = SA-14).
- `references/localization/fields/business-and-money.md`: add a pointer to `../../data/bank-codes.csv` next to the bank-code map (keep the "SAMA publishes no list" caveat).
- `references/localization/developer-resources.md`: add pointers to `../language/speech-technology.md` under Arabic NLP/speech tooling and to `../../data/` for fixture data (regions, bank codes, holidays).
- `references/core/government-directory.md`: optionally add SERA (sera.gov.sa), NWC (nwc.com.sa), Saudi Energy (se.com.sa), Marafiq (marafiq.com.sa), Shamsi (shamsi.gov.sa).

## Computed values appendix

ICU `en-u-ca-islamic-umalqura` conversions (UTC noon to avoid boundary drift):

- 2027-03-09 ↔ 1448-10-01; 2027-05-16 ↔ 1448-12-10; 2028-02-26 ↔ 1449-10-01; 2028-05-05 ↔ 1449-12-10 (provisional Eids).
- 2026-02-22 ↔ 1447-09-05; 2026-09-23 ↔ 1448-04-12; 2027-02-22 ↔ 1448-09-15; 2027-09-23 ↔ 1449-04-22; 2028-02-22 ↔ 1449-09-26; 2028-09-23 ↔ 1450-05-04 (fixed holidays' Hijri equivalents).
- Cross-check: ICU reproduces the announced 2026 Eids exactly (1447-10-01 = 2026-03-20; 1447-12-10 = 2026-05-27).
