# Sector: Education (KSA)

Private schools, e-learning and edtech, testing and university admission for Saudi users: which body licenses what. School calendar, public and private school basics, Madrasati and scholarships: `../core/everyday-life.md`. Back-to-school timing in campaigns: `../business/marketing.md`. Qiyas, Tahsili and grade fields: `../localization/fields/sector-records.md`. Children's data and hosting: `../compliance/data-protection.md`. Saudization for teachers and staff: `../business/operations.md`.

How current is this: the bodies (MOE for schools and admission, NeLC for e-learning, ETEC for national tests) are stable. Licensing steps, the e-learning regulation's articles, admission cycles and test rules change; re-check them for each deliverable. The rules below were checked against official pages on 24–25 Oct 2026.

## Defaults

- **Name the body before designing.** MOE licenses private schools and runs unified university admission. The National eLearning Center (NeLC, المركز الوطني للتعليم الإلكتروني) licenses online courses and programmes. The Education and Training Evaluation Commission (ETEC, هيئة تقويم التعليم والتدريب) runs the national tests.
- **A private school's initial approval is not permission to open.** The operating licence also needs a Civil Defense safety licence and, for a new private school, an educational-building licence.
- An institution offering online courses or programmes in the Kingdom needs NeLC licensing and must integrate with FutureX, the national e-learning platform. Individuals deliver licensed courses through NeLC-accredited providers.
- Don't assume every education app needs a programme licence. NeLC's licence covers online courses and programmes; a homework tracker, school-management system or tutoring marketplace needs its scope checked (unverified case by case).
- **Never hard-code an admission cutoff or weighting formula.** Admission criteria vary by university and programme and by cycle.

## Decision guide

| Product | Body and route | Ask |
|---|---|---|
| Private national or international school | MOE operating licence through the business platform (منصة الأعمال): initial licence, Civil Defense safety licence, educational-building licence | Is the initial licence in place? Is the building licensed for education? |
| Online course, bootcamp or e-training provider | NeLC eLearning Regulation: institutional licence, course or programme licence, FutureX integration (Art. 7) | Are courses offered fully online in the Kingdom? Institution or individual? |
| Individual instructor selling courses | Licensed course delivered through a NeLC-accredited provider (Art. 6) | Which accredited provider hosts it? |
| School-management, LMS or homework software sold to schools | No NeLC programme licence identified for software alone (inferred); the buying school or MOE sets procurement and data terms | Who is the buyer? Does the product deliver courses itself? |
| Test-prep for Qiyas or Tahsili | ETEC runs the tests; prep providers offering online courses fall under NeLC (inferred) | Is prep delivered as an online course? |
| University or technical-college admission feature | MOE National Unified Admission Platform (المنصة الوطنية للقبول الموحد) | Which cycle and institution rules apply? |

**Ask the user when** the product mixes content delivery and software, or serves both public and private schools. Licensing and buyer differ.

## Core knowledge

### Private schools (MOE)
- The MOE operating licence for private general-education facilities (الترخيص التشغيلي لمنشآت التعليم العام الأهلي) is requested on the business platform. Prerequisites listed on the service page: an existing initial licence, a Civil Defense safety licence, and an educational-building licence when opening a private school.
- Fee rules, curriculum approvals for international schools and who may enrol where were not checked (unverified; `../core/everyday-life.md`).

### E-learning (NeLC)
- The eLearning Regulation applies to local and international governmental, private and nonprofit institutions engaged in e-learning and training in the Kingdom (Art. 3).
- Institutions offering online courses or programmes must obtain the required licences (Art. 5). Courses by individuals must be licensed and delivered through NeLC-accredited providers (Art. 6). Online providers must integrate technically with FutureX (Art. 7).
- Approved by NeLC Board decision 6/17/46 of 11/5/1446H. That is the approval date; a separate commencement date was not verified. The page was last updated 20 Sep 2026.

### Testing and admission
- ETEC administers the standardised tests used in higher-education admission, including the scientific Tahsili test (biology, chemistry, physics and mathematics). Test fees, dates and score scales: take them from ETEC each cycle (verify).
- MOE's National Unified Admission Platform covers government universities and Saudi technical colleges. Admission uses weighted or composite percentages set by each institution; some add aptitude or achievement tests or interviews. The platform's rollout date was not established.
- Don't send users to older regional admission portals or present one weighted-score formula as national.
- Scholarship programmes and where to apply: `../core/everyday-life.md` (Universities).

### Terms for copy and forms

| Arabic | Use for |
|---|---|
| تعليم عام أهلي، مدرسة أهلية | Private general education, private school (MOE's term) |
| ترخيص مبدئي / ترخيص تشغيلي | Initial licence / operating licence for a school |
| التعليم الإلكتروني، التدريب الإلكتروني | E-learning, e-training (NeLC scope) |
| اختبار التحصيل الدراسي | Tahsili achievement test (ETEC) |
| اختبار القدرات العامة | General aptitude test, Qudurat (**general knowledge** name; confirm on ETEC) |
| القبول الموحد | Unified admission (MOE platform) |
| النسبة الموزونة | Weighted percentage used in admission |

### Common mistakes
- Treating a CR or an MOE initial approval as a licence to open a school.
- Launching an online-course marketplace without NeLC licensing or FutureX integration.
- Selling individual instructors' courses directly instead of through an accredited provider.
- Showing a fixed "required score" for a university, or one formula for all universities.
- Assuming the school calendar from last year (`../core/everyday-life.md`).

## Check before delivering

- [ ] MOE, NeLC or ETEC is named for the part of the product it governs.
- [ ] School projects list all three licences (initial, Civil Defense, educational building) before an opening date.
- [ ] Online-course products show the NeLC licence route and the FutureX integration plan.
- [ ] No hard-coded admission cutoffs, weights or test fees; each is a setting with a source and date.
- [ ] Children's data handling follows `../compliance/data-protection.md`.
- [ ] Term dates and admission windows come from the current year's MOE announcement, labelled with their source.

## Sources

Verify on moe.gov.sa (licences, admission), nelc.gov.sa (regulation text) and etec.gov.sa (tests). MOE service pages and the NeLC regulation page were re-read on 25 Oct 2026; ETEC was checked on 24 Oct 2026.

- MOE, private-school operating licences: https://www.moe.gov.sa/ar/knowledgecenter/eservices/Pages/tarakhees.aspx
- MOE, unified admission: https://www.moe.gov.sa/ar/knowledgecenter/eservices/pages/unified-admission.aspx
- NeLC eLearning Regulation: https://nelc.gov.sa/en/regulations-and-standards/elearning-regulation ; official text (PDF): https://nelc.gov.sa/sites/default/files/nelc-block/button-icon/elearning-regulations_0.pdf
- ETEC, scientific Tahsili test: https://etec.gov.sa/ar/eservices-catalogue/individual/p-506bbdad-97c6-4331-99e6-a333b54f7c9a
- Unverified: NeLC commencement date, private-school fee rules, international-school curriculum approval, licensing scope for school software and tutoring marketplaces.
