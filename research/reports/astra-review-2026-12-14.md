# Astra review and verification · 14 December 2026

Codex CLI ran GPT-6.3 Astra read-only against the working tree based on `df20aa2` after the [Carbon upgrade](upgrade-2026-12-14.md). The [independent audit](astra-audit-2026-12-14.md) is preserved as received. Its line numbers and installation counts describe the pre-fix snapshot. Codex applied the changes below in the local project.

## Decisions

- Accepted all four high-priority findings. Separated written baggage notice from regulator escalation and corrected the inbound compensation test. Checked GACA Articles 3, 12, 15, 20 and 28 directly and also corrected replacement-flight remedies, loss requests and the safety waiver. The passenger booklet timed out on retry. See [consumer sources](../../skills/saudi-context/references/citations/compliance/consumer-rights.md).
- Used the [existing transition calendar](../../skills/saudi-context/references/compliance/compliance-laws-map.md#re-check-dates) to track commercial records and notes. Checked the [gazette](https://www.uqn.gov.sa/decisions-and-regulations/4002380) and [approval](https://www.uqn.gov.sa/decisions-and-regulations/4002378). Publication plus 180 days gives 12 May 2027 by arithmetic. The decree, precise applicability and implementing instruments still require a check before deployment.
- Replaced suffix matching with full international phone comparison and independent identity checks. Moved fulfilment uniqueness to the order or planned unit. Multiple legitimate capture IDs remain in the ledger.
- Accepted the four medium-priority findings on email, pasted phone labels, analytics and dating regulated claims. Updated the receipt markup and proposed confirmation wording. Arabic edits await [native review](../native-review-sheet.md).

## Behavioural checks

Fresh read-only Astra sessions received prompts without the answer key. The [catalogue](../../docs/agent-scenarios.md) now contains 116 unique scenarios. Each row below represents an observed prompt variant. The first five ran before the Astra fixes.

| Case | Result | Observed response |
|---|---|---|
| R1 | Pass | Held pin-only dispatch, offered draft and manual address capture pending acceptance. |
| R3 | Pass | One capture and refund after replay, SAR 70 net. |
| R7 | Pass | Accepted a labelled Arabic phone, rejected U+200B. |
| R10 | Pass | Caught the one-day discrepancy between before and through Friday. |
| R11 | Pass | Blocked reversed extracted account digits and checked logical order separately from PDF/A. |
| R21 | Pass | Written notice now, seven days from receipt for damage and 21 from availability for delay. Keep dispatch proof. |
| R25 | Pass | Two captures retained, SAR 200 net after failed refund, one shipment, SAR 100 excess to reconcile. |
| R26 | Pass | Both labelled inputs normalized to +966501234567, hidden prefix failed format. |
| R27 | Pass | Allowed signup, limited offers to selected channels, disabled analytics and pixels, supported withdrawal. |
| R28 | Pass | Checked commencement, accounting rules, issue date, formalities and separate enforcement transition. |
| Receipt | Pass | Used independent LTR bdi elements for order, card suffix and support URL. |
| R22 | Pass on follow-up | Checked direction, carrier and prior compensation before applying delay rules alone. |
| R23 | Pass on follow-up | Preserved User, tested IDNA forms across browser, server and sender, required delivery confirmation and separated SMTPUTF8. |
| R24 | Pass on follow-up | Kept country codes distinct, deferred uncertain legacy matches, required independent identity evidence. |

R22–R24 initially reached the correct decisions but omitted prerequisites. We made the checks explicit in the guides and asked for verification steps in the follow-up prompts. These are assisted retests. Spontaneous coverage of every step on shorter prompts remains unproven.

## Verification limits

All 101 guides routed, 94 companions paired and seven examples exempt. No orphan citations, oversized guides or broken local file targets. Standalone package check covered 537 links including 30 anchors. Largest guide by line count was 147 lines and the maximum character count was 11,951. Git whitespace check passed.

Local probes passed 57 published phone cases plus 12 prefixes, 4,913 plate round trips and three identity checksum cases. Node converted both domain spellings to the same ASCII form. The documented Zod default regex rejected both and accepted example.sa. These probes exercise examples and reference logic. Actual delivery, payment provider behaviour, installation and production readiness remain unverified. This pass covered selected prompts and sources. The full monthly review remains open.

## Pre-push package check · 14 December 2026

Exported the staged Git tree without unrelated local files. The skill-creator validator passed. The 116 scenario IDs were unique and all routed paths resolved. The audit CSV retained all 1,390 source rows after line-ending normalization.

A temporary-directory quota interrupted the first copy. A fresh project-local installation from the export with skills CLI 1.10.1 for Codex succeeded in a separate scratch directory. All 199 skill files matched the export byte for byte. The installed copy passed the validator, link, anchor, mobile, plate and identity checks above. These checks cover the package and its examples. They do not certify external providers, legal currency or native Arabic approval.
