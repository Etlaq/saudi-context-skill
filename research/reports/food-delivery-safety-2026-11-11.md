# Food delivery safety research and integration

Review date: 11 November 2026 Gregorian, Asia/Riyadh. Baseline: `37e045f`. The working tree was clean at the initial inspection. This extends the existing `saudi-context` skill; no separate skill was created. This is a scoped food-delivery update, not the repository's full monthly maintenance review. The main skill's global review date stays unchanged.

## Verified findings and integration

The live reference covers restaurant waiting, delivery and home handling as a connected history. It distinguishes measured food temperature from outdoor air, explains why insulated bags and normal smell cannot certify safety, and treats traffic, multi-stop trips and sunlight as risk conditions rather than proof of contamination. No verified platform-wide contamination rate or finding that HungerStation is unsafe was established.

| Finding | Integrated decision | Evidence |
|---|---|---|
| Current adopted municipal transport limits differ from general consumer awareness figures. | Quote S01 vehicle/container categories: hot ≥63°C, chilled ≤4°C (definition 0–4), frozen ≤−18°C, dry ≤25°C. Measuring point unspecified; a food-probe reading alone does not prove a breach. Keep the dry category separate from perishable cooked meals. | S01, C01–C03 |
| SFDA consumer guidance limits uncontrolled exposure to two hours ordinarily or one hour above 32°C. | Count previous restaurant/transport exposure and do not restart at receipt. Conservative treatment of mixed exposure is labelled inferred. | S02, C04, C12 |
| Actual food temperature/history matters. | A 45°C weather report, a 35/90-minute timer or arrival warmth is insufficient for a safety verdict. No invented food temperature or bacterial count. | S04, S09, S16, C05, C09–C13 |
| Food categories have different hazards. | Chicken/meat, rice, seafood, dairy desserts, sauces, salads and cooked meals get separate considerations. Some toxins resist ordinary reheating. | S06–S11, S17, C14–C22 |
| Delivery duties extend beyond possession of a bag. | Include permit, temperature-preserving equipment, packaging/seals, hot/cold separation, courier health/hygiene, service records and municipal enforcement, with exact clauses. | S01, S27, C34, C36–C41 |
| Saudi operational and consumer studies have limited scope. | Dammam appliance/record observations and Saudi user perceptions support targeted questions, not national contamination estimates or platform rankings. | S31–S32, C42–C43 |
| SFDA's current reporting service accepts individuals. | Route illness to medical advice/care first, then SFDA poisoning reporting and municipal hygiene reports as appropriate. Platform support is additional. | S18–S25, S28, C24–C31, C35 |
| Restaurant holding texts differ and the SFDA hot exception differs by language. | Preserve both texts. Include S26 display two-hour/immediate-consumption clauses and the internal 2/4/6-hour overlap. No blanket transport/home exemption follows; S05 qualitative excursions also remain unresolved. | S05, S26, C07, C44 |
| The adopted 2026 poisoning schedule explicitly covers transport companies and associated apps. | Explain enforcement scope without automatic guilt, a speculative fine or a platform-specific allegation. | S33, C45 |
| Further municipal and TGA texts cover delivery time, equipment, motorcycles and complaints. | Include S34 over 60 minute row with unspecified clock start; S35 assignment/container/three-working-day complaint duties with commencement unresolved; S36 SASO box/container duties and verified Gazette effect. | S34–S36, C46–C49 |
| Saudi household and restaurant storage advice differs from FSA rice advice. | Disclose all scopes and label shorter delivered-rice guidance an inferred precaution. | S06,S18,S26,C16 |

The four requested scenarios are in the live reference: chicken/rice at a hypothetical 45°C with an unknown restaurant wait and 35-minute trip; multiple stops; refrigerated dessert/salad; and another hour on the table. Each records missing information and proportionate action. No assumed number is presented as a measurement.

## Source verification and research method

The [claim register](../../skills/saudi-context/evidence/food-delivery-claims.md) contains 51 claim records and 37 source records. Join each claim's source ID to its source-catalogue entry for organization/document, direct original URL, publication/update date, effective date and status. Each claim supplies confidence and verification. Missing or conflicting dates remain explicit.

Research used Arabic and English searches for Saudi food transport, delivery-container requirements, permits, complaint channels, poisoning enforcement, hot/cold holding, summer exposure, courier hygiene, HungerStation-specific evidence, Saudi restaurant measurements and consumer behaviour. Adopted ministry publications and signed decisions took precedence over consultation text and vendor summaries. Primary international research and public-health guidance supplied mechanisms where Saudi field evidence was absent.

The coordinator downloaded and read the adopted MOMAH delivery PDF and restaurant PDF, the SFDA English hygiene PDF and an older SFDA Arabic hygiene copy. The final December 2020 Arabic hygiene PDF and its official publication page were also read through the web reader. The scanned signed MOMAH decision was rendered locally and visually checked, confirming adoption, replacement of the earlier decision, publication-triggered operation and the correction period. PDFs and text extracts were temporary verification material under `/tmp/saudi-food-safety-20261111`, not extra skill resources.

An independent researcher reviewed Saudi regulatory sources. A separate independent evaluator tested written skill behaviour without receiving expected answers. The coordinator reconciled source claims against original documents and recorded the distinctions below.

Useful official URLs, with original content reached during this review (additional S34–S37 original URLs and dates are in the register):

| Authority | Direct source |
|---|---|
| MOMAH | [Adopted home-delivery requirements](https://momah.gov.sa/sites/default/files/2025-02/alashtratat%20albldyt%20lkhdmt%20altwsyl%20almnzly.pdf), [restaurant requirements](https://momah.gov.sa/sites/default/files/2025-04/ashtratat%20almta%60m.pdf), [permit enforcement announcement](https://momah.gov.sa/ar/node/14986), [permit service](https://momah.gov.sa/ar/node/15123) |
| SFDA | [Arabic consumer advice on heat/time](https://sfda.gov.sa/en/node/7528), [general prevention advice](https://www.sfda.gov.sa/en/news/17778), [smell/appearance limitation](https://www.sfda.gov.sa/en/faq/do-spoilage-bacteria-make-people-sick), [packaging standards FAQ](https://sfda.gov.sa/en/faq/what-are-requirements-food-product-packaging) |
| SFDA | [Arabic hygiene requirements](https://www.sfda.gov.sa/sites/default/files/2020-12/FoodHygieneRequirementsAR.pdf), [English counterpart](https://www.sfda.gov.sa/sites/default/files/2020-12/FoodHygieneRequirementsEn.pdf), [2026 poisoning penalties](https://sfda.gov.sa/ar/regulations/19392) |
| SFDA | [Poisoning report service for individuals and professionals](https://www.sfda.gov.sa/ar/node/19532). Service description verified; linked form execution not verified. |
| MOH / Saudi Red Crescent | [937](https://www.moh.gov.sa/937/pages/default.aspx), [botulism symptoms](https://www.moh.gov.sa/awarenessplateform/varioustopics/pages/botulism.aspx), [997](https://www.srca.gov.sa/contact-us/) |
| Municipality | [Riyadh 940 reporting](https://alriyadh.gov.sa/ar/new/content/Report940), [Balady app reporting description](https://momah.gov.sa/ar/node/3453) |
| SASO | [Kitchen-tools food-safety regulation catalogue page](https://www.saso.gov.sa/ar/Laws-And-Regulations/Technical_regulations/Pages/regulation29.aspx). Catalogue identity/date verified; S36 separately requires SASO-compliant motorcycle boxes/containers, but the particular specification/certification evidence remains unresolved. |

The register also lists the international official sources and the primary Saudi and foreign studies. HungerStation's own [terms](https://hungerstation.com/sa-en/terms-of-use) were checked as provider statements, not used to certify compliance. Anonymous posts, media allegations and generic medical comments were excluded as evidence of a platform-wide safety problem.

### Access limitations

- Web-reader access to official PDFs was intermittent. Several later requests timed out even after an earlier full retrieval. Approved direct downloads resolved the core delivery, restaurant and English-hygiene checks.
- The initial shell download hit restricted-network DNS failure. It was rerun with the required approved escalation. No sandbox workaround was used.
- SFDA's current individuals-report service page was readable and lists 19999, but its linked `ade.sfda.gov.sa/Home/FoodReport` timed out. No report was submitted. The reference retains telephone and municipal routes.
- The older `beta` SFDA campaign URL returned timeout/502. Its official English news counterpart was reachable and supplied the same consumer limits.
- Weqaya's Hajj-prevention document was identified in the official index, but full retrieval timed out. No specific nationwide delivery limit is attributed to it. Its unresolved source record includes the original URL.
- SASO's kitchen-tools catalogue page was readable. Its supporting guidance PDF timed out. Material-specific current standards, amendments and certification requirements remain procurement-level verification work.
- NCM climate context was available as indexed original text, but direct retrieval later returned 500. No precise observed weather series or national summer average was derived.
- Some journal pages returned 403 or a browser challenge. Li et al.'s primary abstract and author-institution record were verified. The Saudi Dammam and consumer-perception studies were read from their original/full-text publications.
- An original Umm Al Qura publication receipt for the 2026 penalty schedule was not independently established. The adopted SFDA decision, official posting date and publication-trigger wording were verified. Gazette metadata must not be invented from secondary copies or file-directory dates.

## Validation history and current qualification boundary

The first pass used built-in agents `/root/food_safety_eval` and `/root/saudi_rules` under the controlling Codex runtime. The exact underlying model identifier was not captured. It produced answer summaries for 11 scenarios, with FD4/FD5/FD11 rerun after edits. Full initial answers and immutable per-test file hashes were not retained. Those historical summaries are useful development evidence, not final qualification; earlier claims that all 11 passed are withdrawn.

The user then requested Claude Opus review and push. External reviewer `saudi-food-safety-opus-20261111`, session `62a0dddf-a960-4da3-800d-14eb4da241ba`, actually ran model `claude-opus-5-5`. It read all 10 initial changed files against a SHA-256 manifest, checked primary sources, and ran 10 fresh-agent answers for 9 distinct prompts, including negative routing. Its first verdict was **not ready to push**. The review caught real regulatory omissions and medical gaps which the initial criteria missed. Those criteria and the live reference were corrected.

The [Opus review record](food-delivery-safety-opus-review-2026-11-11.md) records findings, source reconciliation, the final reviewed snapshot and post-correction validation. The 21 current scenarios cover the original 11 plus vulnerable users, neurological signs, accusations, negative routing, pickup waiting, temperature evidence, 60-minute reporting, motorcycle assignment and proportionate uncertainty handling. A written-skill run does not qualify a deployed Ithlaq agent or prove any meal safe.

Structural verification covers skill metadata, local links, source IDs, table consistency and diff whitespace. No application code changed; unrelated validator suites are outside this check. Final results belong in the linked review record rather than a blanket claim here.

## Exact files changed

| File | Change |
|---|---|
| `SKILL.md` | Food-safety discovery trigger and concise direct route with safety boundaries. |
| `references/sectors/food-delivery-safety.md` | New owner reference: practical guidance, mechanisms, food categories, Saudi requirements, operator duties, scenarios A–D, reporting, terminology and sources. |
| `references/sectors/food-and-beverage.md` | Link to the safety owner, preserving existing business/licensing ownership. |
| `research/notes/food-delivery-safety/claims.md` | New source/claim register with dates, legal/scientific status, confidence, verification, conflicts and unknowns. |
| `tests/agent-scenarios.md` | Twenty-one bilingual food-delivery validation scenarios. |
| `README.md` | Coverage and register pointer. |
| `research/README.md` | Register discovery for maintainers. |
| `research/coverage-gaps.md` | Remaining field-evidence, standards and legal-conflict work. |
| `research/reports/food-delivery-safety-2026-11-11.md` | This evidence, integration and validation report. |
| `CHANGELOG.md` | Scoped change-set and corrected validation history. |
| `references/sectors/logistics.md` | Direct safety owner pointer; existing TGA licensing ownership preserved. |
| `references/business/consumer-apps.md` | HungerStation meal-safety discovery pointer. |
| `research/native-review-sheet.md` | Pending native review for marked Saudi Arabic example. |
| `research/reports/food-delivery-safety-opus-review-2026-11-11.md` | External review provenance, dispositions and final verification. |
| `research/notes/food-delivery-safety/opus-validation.md` | Retained post-correction answers and per-case assessment. |

## Unresolved questions and boundaries

1. SFDA's Arabic hot-holding exception says above 63°C while English says below 63°C. Neither is silently corrected.
2. Restaurant display two-hour, hot-holding six/four-hour and immediate-consumption provisions overlap internally and with SFDA 63°C. Pickup-shelf display classification and S01 measuring point remain unresolved. No express repeal or authoritative reconciliation was established.
3. S01 itself has no numerical cap, but in-force S34 row 11/4/2 penalizes delivery exceeding 60 minutes. Its start event and historical decision number remain unresolved. This is separate from the consumer hot-weather exposure allowance.
4. Exact website publication day for S01, standalone SFDA-hygiene commencement and the original Gazette receipt for S33 remain unresolved. Binding document identity and the dates actually verified are retained.
5. No platform/vehicle-specific Saudi meal-temperature, contamination or illness dataset was established. Surveys of perceptions and restaurant equipment are labelled accordingly. No measured degrees-per-bag-opening or bacterial doubling estimates were invented.
6. Food-contact material suitability, current standard editions and any product-specific certification still require source-level checks for a particular purchasing decision. A general packaging FAQ is not approval of an item.
7. The SFDA form execution and deployed Ithlaq-agent behaviour were not tested. Native Saudi copy review is pending and marked in the review sheet.
8. S35 order-delivery commencement is unresolved. S36 motorcycle regulation commencement was verified from its Gazette adoption decision: 7 August 2026. Particular SASO specifications remain unresolved. SFDA.FD5036:2026 was an unverified search lead only and supplies no current obligation.
