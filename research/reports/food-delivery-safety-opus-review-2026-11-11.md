# Claude Opus review of food delivery safety

Date: 11 November 2026, Asia/Riyadh. Requested by the user before pushing. Reviewer identity: `saudi-food-safety-opus-20261111`; session `62a0dddf-a960-4da3-800d-14eb4da241ba`; actual CLI model `claude-opus-5-5`. The CLI used read-only plan permissions with web and built-in agents available, CPU affinity 0–3, and no imposed time/turn limit. No nested model CLI was authorized. The controlling Codex session owns corrections and the push.

Baseline: `37e045f6094624aa5243e8b6bdba70ea2b796d77`. Opus read all 10 initial changed files against a SHA-256 manifest, owner conventions and primary sources. It ran 10 fresh-agent answers for 9 distinct prompts. Its initial verdict was **not ready to push**. A successful invocation is a completed advisory review, not proof that findings are correct.

## Findings and coordinator dispositions

Primary-source identities, direct URLs, dates/status and exact claims: [claim register](../../skills/saudi-context/evidence/food-delivery-claims.md). This table paraphrases advisory findings and records what was changed after source checks.

| Finding | Disposition and evidence |
|---|---|
| B1, temperature measuring point | Corrected S01 vehicle/container wording, added 0–4°C chilled definition and unspecified measuring point; no automatic breach from a food-probe reading. Updated C02, FD5 and related text. |
| B2, restaurant waiting | Added S26 display two-hour and no-equipment immediate-consumption clauses, retaining internal 2/4/6-hour and S05 conflicts and unresolved pickup-shelf classification. C44, FD11/FD20. |
| B3, child triage | Independently read NIDDK S19; split adult/child durations, infant fever/dehydration signs and prompt care for pregnancy/older/immunocompromised adults. C25, FD15/FD17. |
| B4, missed 60-minute offence | Verified S34's official ساري status and original row 11/4/2. Added per-order/licence-holder scope, warning and unknown clock start. Removed the claim that a one-hour delivery cap was unverified. C46, FD12. |
| M9, TGA/equipment/complaints | Added S35/S36 and C47–C49, motorcycle assignment qualification and complaint routes. Source reconciliation corrected Opus: three **working** days, and municipal row 7/4/2 says suitable container rather than literally insulated. Found S36's separate Gazette adoption, resolving its effect from 7 August 2026. S35 commencement remains unresolved. |
| M8, neurological symptoms | Independently read MOH S21, added eye/speech signs and immediate emergency assessment. No symptom-based botulism diagnosis. FD16. |
| M1, qualitative transport tolerance | Added S05 conditional excursion clause without inventing a duration or resolving its relationship to S01. C06. |
| M2, rice storage conflict | Downloaded S18, visually checked printed p.7 because text-layer digits were corrupt, and confirmed SFDA rice 4–6/meat 3–4 days. Added S26 restaurant 2–3 days and labelled the shorter FSA delivered-rice precaution inferred. C16. |
| M3, Saudi sauces | Read S26 §5.5.5, added adopted restaurant sauce controls with exact scope and no consumer acidification recipe. C50. |
| M4/M5, validation | Withdrew broad qualification from the initial 11 answer summaries. Corrected misleading criteria and added 10 cases. Final 21-case answers and scoring are retained separately, with snapshot/model provenance. |
| M6, emergency routes | Emergencies first; 997 or 911 where available, 937 advice separate, linked existing number owner. Added national MOMAH 940 source S37. |
| M7, uncertainty | Added a conditional made-to-order default and specific reasons for greater concern. Did **not** adopt Opus's blanket suggestion to reheat for vulnerable eaters regardless of prior history; reheating remains conditional on safe handling and cannot rescue abuse. C51. |
| Minor source/editorial/discovery items | Corrected S18 title, removed unsupported recycling-mark citation, exposed S09 date-verification disagreement, corrected S27 update metadata, expanded courier duties, added immediate-consumption warning, native-review tag/sheet, owner pointers, refunds/public-allegation routing and Western digits. No specific refund/compensation outcome guaranteed. |
| Optional research leads | Did not import unverified SFDA.FD5036:2026 or outbreak figures as operative rules/platform evidence. Kept the former as a research gap. |

The initial review's 10-file hash manifest and raw CLI event stream remain temporary evidence under `/tmp/saudi-food-safety-opus-20261111`; they are not shipped runtime resources. Only text outputs were read, with no hidden reasoning published. The retained answer record below makes final validation inspectable without those temporary files.

## Final reviewed snapshot and validation

The same Opus session completed post-correction review successfully and recommended pushing: "There are no remaining release blockers." It verified all 15 snapshot hashes before and after testing. Four fresh blind agents, each with event model `claude-opus-5-5`, answered 21 prompts in disjoint groups. All 21 were scored pass by Opus. [Retained complete answers, per-test scoring and all 15 hashes](../notes/food-delivery-safety/opus-validation.md).

The controller read the actual consumer answers and checked review findings against primary evidence. The answer record discloses two loose S01 consumer paraphrases (FD1/FD21) and some conservative medical over-escalation. The live regulatory wording was correct; an additional default now directs ordinary consumers to consumer guidance and reserves S01 legal figures for compliance questions with their exact object. The live reference also explicitly names the verified danger zone, cloud-kitchen scope and expanded source clauses. These changes are source-backed clarifications of existing claims.

Minor criteria were corrected to match the question rather than demand unrelated operator detail: FD3 may explain the timer distinction; FD8 vehicle type is optional where relevant; FD11 shelf classification belongs in FD20; S36 is optional for FD13's S35 assignment question. FD12's spacing now matches the prompt actually tested. One residual advisory observation was rejected as stale: the F&B licence stack already contains the delivery-permit pointer at line 43 in the reviewed snapshot.

The final same-session Opus review again recommended pushing, with no safety/regulatory blockers and 4/4 targeted blind reruns passing. The same 15 hashes matched before and after. Two fresh Opus agents answered FD1/FD21 and FD4/FD20. Consumer reruns no longer introduced S01 figures; legal answers preserved vehicle/container scope and the measuring-point caveat. Complete answers and the final tested manifest are appended to the validation record. Across both rounds this is 21 distinct scenarios plus 4 targeted reruns. Only this evidence report and the retained-answer record were completed after that snapshot; live instructions and claims stayed unchanged.

The controller recorded an incidental FD20 overstatement about cold-food allowances: it must not be read beyond S26's immediate context, because S05 has a cold service/display exception. The live register explicitly preserves that text. Together with some conservative medical over-escalation, this limits what the passing model samples establish. Opus's scores are advisory; no flawless-model or deployed-agent claim is made.

Final document checks: skill validator reports `Skill is valid!`; local links, source IDs, 37 catalogue sources, 51 unique claims, table columns and diff whitespace pass. Checks use one CPU. The final staged diff is limited to the 15 listed Markdown files. No application code or reporting-form submission was tested.

## Limits

This is review of the written skill. It does not test a deployed Ithlaq agent, courier trips, food contamination, reporting-form submission or native Saudi copy acceptance. Opus could not independently reopen FoodSafety.gov S08 because of 403 responses; the initial research had read it. Source-access limitations and legal ambiguities remain in the main [research report](food-delivery-safety-2026-11-11.md) and register. In particular, S35 commencement, S01 measuring point, S26 internal overlap, S34 clock start and material-specific SASO specifications remain open. S36 commencement was resolved from its Gazette adoption decision.
