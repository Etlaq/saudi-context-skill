# Saudi Context content audit, 23 October 2026

The skill is useful as a map of Saudi workflows, but the current content needs correction before its legal, employment, healthcare-integration, and financial instructions are relied on. This audit identifies 29 findings: nine high priority and twenty medium priority. Separate coverage gaps and unresolved evidence are recorded below.

This was a research and review task. The audit did not modify the skill or its existing references. Existing and concurrent edits were preserved. The only repository artifact created by this audit is this report.

## Scope and method

The review covered all 32 tracked files: 29 Markdown documents, the SVG artwork, LICENSE, and .gitignore. Three independent review streams examined business/compliance, localization/calendar, and language/supporting research. The coordinator reconciled their findings, checked source scope, reviewed cross-file instructions, and checked packaging and links.

The baseline was commit `be61538d15e5631aedf875a3f1dc5f045b803883` plus the uncommitted working tree. An immutable copy was saved in `/tmp/saudi-context-content-audit-20261023-j5fu2xlg/snapshot/`. Its `manifest.json` SHA-256 is `e706d746f60c449c2c4f20bd947fcf5e101e5e5e8a4ae9232368ac90fd4bd5d6`. Later edits were compared with that snapshot. File/line references below refer to the inspected source text; later changes can move them.

Primary Arabic legal texts, regulator documentation, published standards, upstream code, and original research were preferred. A reachable page was not treated as proof that it supports a claim. A source access failure was not treated as proof that a claim is false. Product choices were distinguished from requirements.

High priority means the instruction can produce a materially wrong legal conclusion, entitlement, identity record, or integration payload. Medium priority means a factual, scope, precision, or instruction conflict needs correction in the affected workflow. These are content-review priorities, not vulnerability scores.

## High-priority findings

### F01. The expat-contract default reverses the 2025 amendment

Location: [operations.md:33](../../skills/saudi-context/references/business/operations.md).

The text says an omitted contract term follows the Iqama term and identifies this as the 2025 amendment. Current Labor Law Article 37 instead uses one year from the employee's actual commencement, with renewal for the same period if work continues. The old provision referred to the work-permit period. Using the current instruction would produce wrong contract-expiry and renewal logic.

Correction: state the current one-year rule and keep the pre-amendment text clearly historical. Evidence: [HRSD's current Article 37](https://www.hrsd.gov.sa/en/توظيف-غير-السعوديين).

### F02. Mandatory health coverage for Saudi private-sector employees is presented as customary

Location: [operations.md:42](../../skills/saudi-context/references/business/operations.md).

The text says insurance is mandatory for expats and that employers commonly cover Saudi staff too. The applicable health-insurance rules also cover Saudi private-sector employees and specified family members. A budget or onboarding checklist following this distinction could omit required coverage.

Correction: identify the covered employee and dependant categories, with the employer's obligations and applicable exceptions. Evidence: [CHI Implementing Regulation, Chapter 2, Article 2](https://chi.gov.sa/Rules/Pages/Chapter2.aspx) and the [Insurance Authority FAQ](https://www.ia.gov.sa/en/help-and-supports/faqs).

### F03. EOSB wage basis is left to an unsupported contractual choice

Location: [operations.md:37](../../skills/saudi-context/references/business/operations.md), particularly the following wage-basis bullet.

The text frames basic wage versus actual wage with allowances as disputed and tells the reader to define it in the contract. Articles 84 and 86 establish the wage basis and a narrower agreement concerning variable commissions and similar components. They do not provide a general choice to replace the statutory basis with basic salary alone. Also qualify the assertion that every termination pays the award in full; Article 80 contains specified exceptions.

Correction: describe the statutory basis and the limited exclusions, rather than suggesting an arbitrary contractual substitute. Evidence: [HRSD employment provisions](https://www.hrsd.gov.sa/علاقات-العمل) and [HRSD's EOSB explanation](https://www.hrsd.gov.sa/en/knowledge-centre/articles/317).

### F04. Sensitive data is incorrectly limited to consent as its only lawful basis

Location: [data-protection.md:8](../../skills/saudi-context/references/compliance/data-protection.md).

The phrase "explicit consent only" excludes lawful processing under other PDPL provisions. Article 6 provides consent exceptions. Its exclusion for sensitive data concerns legitimate interest, rather than every other basis. SDAIA's guidance describes explicit consent when consent is the basis being used.

Correction: assess the lawful basis per processing purpose. Require explicit consent where consent applies, and preserve the sensitive-data restriction on legitimate interest. Evidence: [PDPL Articles 5–6](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL) and [SDAIA controller guidance](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPLCP/).

### F05. Transfer exemptions appear to bypass required safeguards

Location: [data-protection.md:51](../../skills/saudi-context/references/compliance/data-protection.md), including the three-route list.

The list presents adequacy, safeguards, and narrow exemptions as separate alternatives. Current Transfer Regulation Article 4 retains specified safeguards for its exemption cases. Limited transfers, central group processing, and a service benefiting the individual do not independently authorize transfers without the safeguards specified for each case.

Correction: describe exactly which requirements are exempted and which safeguards remain mandatory. Preserve each case's sensitive-data restrictions and risk-assessment requirements. Evidence: [current Arabic Transfer Regulation, Articles 4 and 7](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/RegulationonPersonalDataTransferOutsidetheKingdom).

### F06. Identity-image handling omits the gate on copying official documents

Locations: [data-protection.md:63](../../skills/saudi-context/references/compliance/data-protection.md) and [identity.md:44](../../skills/saudi-context/references/localization/fields/identity.md).

The recent correction distinguishing ordinary photos from identifying biometric processing is useful. A separate requirement remains absent: PDPL Article 28 and Implementing Regulation Article 31 restrict photographing or copying identifying official documents to the specified authority-request or legal-requirement cases. Consent, masking, and secure storage alone do not establish permission to collect a copy.

Correction: put the collection gate before upload/retention guidance and explain destruction after the permitted purpose ends, subject to legal retention. Evidence: [PDPL](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL) and [Implementing Regulation, Article 31](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2).

### F07. The NPHIES patient list mixes in unrelated identifier schemes

Location: [lists.md:130](../../skills/saudi-context/references/localization/fields/lists.md), repeated as an official list in [sector-records.md:28](../../skills/saudi-context/references/localization/fields/sector-records.md).

The official patient ValueSet contains seven concepts: `NI`, `PRC`, `PPN`, `VP`, `BN`, `DP`, and `MR`. The skill appends eleven tax/business schemes, including `TIN`, `CRN`, `SAG`, and `OTH`, under the same patient heading. These are not members of that ValueSet. A required binding can reject messages that follow the expanded table.

Correction: separate patient and ZATCA/business lists, preserve code-system URIs, and pin the implementation-guide version. Evidence: [NPHIES ValueSet 1.0.0](https://portal.nphies.sa/ig/ValueSet-patient-identifier-type.html) and [Coverage profile](https://portal.nphies.sa/ig/StructureDefinition-coverage.html).

### F08. Four-part bilingual legal names are mandated beyond their applicable schemas

Locations: [identity.md:11](../../skills/saudi-context/references/localization/fields/identity.md) and [forms-and-fields.md:43](../../skills/saudi-context/references/localization/forms-and-fields.md).

The skill requires four parts in each script for every identity-grade record, while also serving visitors and residents with foreign documents. Those documents need not contain a father's name, grandfather's name, or official Arabic name. ICAO includes passports with a primary identifier and no secondary identifier, including mononyms.

Correction: require four-part bilingual names only where the named issuer/API requires them. Preserve other documents' actual name structure and distinguish a user-confirmed transliteration from an official name. Evidence: [ICAO Doc 9303 Part 4, section 4.2.3.1(f)](https://www.icao.int/sites/default/files/publications/DocSeries/9303_p4_cons_en.pdf).

### F09. The copyright section relies on the replaced law

Location: [poetry.md:86](../../skills/saudi-context/references/language/poetry.md), including the penalties and Article 15 reference. The old conclusions also appear in [the research report](arabic-ai-slop-and-poetry.md) and [poetry research notes](../notes/arabic-ai-slop-and-poetry/poetry.md).

Royal Decree M/169 was published in February 2026 and is in force by this audit date. Articles 59 and 61 replace the M/41 law after the stated commencement period. The current law addresses quotation in Article 27 and sets different penalties in Articles 47–48, including up to one year and SAR 1 million for the specified violations. Life plus 50 years remains correct under Article 22.

Correction: replace the legal authority, penalty figures, and quotation references. Permission for advertising can remain a cautious editorial default, with current exceptions assessed on their terms. Preserve old research as historical evidence with a supersession note. Evidence: [current gazetted Copyright Law](https://www.uqn.gov.sa/details?p=28845).

## Medium-priority findings

### F10. The universal halala/two-decimal model loses valid unit-price precision

Locations: [business-and-money.md:10](../../skills/saudi-context/references/localization/fields/business-and-money.md), its amount-input rule at line 50, [forms-and-fields.md:52](../../skills/saudi-context/references/localization/forms-and-fields.md), and [tax-einvoicing.md:14](../../skills/saudi-context/references/compliance/tax-einvoicing.md).

ZATCA XML v1.2 distinguishes unit-price amounts from rounded line/document amounts. Section 7.3 permits more than two decimals for unit prices; its example includes `10000.1234`. A blanket integer-halala storage rule cannot preserve that value.

Correction: use the required precision for each monetary type, with explicit rounding at the specified boundaries. Integer halalas remain suitable for amounts whose contract genuinely has two decimal places. Evidence: [ZATCA XML Implementation Standard v1.2, section 7.3 and decimal rules](https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf).

### F11. Weekend payroll rules collapse Friday and Saturday

Locations: [operations.md:99](../../skills/saudi-context/references/business/operations.md), its default at line 10, and [marketing.md:72](../../skills/saudi-context/references/business/marketing.md).

The checklist still moves every weekend payday to Thursday. The government salary schedule moves Friday to the preceding Thursday and Saturday to the following Sunday. June 2026 is an explicit example. The softer "common practice" wording elsewhere does not fix the unconditional checklist.

Correction: state the government rule accurately and keep private-sector contractual/WPS dates as a separate decision. Evidence: [MoF 2026 salary schedule](https://www.mof.gov.sa/mediacenter/Payroll/Pages/2026.aspx).

### F12. E-invoicing instructions omit seller applicability

Locations: [tax-einvoicing.md:9](../../skills/saudi-context/references/compliance/tax-einvoicing.md) and the store checklist in [sales-ecommerce.md:100](../../skills/saudi-context/references/business/sales-ecommerce.md).

The broad checklist requires a Fatoora invoice without first resolving the seller's VAT and residency status. The e-invoicing rules apply to the specified resident taxable persons and parties invoicing on their behalf; nonresident taxable persons are excluded. The skill explicitly serves freelancers and cross-border sellers too.

Correction: add the applicability gate before the invoice requirements. Evidence: [ZATCA Detailed Guideline, section 3.1](https://zatca.gov.sa/en/E-Invoicing/Introduction/Guidelines/Documents/E-Invoicing_Detailed__Guideline.pdf).

### F13. The Zakat rate omits its year-length basis

Location: [tax-einvoicing.md:62](../../skills/saudi-context/references/compliance/tax-einvoicing.md), read with the Gregorian fiscal-year default.

An unqualified 2.5% rate is insufficient for Gregorian-period calculations. Current ZATCA guidance applies an actual-day adjustment; its 365-day example gives 2.5777%.

Correction: identify 2.5% with its Hijri-year basis and direct calculations to the applicable period rule. Evidence: [ZATCA General Guideline, example 19](https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Zakat%20General%20Guideline.pdf) and [current Article 15 FAQ material](https://zatca.gov.sa/en/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx).

### F14. The foreign-bidder checklist loses RHQ exceptions

Locations: [sales-ecommerce.md:13](../../skills/saudi-context/references/business/sales-ecommerce.md), its eligibility checklist at line 108, and its final check at line 136.

These require Saudi presence/RHQ categorically, while operations correctly notes exceptions. Etimad documents an active process through which government entities request RHQ exceptions before or during a tender. Platform access, tender participation, and contract-award eligibility are separate questions.

Correction: require an assessment of the applicable entity, service, tender, current rule, and approved exception. Evidence: [Etimad's November 2025 RHQ exception manual](https://portal.etimad.sa/getattachment/e00fb2ec-bb7a-4c6e-9be0-4bb4e2c2c24d/usermanual0712usermanual0712.pdf?disposition=attachment). The detailed current Decision 461 text was not retrieved; this finding does not assert old exception thresholds as current.

### F15. The MISA registration correction has not propagated to sales

Location: [sales-ecommerce.md:79](../../skills/saudi-context/references/business/sales-ecommerce.md), compared with the corrected operations reference.

The general requirement is still called a MISA licence in sales. Current investment guidance uses registration, with activity-specific approvals retained where applicable.

Correction: use the same scoped terminology throughout the skill. Evidence: [MISA's updated Investment Law guidance](https://misa.gov.sa/activities/laws-regulations-copy/). The decree number M/19 is not itself an error when paired with the correct date.

### F16. A draft supports an absolute current cloud-hosting claim

Location: [data-protection.md:92](../../skills/saudi-context/references/compliance/data-protection.md).

The cited Cloud First PDF is marked February 2019 DRAFT. It also describes conditional decisions and approved internal-hosting exceptions. It does not establish the current unconditional rule asserted in the table.

Correction: obtain the current issued authority and preserve its scope and exceptions, or label this claim unverified. An in-Kingdom product default may remain conservative without being presented as a proven universal legal obligation. Evidence: [the cited MCIT draft](https://www.mcit.gov.sa/sites/default/files/ksa_cloud_first_policy_en.pdf).

### F17. The authority map still assigns insurance to SAMA

Location: [sources.md:48](../../skills/saudi-context/references/core/sources.md).

The Insurance Authority is the current insurance regulator. Its FAQ identifies its licensing/supervision role and the transfer of health-insurance mandates. Existing SAMA/CHI instruments can remain relevant without making those bodies the current regulator for every insurance question.

Correction: give insurance its own authority entry and route related source checks accordingly. Evidence: [Insurance Authority FAQ](https://www.ia.gov.sa/en/help-and-supports/faqs).

### F18. VIN checksum geography is incorrect

Locations: [sector-records.md:24](../../skills/saudi-context/references/localization/fields/sector-records.md) and [forms-and-fields.md:65](../../skills/saudi-context/references/localization/forms-and-fields.md).

The checksum is described as mandatory in North America only. EU Regulation 2021/535 also requires it for the applicable vehicle categories and dates.

Correction: scope strictness by market, vehicle category, and applicable type/registration date. Permissive handling of imported or legacy vehicles can remain a product choice. Evidence: [EU regulation, Annex II Part 2 section 2.4 and Article 4](https://eur-lex.europa.eu/eli/reg_impl/2021/535/2025-01-01/eng).

### F19. Converter bounds are treated as portable

Locations: [calendar-time.md:45](../../skills/saudi-context/references/core/calendar-time.md), its delivery checklist, and [forms-and-fields.md:53](../../skills/saudi-context/references/localization/forms-and-fields.md).

ICU's 1300–1600 AH table is correctly described. The recommended Python alternative `hijridate` supports 1343-01-01 through 1500-12-30 AH. The general acceptance checklist can therefore admit dates a recommended backend cannot convert.

Correction: pin and share the chosen converter's actual bounds between frontend and backend. Evidence: [ICU source](https://raw.githubusercontent.com/unicode-org/icu/main/icu4c/source/i18n/islamcal.cpp) and [HijriDate API](https://hijridate.readthedocs.io/en/stable/api.html).

### F20. Gregorian storage is conflated with legal-period arithmetic

Location: [calendar-time.md:11](../../skills/saudi-context/references/core/calendar-time.md).

The statement about Gregorian business dates includes contracts and minimizes Hijri to display/religious use. Civil Transactions Law Article 2 uses Hijri for periods and deadlines under that law. Canonical Gregorian storage can coexist with a different governing calculation calendar.

Correction: preserve the contract or statutory calendar when computing periods; distinguish it from storage and display. Evidence: [Civil Transactions Law, Article 2](https://www.uqn.gov.sa/details?p=23125).

### F21. SCFHS guidance both omits and accepts the same field

Location: [sector-records.md:32](../../skills/saudi-context/references/localization/fields/sector-records.md), compared with its checklist at line 46 and the general free-text rule.

One rule removes the practitioner-number field because no public format was found. Another accepts it as a trimmed string. A missing public regex does not decide whether the workflow needs the identifier.

Correction: collect it when operationally necessary, preserve its issuer, and avoid invented validation. This is an internal instruction conflict.

### F22. Qafiyah's Nabati coverage is denied incorrectly

Location: [poetry.md:71](../../skills/saudi-context/references/language/poetry.md).

The text excludes Nabati. The live first-party taxonomy returned a `nabati` type with 10,932 poems and 576 poets during the audit, and the domain documentation explicitly includes that type. These counts are a dated observation, not permanent catalog guarantees.

Correction: include Nabati discovery while preserving attribution, edition, and copyright checks. Evidence: [live taxonomy](https://api.qafiyah.com/v1/poem-types) and [project domain documentation](https://github.com/raaqimorg/qafiyah/blob/main/docs/domain.md).

### F23. Meter-classification accuracy is used as scansion assurance

Location: [poetry.md:63](../../skills/saudi-context/references/language/poetry.md), with the generation claim in its defaults and supporting research.

Ashaar's approximately 95% figure measures meter classification on a test corpus. It is not an end-to-end rate for detecting broken generated verse. Its 64.4% generation result also uses a classification-based majority vote, rather than proof that every verse scans.

Correction: name the evaluated task and dataset, and keep human metrical review as a separate requirement. Evidence: [Ashaar paper, sections 4.1 and 7.3, Tables 2 and 7](https://arxiv.org/html/2307.06218v1).

### F24. Poetry-tool prerequisites and nonexistence claims are too absolute

Locations: [poetry.md:21](../../skills/saudi-context/references/language/poetry.md) and line 67.

Ashaar supports automatic diacritization and analysis of unvocalized input, contradicting the statement that both tools require supplied tashkeel. A developer-operated Nabati scanner also exists. Its limited self-reported evaluation does not establish reliability, but it disproves the universal nonexistence claim.

Correction: state the actual prerequisites of each tool and the absence of independently established Nabati reliability. Evidence: [Ashaar repository](https://github.com/ARBML/Ashaar) and the [Nabati scanner's developer page](https://elyoxe.com/en/tools/heritage/nabati-meter/).

### F25. Meter and fixed rhyme are imposed on unmetered poetry

Locations: [poetry.md:8](../../skills/saudi-context/references/language/poetry.md), its drafting instructions, and final checklist.

The reference recognizes prose poetry but reserves poem terminology for scanned verse and requires meter/rhyme throughout. An explicit prose-poem request cannot satisfy those checks.

Correction: branch quality checks by the requested form. Apply scansion to metered verse and separate checks to prose poetry. Evidence: the reference's own definition and [MoC-hosted prose-poetry criticism](https://engage.moc.gov.sa/saudi-criticism-lab/articles-and-studies/article/?item_id=262).

### F26. The mandatory uniqueness pass can remove required text

Location: [arabic-slop.md:123](../../skills/saudi-context/references/language/arabic-slop.md), invoked on every Arabic deliverable by [SKILL.md](../../skills/saudi-context/SKILL.md).

Deleting every sentence that could fit a competitor also targets standard UI text, invoice disclosures, safety wording, legal clauses, and exact quotations. Those texts can legitimately be shared across organizations. This conflicts with other references that require standard labels and faithful quotations.

Correction: apply the uniqueness heuristic to differentiating marketing claims. Exempt functional, required, factual, safety, and quoted text. This is an instruction-scope finding.

### F27. An Arabic repair introduces a different meaning

Location: [arabic-slop.md:26](../../skills/saudi-context/references/language/arabic-slop.md); the alternative also appears in [the research report:15](arabic-ai-slop-and-poetry.md).

The proposed replacement `يتحدّث التطبيق تلقائيًا` is ambiguous and unsuitable as the MSA repair for automatic updating: the vocalized verb ordinarily means speaking. The supplied alternative `يُحدَّث التطبيق تلقائيًا` preserves the intended meaning.

Correction: retain the unambiguous updating form. Evidence: [Cairo Arabic Academy, root حدث](https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدث). Some informal technology prose uses the other form loosely; this finding does not claim that such usage never occurs.

### F28. Payment-failure copy asserts an unconfirmed financial outcome

Location: [copywriting.md:73](../../skills/saudi-context/references/language/copywriting.md).

The generic example says no money was charged. A timeout, pending payment, or unknown outcome does not establish that fact. The sales reference correctly distinguishes payment states, but the copy example supplies no condition.

Correction: reserve this text for a confirmed outcome that supports it; provide separate pending/unknown wording. This is a cross-file behavior conflict, not a claim that a particular PSP made a charge.

### F29. Practitioner observations become unsupported population conclusions

Locations: [arabic-slop.md:5](../../skills/saudi-context/references/language/arabic-slop.md), its evidence labels, and [marketing.md:60](../../skills/saudi-context/references/business/marketing.md).

Statements about what Saudi readers rarely object to, what causes most failures, and regional personality traits exceed the evidence supplied. An agency account, critic's essay, or small model benchmark does not measure national reader preferences. A criticism essay hosted by MoC is also distinct from a ministry language standard.

Correction: name these as practitioner observations or product hypotheses, narrow their scope, and avoid regional psychographic defaults without research. Preserve the distinction between model evaluation and audience research. Evidence reviewed includes the original [31-prompt dialect benchmark](https://arxiv.org/abs/2608.29990v1), [MoC-hosted translation criticism](https://engage.moc.gov.sa/saudi-criticism-lab/library-page/article-44/), and the skill's own evidence ledger.

## Additional coverage and editorial gaps

- The company-setup flow should ask about the micro/small-company audit exemption rather than giving startups only the general auditor baseline. This is missing decision support, not proof that "companies generally need an auditor" is false. See [Companies Law](https://mc.gov.sa/ar/do/com-2022.pdf) and [MoC exemption guidance](https://mc.gov.sa/ar/mediacenter/News/Pages/29-01-23-01.aspx).
- The discount checklist's "every sale" wording is ambiguous between an ordinary transaction and a price-reduction campaign. Restrict it to the applicable discount/promotion regime. See [MoC discount rules](https://mc.gov.sa/en/mediacenter/News/Pages/26-09-22-01.aspx).
- The installment example in copywriting implies savings without establishing a discount or cost reduction. Describe payment timing unless a financial saving is substantiated.
- Fixed three-benefit page formulas conflict with the instruction to let the facts determine the count. Present templates as optional examples.
- The poetry reference appears to list `معلقة 45` and `المعلقة` as separate programs. Its new "check whether" note is appropriate until the editions are reconciled against [the official competition page](https://engage.moc.gov.sa/mq/).
- Poetry claims that general chat models are unmeasured need a narrower scope. Current research includes [instruction-guided poetry evaluation](https://arxiv.org/pdf/2604.27766), although that does not supply a directly comparable independent rate of metrical breakage.
- The root checklist should make language and pricing checks conditional on the deliverable and buyer type. For example, a wholly English internal task does not require an Arabic slop pass, and VAT-inclusive consumer-display rules do not describe every financial field.

## Corrections to the earlier review

- Withdraw the gender/nationality finding. [forms-and-fields.md:29](../../skills/saudi-context/references/localization/forms-and-fields.md) explicitly defines "Derived" as computing the other language from one stored value. Enums fit that definition. The text does not instruct agents to infer gender or nationality from a person's name.
- The ordinary-photo/biometric distinction and the SVG link were corrected before this audit's snapshot. They are not outstanding findings. The separate identity-copying restriction remains F06.
- MISA registration is corrected in operations; the remaining propagation issue is F15.
- The date-of-birth calendar default is now described as a changeable guess. Its documentary basis remains unverified, but it is no longer reported as a mandatory derived calendar rule.
- The YAML front matter now begins the file and passes the basic validator. The former leading HTML comment is not a current packaging defect.
- A proposed blanket objection to the nine-character passport limit was not validated. ICAO's TD3 passport rules specify nine; longer continuation examples found for other document types do not establish a TD3 error. Visual-number punctuation versus MRZ normalization remains an issuer-format clarification.

## Important claims checked and supported

| Content | Result and evidence |
|---|---|
| MOI identifier structure | SAMA supports ten digits, the listed holder categories, and a verification digit whose official formula is supplied by NIC. Community Luhn correctly remains de facto. [SAMA Appendix C](https://rulebook.sama.gov.sa/en/appendix-c-0) |
| Riyal encoding | Unicode 17 includes U+20C1 SAUDI RIYAL SIGN. [Unicode data](https://www.unicode.org/Public/17.0.0/ucd/UnicodeData.txt) |
| Prayer calculation | Adhan JS documents Fajr 18.5 degrees, Isha 90 minutes, and the manual Ramadan adjustment. [Upstream methods](https://raw.githubusercontent.com/batoulapps/adhan-js/master/METHODS.md) |
| National Address | SPL supports four-letter/four-digit short addresses, four-digit building/secondary numbers, and five-digit postcodes. [SPL](https://splonline.com.sa/en/national-address-1/) |
| Civil majority | The cited Civil Transactions Law uses 18 Hijri years. [Gazette](https://www.uqn.gov.sa/details?p=23125) |
| PDPL response/breach clocks | The stated conditional 30-day response and additional 30-day extension, and 72-hour authority notification, are broadly supported. These clocks do not resolve the separate basis/transfer issues above. [Implementing Regulation](https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2) |
| VAT thresholds | Primary ZATCA material supports SAR 375,000 mandatory and SAR 187,500 voluntary thresholds. The old "no official text fetched" evidence gap can be closed. [Registration service](https://zatca.gov.sa/en/eServices/Pages/eServices-002.aspx) |
| E-invoicing foundations | Arabic invoice content, electronic generation, phases, and the simplified-reporting/standard-clearance distinction are broadly supported within their proper scope. [ZATCA Detailed Guideline](https://zatca.gov.sa/en/E-Invoicing/Introduction/Guidelines/Documents/E-Invoicing_Detailed__Guideline.pdf) |
| Wave 25 | The cited official release supports the July 2026 announcement, stated revenue threshold/reference years, and February 2027 integration date. [Official release](https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx) |
| Cloud-region timing | Current first-party announcements support Microsoft November 2026 and AWS December 2026. These dates were not treated as speculative errors. [Microsoft](https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/), [AWS](https://www.aboutamazon.com/news/aws/aws-cloud-region-saudi-arabia) |
| EWC venue change | A current organizer operational update supports Paris despite older Riyadh pages. Old cached pages were not used to refute it. [Organizer update](https://resources.esportsworldcup.com/en/competitive-ops/articles/article) |
| Qafiyah licensing/tools | Its current project documentation supports MIT code, the CC0 catalog statement, and the listed read-only MCP tools. Catalog licensing does not by itself clear every underlying poem's rights; the reference already calls for copyright checks. [Repository](https://github.com/raaqimorg/qafiyah) |

## Source access and verification limits

The source inventory contained 328 distinct URLs. A read-only GET probe, requesting at most the initial 65,536 bytes, returned 200 or 206 for 268. The other 60 results were: 19 HTTP 403, ten 404, two 307 redirect failures, one each of 401/405/429/503/202, and 24 transport/TLS failures. These are access results, not 268 verified claims or 60 broken sources. In particular, a GET 405 on an MCP POST endpoint does not establish a broken server. A GitHub 404 can indicate a private repository.

Unresolved items that prevent universal current-source qualification:

- Current NCMH operating hours conflict between [one official directory](https://ncmh.org.sa/public/storage/NcmhVersions/book/files/17561958754816.pdf) and [another official publication](https://ncmh.org.sa/public/storage/NcmhVersions/book/files/17561967816296.pdf). The number is corroborated; the current hours require direct service confirmation. The existing release-verification label should remain.
- The full current RHQ Decision 461 was not successfully retrieved. The operational exception process is confirmed. Exact thresholds from the older Decision 377 were excluded from the findings.
- No current issued Cloud First instrument establishing the absolute table rule was obtained.
- SAMA's artwork/guidelines fetch had TLS/time-out failures. The bundled SVG parsed as XML, but byte identity with the current upstream artwork was not established.
- A relevant [GSO plate standard exists](https://www.gso.org.sa/store/standards/GSO%3A490410/GSO%20289%3A1994?lang=en), but its full text is paid. The official Saudi letter mapping was not newly qualified from it. No validated mapping/order error was found in the existing photograph-based research.
- The CST numbering-plan page was reachable, but every detailed regex was not independently requalified from the underlying current plan PDF.
- Regional dialect preferences and cultural defaults still need appropriately scoped native/practitioner review. No human audience study or independent poetry-tool benchmark was performed.

Several source links returned 404 during the probe, including the MoF leadership example and two poetry references. They need replacement or a dated archival pointer. The installation repository also returned 404 unauthenticated, which does not distinguish unavailable from private. The installation command was not executed.

## File coverage

| Files | Review result |
|---|---|
| SKILL.md, README.md | Routing, front matter, defaults, maintenance, installation wording, and cross-reference scope reviewed. Current front matter is valid. |
| references/core/sources.md | Source hierarchy and labels are useful; insurance authority mapping needs F17. |
| references/core/calendar-time.md | Calendar/library/period arithmetic reviewed; F19–F20 and the NCMH/source limits above apply. |
| references/compliance/data-protection.md | Current legal texts checked for the consequential processing/transfer/copying rules; F04–F06 and F16. |
| references/compliance/tax-einvoicing.md | Scope, formats, rates, precision, phases, wave evidence, and taxes reviewed; F10, F12–F13. |
| references/business/operations.md | Setup, employment, payroll, insurance, benefits, and company requirements reviewed; F01–F03, F11 and coverage gaps. |
| references/business/sales-ecommerce.md | Invoice scope, registration/RHQ, payment states, and checklists reviewed; F12, F14–F15. |
| references/business/marketing.md | Statistics/source scope, seasonality, payroll, claims, and regulatory routing reviewed; F11, F29 and evidence limits. |
| references/business/business-culture.md | Modern-context defaults, etiquette/source classes, symbols, and consistency with marketing reviewed. Broad cultural claims remain defaults requiring scope. |
| references/localization/arabic-ui.md | Bidi, digits, typography, currency encoding/artwork, and links reviewed. Current SVG link resolves; upstream artwork comparison remains unverified. |
| references/localization/forms-and-fields.md | Storage/derivation/validation contracts and cross-file rules reviewed; F08, F10, F18–F19. Earlier derived-field finding withdrawn. |
| references/localization/license-plates.md | Mapping, script order, storage/type rules, and research evidence reviewed. No confirmed new mapping defect; official-source limits retained. |
| references/localization/fields/identity.md | MOI structures, checksum evidence, name schema, photos, and document distinctions reviewed; F06, F08. |
| references/localization/fields/contact-and-address.md | Normalization, contacts, addresses, and emergency information reviewed; address shapes supported; source/hour limits retained. |
| references/localization/fields/business-and-money.md | Identifier, IBAN, bank-map evidence, and monetary contracts reviewed; F10. Secondary/inferred bank and UNN facts retain their labels. |
| references/localization/fields/lists.md | Option-list semantics and patient versus business schemes reviewed; F07. |
| references/localization/fields/sector-records.md | Sector identifiers, VIN, health, and unknown-format behavior reviewed; F07, F18, F21. |
| references/language/dialects.md | Registers, regional exclusions, titles, and concurrent wording changes reviewed. No further primary-source-validated regional correction is asserted. |
| references/language/communication-defaults.md | Channel/register, service, transactional versus marketing, and copy defaults reviewed. |
| references/language/copywriting.md | Templates, claims, financial/error examples, and register/seasonal consistency reviewed; F28 and editorial gaps. |
| references/language/arabic-slop.md | Individual examples, mandatory pass, evidence attribution, and supporting research reviewed; F26–F27, F29. |
| references/language/poetry.md | Forms, metrics, tools, catalog, copyright, and attribution reviewed; F09, F22–F25. |
| research/sources-and-research.md | Claim labels, disagreement record, source tables, and admitted limits reviewed against the active references. |
| research/reports/arabic-ai-slop-and-poetry.md | Conclusions, metrics, usage examples, and old copyright references reviewed for propagation of active-reference defects. |
| Four research/notes/arabic-ai-slop-and-poetry files | Source/claim scope, translationese, dialect evaluation, marketing, verse tools, and historical copyright reasoning reviewed. Historical notes need supersession markers where conclusions changed. |
| references/assets/saudi-riyal-symbol.svg, LICENSE, .gitignore | SVG XML parsed; licence carve-out and tracked artifact set inspected. Upstream artwork identity remains unverified. |

## Checks performed and remediation order

The current manifest passed `python /home/cx89/.codex/skills/.system/skill-creator/scripts/quick_validate.py .`. All actual local Markdown link targets resolved. The SVG parsed as XML. No installation, live government integration, model behavior evaluation, or rendered/device UI test was performed; this repository supplies instructions rather than a runnable product. A passing manifest check establishes packaging only. The [official OpenAI skill documentation](https://developers.openai.com/api/docs/guides/tools-skills) supports the manifest/resources structure.

Correct F01–F09 before using the affected guidance. Then repair financial precision/scope, statutory calendar arithmetic, and identifier contracts. Propagate each correction to routing/checklists and mark outdated research conclusions as superseded. Finally narrow tool metrics, editorial absolutes, and population claims. Preserve the useful distinction between verified requirements, reversible product defaults, and unresolved evidence.
