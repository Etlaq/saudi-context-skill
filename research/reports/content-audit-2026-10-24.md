# Saudi-context audit and editorial review, 24 October 2026

The active skill is more consistent after this review. Confirmed validator defects, compliance errors and cross-file contradictions were corrected. The writing pass removed repetition, blanket cultural claims, rigid style prescriptions and unnecessary emphasis while preserving Arabic examples, quotations, commands and evidence labels. Native Saudi review and live government-integration qualification remain outstanding.

## Revision and scope

The review began at `0f15d76`. At that point, ten legal and investment research files were untracked; this review preserved their text. Another session edited the repository concurrently and committed the combined work and those research files as `82435c4` during the review. That checkpoint was preserved. The final audit artifacts and follow-up corrections are additional working-tree changes; this session did not commit or push them.

The inspected corpus now has 73 tracked files at that checkpoint: 37 active Markdown references, the entrypoint and README, three script files, 27 research documents, the changelog, the SVG, licence and ignore file. Three delegated streams reviewed language/business/examples/sectors, technical/localization/core, and compliance/legal research. The coordinator reviewed routing, installation, cross-file behavior, investment research and combined changes. Historical research was examined as evidence and proposed work, not silently promoted into active instructions.

The previous audit's F01–F29 were checked against current content. Most earlier corrections remain present. Residual invoice-applicability wording was found and corrected again. This report describes the current review rather than reissuing the earlier findings as new defects.

A full corpus review does not mean every external claim has been independently established. Consequential defects received source checks or executable reproductions. The external availability sweep covers active-reference URLs; the research archive's much larger source set was not fetched in full.

## Confirmed findings and disposition

Priorities describe the consequence of following the instruction. High can change a legal, financial or identity decision; medium can produce incorrect validation, integration design or published content.

| ID | Priority | Finding and consequence | Disposition |
|---|---|---|---|
| A01 | High | Shared Hijri year bounds were presented as enough for JS/Python consistency. ICU 78.3 and `hijridate` 2.6.0 disagree within those bounds, including future dates. A document date or age gate can shift by a day. | Corrected the contract in [calendar-time.md](../../skills/saudi-context/references/core/calendar-time.md), [forms-and-fields.md](../../skills/saudi-context/references/localization/forms-and-fields.md) and script documentation. Require one canonical converter/table or service and preserve original document parts. The two libraries remain distinct implementations. |
| A02 | Medium | Both IBAN validators accepted check digits `00`, `01` or `99` when the modulo remainder happened to equal one. For example, `SA0080000000000000000044` passed although canonical check digits are `97`. | Fixed both implementations by recalculating check digits, with six regression checks per implementation. [SWIFT validation scenarios, section 4.3](https://www.swift.com/es/swift-resource/12361/download) specifies recalculation and comparison. |
| A03 | Medium | Without its optional converter, Python reported `date.converter_missing` for impossible Gregorian dates such as 30 February. Invalid input was misclassified as a deployment problem. | Validate Gregorian dates with the standard library before testing converter availability; added three regression checks. |
| A04 | High | The signup example asserted an overseas analytics transfer route through consent and SCCs alone, omitting the applicable exemption case and related conditions. | Replaced the assertion with a completion placeholder and a case/safeguard/risk-assessment check in [signup-flow.md](../../skills/saudi-context/references/examples/signup-flow.md). Use the [SDAIA transfer regulation](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/RegulationonPersonalDataTransferOutsidetheKingdom) for the actual processing. |
| A05 | Medium | Tax guidance identified per-category VAT as BT-110. That is the total VAT amount; category VAT is BT-117. The confusing identifier also appears in section 10 of the cited ZATCA document. | Corrected the identifier and explained the source inconsistency. Section 8.5 and BR-CO-14/17 distinguish the fields in the [official XML standard](https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf). |
| A06 | Medium | DPIA guidance treated a public-facing product as a sufficient trigger and omitted the actual conditional tests. | Replaced it with Article 25 screening in [data-protection.md](../../skills/saudi-context/references/compliance/data-protection.md), using the [implementing regulation](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2). |
| A07 | Medium | The health-consent example required renewed consent for every wording version, regardless of whether processing changed. | Renewal now depends on the existing consent's scope. UI choices, bilingual notices, self-service and unknown-age safeguards are identified as recommendations rather than statutory requirements. |
| A08 | Medium | Sector records used MOI identity numbers as a default person key, contradicting minimization and excluding document paths that do not have that number. | Use an internal record key; collect operational identifiers when required and keep their issuer/type in [sector-records.md](../../skills/saudi-context/references/localization/fields/sector-records.md). |
| A09 | Medium | The root file made every Islamic date provisional, including historical document birthdates, and described evidence-dependent format rules as fixed. | Restricted provisional status to future announcement-dependent observances; preserved requirement scope and claim labels. Specified the three digit sets the scripts actually handle. |
| A10 | Medium | Root and tool routing required MCP even when a primary publisher could supply verified religious text. | Permit a named-edition primary-publisher fallback in the root, religious-text and tools files. Exact text, attribution and verification remain required; failed verification leaves a placeholder. |
| A11 | Medium | Sales checklists retained blanket Fatoora and B2B-invoice duties after applicability was narrowed in the tax owner file. The tax checklist also implied every supply uses 15%. | Apply invoice duties to the relevant seller and supply, and check standard, zero-rated or exempt treatment. |
| A12 | Medium | The landing-page example used median delivery time to substantiate an unconditional 45-minute promise. A median does not establish that deadline for every order. | Require evidence, coverage, hours and exceptions; qualify or remove the claim in [landing-page.md](../../skills/saudi-context/references/examples/landing-page.md). |
| A13 | Medium | Broad language-authority wording could make every bilingual commercial contract Arabic-prevailing, and verb-first editing treated valid subject-first Arabic as an error. | Separate governing-law text from a contract's controlling-language clause. Make sentence-order guidance contextual in sales and Arabic style references. |
| A14 | Medium | The calendar reference discouraged all food promotions during fasting hours, contradicting its pre-iftar ordering examples. | Distinguish ordering and fulfilment from eating/drinking imagery, with campaign-specific timing. |
| A15 | Medium | Cloud-region text gave an unsupported exact Microsoft launch month and categorical availability claims. Insurance routing also used a legacy authority without qualification. | Use announced targets, check live region/service availability, and route current insurance questions through the Insurance Authority. [Microsoft's announcement](https://news.microsoft.com/source/emea/2026/02/microsoft-confirms-saudi-arabia-datacenter-region-available-for-customers-to-run-cloud-workloads-from-q4-2026/) says Q4 2026. |
| A16 | Medium | README installation omitted the private-repository prerequisite; unauthenticated GitHub access returned 404. Maintenance instructions also conflicted about automatic full rewrites. | Authenticated GitHub metadata confirmed `visibility: private`. Added the access prerequisite and aligned task-specific verification with requested monthly maintenance. Installation itself was not exercised. |

## Research findings retained for maintainers

These are issues in supporting research or its proposed changes. They were not resolved by changing historical evidence or adding new legal/capital-market references.

1. **Legal recommendations exceed the evidence.** [The legal synthesis](Saudi%20legal%20system%20and%20business%20law.md), around lines 295 and 394, converts an acknowledged unknown boundary between legal information, legal consultation and AI assistance into blanket prohibitions on applying law to facts or drafting pleadings. Its own foundations notes say no official AI-specific boundary was retrieved. Licensed-practice rules require care; these citations do not establish every proposed prohibition.
2. **Precedent is oversimplified.** The legal synthesis around line 11 infers that Supreme Court principles are nonbinding from a mandatory referral procedure. That procedure does not itself establish how freely a court may depart. The BOE Judiciary Law fetch returned 502 during this review, so the underlying position remains unrefreshed.
3. **Contract language is overstated.** The legal synthesis around line 397 makes Arabic control every B2B draft. The contract notes discuss an English-prevailing clause and certified Arabic court translation. These are different questions and need scoped guidance.
4. **Not every QR is a URL.** The legal synthesis around line 338 proposes that every document QR open an official domain. ZATCA QR payloads are Base64/TLV. Verification must follow the issuer's actual scheme.
5. **Absence is treated as proof.** The legal synthesis around line 299 treats absence from BOE and the gazette as evidence that something is not law, despite its acknowledged search and retrieval limits. The supported conclusion is unknown.
6. **Currency risk is oversimplified.** The investment synthesis and outbound notes contrast almost no USD/SAR risk with HKD/EUR risk. The [Hong Kong Monetary Authority](https://www.hkma.gov.hk/eng/key-functions/money/linked-exchange-rate-system/how-does-the-lers-work/) operates a linked USD exchange-rate system. Distinguish trading currency, underlying asset exposure, spreads and residual peg risk before recommending an implementation or risk statement.
7. **Investor definitions need every condition.** The investment synthesis abbreviates GCC legal-entity eligibility to majority GCC ownership. The [CMA rules, Article 2](https://cma.gov.sa/en/RulesRegulations/Regulations/Documents/Rules_for_Foreign_Investment_in_Securities_en.pdf) also specify GCC nationality and include GCC-government ownership. Its categorical foreign-issuer exception should retain the rule's Main Market scope. The current official PDF does confirm the 2026 amendments, foreign access and the stated ownership restrictions; the [CMA announcement](https://cma.gov.sa/en/MediaCenter/NEWS/Pages/CMA_N_3974.aspx) confirms the 1 February commencement.
8. **Evidence labels drift across research.** Some notes define `verify` as a primary page read, others include search excerpts; `product default` sometimes means an unsourced recommendation. Active references define these labels more narrowly. Preserve the underlying retrieval status when promoting a claim.
9. **Cultural population inferences need scope.** CST survey/internet-user results and advertising-platform gender estimates do not automatically describe Saudi citizens as a population or establish expatriate identity. Retain the measured population, sample, year and method. The active culture references now give more qualified guidance; archived synthesis language needs that same scrutiny before reuse.

The new research proposes legal-system, official-document, capital-market and company-equity references. Those would expand coverage substantially. This audit did not create them or treat their proposed rules as qualified guidance. During finalization, another session began adding `references/sectors/capital-markets.md` and `references/business/company-ownership.md`. Those files are outside the frozen `82435c4` corpus and were still being authored. A read found the same abbreviated GCC-entity definition and HKD-risk claim described above, plus a pointer to the then-missing `references/business/company-ownership.md`. These are unresolved findings in concurrent work, not corrections completed by this review. Re-run source, routing and consistency checks after that expansion settles.

## Verification

| Check | Result and meaning |
|---|---|
| Skill manifest | `quick_validate.py .`: passed. This checks packaging, not task quality. |
| JavaScript self-tests | 129 passed, zero failed, Node 26.7.0 / ICU 78.3. |
| Python without optional converter | 125 passed, zero failed, three conversion checks skipped. |
| Python with isolated `hijridate` 2.6.0 | 128 passed, zero failed, zero skipped. No global dependency was installed. |
| Non-date JS/Python comparisons | 4,104 deterministic comparisons passed, covering format validators, amounts, digit and search normalization. This is a sampled input set, not a proof for every input type. |
| Date-converter comparison | 1,931 dates sampled every 29 days from 1 August 1924 through 16 November 2077. There were 758 differences, including boundary acceptance differences. This measures disagreement, not which library is correct. |
| Local Markdown links and artwork | All 98 actual local Markdown links in the final inspected corpus resolved; Markdown fences balanced; bundled SVG parsed as XML. No rendered UI or artwork byte-identity claim follows. |
| Desk walkthroughs | Signup/consent and Hijri birthdate/IBAN scenarios reviewed through the router. They exposed the transfer sample, provisional-date wording and converter-direction issues, which were corrected. These are model walkthroughs, not native-reader or installed-agent evaluations. |
| Integration access | quran.ai initialization and tool listing succeeded, reporting v0.1.9. Qafiyah initialization returned 403. No government production integrations were exercised. |
| Diff formatting | `git diff --check` passed during the final review. |

### Source availability

The sweep extracted 393 unique active-reference URLs at the time it ran. It used HEAD, then GET for unsuccessful HEAD responses, with TLS verification enabled. Final recorded statuses were 313 HTTP 200, one 202, two 307, five 404, 23 403, four 405, eight 406, one 429 and 36 transport failures. Some 200 responses may be login or challenge pages. These results establish neither content support nor general service availability.

The five GET 404s included:

- GitHub repository: explained by its private visibility, confirmed through authenticated metadata.
- MoF leadership shortcut: replaced with the working [official leadership page](https://mof.gov.sa/en/about/Ministryleaders/Pages/default.aspx).
- Asian Ethnology article download, Shaqra University's shila page and an Arrajol article: current source-access gaps. Their failure does not disprove the underlying claims. Recover equivalent source text before relying on those citations.

The raw sweep is a point-in-time inventory. Later corrections and newly added citations are not retroactively represented in that inventory. BOE legal texts returned 502 through browsing; SAMA artwork retrieval failed TLS verification directly and returned 502 through browsing. Those limitations remain explicit.

## Remaining qualification limits

- Native Saudi review is still needed for dialect, copy naturalness, honorifics and verse. Model editing cannot establish that review.
- Legal majority on a day-30 Hijri birthday whose anniversary month has only 29 days needs an applicable legal counting rule before enforcing an age gate. The calendar reference now flags this unresolved boundary.
- The canonical Hijri table must be selected by the implementing product. Shared year bounds and passing individual self-tests do not resolve table disagreement.
- Government APIs, contractual access, ZATCA signing/clearance/reporting, payment ownership, production privacy controls and rendered/device behavior remain untested.
- Official plate mappings, some field formats and bank-code mappings retain their existing secondary, inferred or unknown labels. This review did not upgrade them through repetition.
- Public installation, artwork provenance/byte identity, all archived source claims, and current Qafiyah availability remain unqualified.

## Evidence and reproduction

- [Reviewed file hashes](audit-2026-10-24/reviewed-file-hashes.json), binding the inspected working files to checkpoint `82435c4`.
- [Source availability results](audit-2026-10-24/source-availability.json).
- [Validator comparison harness](audit-2026-10-24/validator-parity.py). Run from the repository root with Python and Node available. Its calendar comparison requires `hijridate` 2.6.0; missing it stops that phase explicitly.
- [Recorded comparison output](audit-2026-10-24/validator-results.txt).
- [Signup desk walkthrough](audit-2026-10-24/signup-walkthrough.md).
- [Birthdate desk walkthrough](audit-2026-10-24/birthdate-walkthrough.md).

Walkthroughs retain observations from the moment they ran, including defects corrected afterwards. Read the disposition table above for their final status.
