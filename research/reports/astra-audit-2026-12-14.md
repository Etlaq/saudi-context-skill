# Saudi Context — independent post-Carbon audit

**14 December 2026 · Working tree based on `df20aa2` · Read-only**

**Verdict:** The upgrade materially improves the skill. Its structure is sound, and several important regulatory, Arabic and operational corrections hold up. I would retain the upgrade, address the P1 findings below before release, and keep the monthly source review open.

I conducted this review independently from the project root, without other agents or file changes. I compared my findings with the upgrade and Carbon reports afterward.

Paths below are relative to `skills/saudi-context/references/` unless otherwise specified.

## 1. Structural and installation audit

| Check | Result |
|---|---|
| Working tree | 130 modified tracked files, including 120 skill files |
| Router completeness | **Pass** — all 101 guides routed |
| Size limits | **Pass** — index is 138 lines, 11,745 characters |
| Citation pairing | **Pass** — 94 companions, seven exempt examples |
| Orphan citations | **Pass** |
| Relative Markdown links | **Pass** — including URL-decoded paths and standalone package boundaries |
| Scenario catalogue | **Pass** — 108 unique IDs, referenced guide paths resolve |
| Food evidence register | 37 source records and 51 claim records, unique IDs |
| `git diff --check` | **Pass** |
| Installed copy | **Stale** — 120 differing files under `~/.agents/skills/saudi-context` |

The retained backticked `research/...` paths in citations are maintainer references, outside the standalone package. They are distinct from broken guide links.

**Installation concern:** `README.md:9–15` installs from GitHub. That command cannot install these unpublished changes. For release verification, compare the installed directory against the exact published skill tree and run a distinguishing scenario such as FD13. The unrelated `.agents/skills/fframes-video/` and `skills-lock.json` should remain outside the release.

## 2. Priority findings

### P1 — International baggage claims can miss their deadline

**Verified.** `compliance/consumer-rights.md:27,54–56,69–77` and `citations/compliance/consumer-rights.md:7–13,31`.

The guide correctly distinguishes the Montreal liability ceiling but subsequently recommends filing within 60 days without the treaty’s shorter notification deadlines.

**Reproduction:** “My checked suitcase arrived damaged on an international flight ten days ago. Can I wait until next month to complain?”

Montreal Convention Article 31 requires prompt written notification, ordinarily within seven days of receiving damaged checked baggage or 21 days of delayed baggage becoming available. Missing the applicable deadline can defeat the claim.

Also, GACA Article 3(2) conditions its inbound national-carrier exception on compensation under departure-country regulations. The guide currently says the foreign law merely *applies*.

**Correction:** Separate treaty notice, airline complaint and regulatory escalation clocks. Preserve proof of written notification. Check actual compensation before excluding GACA coverage.

[Montreal Convention, Schedule VI, Article 31](https://laws-lois.justice.gc.ca/eng/acts/c-26/FullText.html) · [GACA regulations, Articles 3 and 15](https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Consumer-Protection/Passenger-Rights-Protection-Regulations-EN.pdf?as=0&hash=CAA102A31F884894A517602A4264F99C)

### P1 — A newly gazetted commercial law is missing

**Verified omission.** `compliance/compliance-laws-map.md:31–48`, `compliance/contracts-and-arbitration.md:7–18`.

The Commercial Transactions Law, **نظام المعاملات التجارية**, was published on 13 November 2026. Articles 269–271 repeal three preceding laws upon commencement, provide for accounting-record regulations and establish a 180-day commencement period. Article 218 addresses promissory-note particulars.

**Reproduction:** “Which rules should our finance platform implement for promissory notes and commercial accounting records in June 2027?”

The existing enforcement transition alone cannot answer this.

**Correction:** Add the new law as a separate forthcoming transition, approximately 12 May 2027 by calculation. Distinguish instrument creation, substantive validity, registration and enforcement. Check the decree and implementing instruments before assigning applicability to existing transactions.

[Official Gazette — Commercial Transactions Law](https://www.uqn.gov.sa/decisions-and-regulations/4002380) · [Approval decision](https://www.uqn.gov.sa/decisions-and-regulations/4002378)

### P1 — Phone deduplication can merge different customers

**Verified contract defect.** `localization/forms-validation-and-ux.md:59`, `localization/fields/contact-and-address.md:8–15`.

The instruction to deduplicate legacy numbers using their last nine digits is unsafe for mixed-country datasets.

| Input | Last nine digits |
|---|---|
| `+966501234567` | `501234567` |
| `+971501234567` | `501234567` |

These are distinct international numbers.

**Correction:** Parse with explicit country context, compare complete canonical E.164 values and treat uncertain legacy matches as review candidates. Never merge accounts solely from a suffix match or assume current phone control establishes historical ownership.

### P1 — Payment replay protection needs a stronger invariant

**Verified ambiguity in newly added guidance; implementation risk.** `localization/payment-ux-and-integration.md:72–75`, `docs/agent-scenarios.md:142`.

R3 covers repeated delivery of the same capture and refund. A fulfilment guard implemented as `(order_id, payment_id)` permits a second fulfilment when two payment attempts for the same order both succeed.

**Reproduction:** Order `O1` receives successful captures `P1` and `P2`, each with distinct webhook IDs, after the customer retries a timeout.

**Correction:** Enforce atomic fulfilment uniqueness at the order or fulfilment-unit level. Record both financial movements, reconcile excess capture separately and distinguish pending, successful and failed refunds. Event-ID deduplication alone is insufficient.

[Stripe’s documented duplicate-event behaviour](https://docs.stripe.com/webhooks#handle-duplicate-events) provides a useful provider-specific example. Verify equivalent semantics with each supported PSP.

## 3. Field, normalization and Arabic findings

### P2 — Internationalized email guidance is internally inconsistent

**Verified.** `localization/fields/contact-and-address.md:110–113`, `localization/forms-and-fields.md:95`.

The guide allows deliverable internationalized domains while prescribing default `z.email()` validation.

`customer@مثال.السعودية` fails that validator. Its ASCII domain representation, `xn--mgbh0fb.xn--mgberp4a5d4ar`, also fails Zod’s default alphabetic-only terminal-label rule.

**Correction:** Choose an explicit IDNA-aware domain validator, distinguish Unicode local-part support, preserve the original address and test the actual sending service. Align browser validation with that policy.

[Zod email documentation](https://zod.dev/api?id=emails)

### P2 — New pasted-phone restriction loses legitimate inputs

**Verified from the revised grammar.** `localization/fields/contact-and-address.md:71–76,102–108`.

The bounded label is an improvement, but requiring the next character to be a digit or `+` rejects combinations of otherwise supported forms.

- `Mobile: (050) 123 4567`
- `جوال: (٠٥٠) ١٢٣ ٤٥٦٧`
- `جوّال: 0501234567` if implemented as letters only, excluding combining marks.

**Correction:** Allow a bounded opening parenthesis after the delimiter and explicitly define permitted Arabic combining marks within labels. Retain rejection of unsupported digits, controls and arbitrary prefixes.

### P2 — Consent example omits an analytics choice

**Verified example gap.** `examples/signup-flow.md:17–23,92–100,106–109`.

The flow provides a marketing checkbox and requires separate analytics consent records, yet contains no analytics choice. The Arabic purposes summary also omits analytics while the legal-basis and transfer paragraphs include it.

**Correction:** Add a separate optional analytics control, its actual purpose, withdrawal behaviour and declined-state test. Alternatively remove analytics from this worked example.

Suggested copy for native review:

> أوافق على استخدام بيانات تفاعلي مع التطبيق لتحسين الخدمة. ويمكنني سحب موافقتي في أي وقت من الإعدادات.

[SDAIA Implementing Regulation, Article 11](https://dgp.sdaia.gov.sa/wps/wcm/connect/2a9a4744-a2ae-444f-bad2-6dacde843637/The%2Bimpelementing%2Bregulation%2Bof%2Bthe%2Bpersonal%2Bdata%2Bprotection%2Blaw.pdf?MOD=AJPERES)

### P2 — The evidence default lost an explicit requirement

**Verified regression.** `skills/saudi-context/SKILL.md:29`, `core/sources.md:68`.

The revised default adds valuable transition and deadline instructions but removes the explicit instruction to date regulated claims. The owner guide still requires it.

**Correction:** Restore “Date regulated claims” alongside the new requirements. The index has only 255 characters of remaining capacity.

### P3 — Arabic transactional copy needs a final consistency pass

`examples/transactional-messaging-and-states.md:40–43,55–62`, `research/native-review-sheet.md:453`.

«تأكّد طلبك» is understandable, although «تم تأكيد طلبك» or «أكّدنا طلبك» is clearer confirmation copy. This is an editorial judgment pending native review.

The receipt example should also demonstrate isolation of `{order_id}`, `{last4}` and `{support_url}` directly, consistent with `localization/arabic-documents-and-email.md:46`.

## 4. Independent scenario and runtime checks

| Probe | Result |
|---|---|
| S2 — two published Saudi IBAN examples | Both returned mod-97 remainder 1 |
| S3 — ICU 78.2 lower boundary | `1924-08-01` returned `1342-12-29` |
| S3 — converter disagreement example | ICU returned `1451-04-06` for `2029-08-17` |
| S10 — locale defaults | Confirmed Gregorian for both, `arab` for `ar-SA`, `latn` for `ar` |
| Identity Luhn vectors | Published examples produced remainders 0, 0 and 2 |
| R1 — unavailable SPL lookup | Guide supports manual draft and carrier acceptance |
| R8 — collisions | Name selection and plate-type separation are correctly distinguished |
| FD13 — motorcycle restriction | Live guidance and S35/C48 agree internally |
| C9 extension — international baggage | **Fail** — missing treaty notice clocks |
| R3 extension — two successful payment attempts | **Incomplete** |
| R7 extension — labelled parentheses | **Fail under literal grammar** |

Add these three failing extensions, cross-country phone collisions, IDN email and analytics refusal to `docs/agent-scenarios.md`.

## 5. Comparison with Carbon and upgrade reports

I agree with retaining the corrected ICU boundary, plate-specific folding, bounded phone labels, separate VAT applicability, SPL outage handling and distinction between Nafith and Nafath.

Targeted research also supports the [SAR 40,000 customs declaration threshold](https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/customs-individual/Travel-pages/declare.aspx), [Wave 25 announcement](https://zatca.gov.sa/ar/MediaCenter/News/Pages/wave25-e-invoicing.aspx) and [Apple Pay network-version lookup](https://developer.apple.com/documentation/applepayontheweb/supported-networks).

The upgrade report’s R3, R7, R19 and C9 passes remain reasonable for their original prompts. The additional cases above expose coverage limits. Carbon’s proposed importer, procurement and regulated-cloud work remains worthwhile, after the higher-priority corrections.

**New maintenance idea:** Maintain a small transition register containing publication date, commencement rule, affected instruments, transitional exceptions, owner guide and next review date. The November commercial law demonstrates why URL availability alone cannot establish current coverage.

## 6. Limitations

This was a repository-wide structural and content review with targeted primary-source verification, selective detailed reading and local runtime probes. It was not a line-by-line recertification of every external source or an execution of all 108 scenarios through a fresh model. I did not independently establish every food-regulation clause, pending broker licence, native Arabic preference, provider integration or production installation.

Keep the monthly review date unchanged. No files, installed skills, reports or changelog entries were modified.