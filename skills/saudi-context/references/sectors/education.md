# Sector: Education (KSA)

Licensing for private schools, e-learning, edtech, testing, university admission, and parent/student workflows (Noor, expat eligibility, fee disputes, degree equivalency). School calendar, Madrasati and scholarships: `references/core/everyday-life.md`. Back-to-school campaigns: `references/business/marketing.md`. Qiyas/Tahsili fields: `references/localization/fields/sector-records.md`. Children's data: `references/compliance/data-protection.md`. Teacher Saudization: `references/business/hr-and-workforce.md`.

## Defaults

- MOE licenses private schools, runs unified university admission, manages student records via **Noor** (`noor.moe.gov.sa`), and handles foreign degree equivalency (`معادلة الشهادات`).
- The National eLearning Center (NeLC, المركز الوطني للتعليم الإلكتروني) licenses online courses and programmes; the Education and Training Evaluation Commission (ETEC, هيئة تقويم التعليم والتدريب) runs national tests.
- A private school's operating licence needs initial approval, a Civil Defense safety licence and, for a new school, an educational-building licence. A CR does not replace an MOE school licence or NeLC licence.
- Not every education app needs a programme licence. NeLC licenses online courses and programmes. Check each homework tracker, LMS or tutoring marketplace separately to see whether the licence applies (**unverified**).
- Keep admission cutoffs, weights and test fees configurable by university, programme and cycle, labelled with source and date.

## Decision guide

| Product / Situation | Body and route | Ask |
|---|---|---|
| Private national or international school | MOE operating licence on `business.sa` (منصة الأعمال): initial licence, Civil Defense safety licence, educational-building licence | Is initial licence in place? Is the building licensed for education? |
| Online course, bootcamp, e-training | NeLC eLearning Regulation: institutional licence, course/programme licence, FutureX integration (Art. 7) | Offered fully online in KSA? Institution or individual? |
| Individual instructor selling courses | Licensed course delivered through a NeLC-accredited provider (Art. 6) | Which accredited provider hosts it? |
| School LMS or homework software | No NeLC programme licence identified for software alone (**inferred**); school/MOE sets procurement and data terms | Who buys? Does the product deliver courses itself? |
| Test-prep for Qiyas or Tahsili | ETEC runs tests; online prep courses fall under NeLC (**inferred**) | Delivered as an online course? |
| University / technical-college admission | MOE National Unified Admission Platform (المنصة الوطنية للقبول الموحد) | Which cycle and institution rules apply? |
| Parent enrolling or transferring a child | MOE **Noor** system (`noor.moe.gov.sa`); check citizen/exempted vs general expat quota | Citizen, exempted category, or general Iqama holder? |
| Foreign degree recognition | MOE Certificate Equivalency portal (or Safeer for scholarship alumni) | Was study full-time on-campus (*Intizam*)? Attested? |

If a product combines courses and software or serves both public and private schools, check who buys it and which licensing rules apply in each case.

## Core knowledge

### Private schools (MOE)
- Apply for the MOE operating licence for private general-education facilities (الترخيص التشغيلي لمنشآت التعليم العام الأهلي) on `business.sa`. Prerequisites: initial licence, Civil Defense safety licence, and educational-building licence for new schools.
- The review could not confirm fee rules or international-school curriculum approvals from primary sources (**unverified**).

### Parent & student workflows (Noor, expats, fee disputes, equivalency)
- **Noor (`noor.moe.gov.sa`, HTTP 200 verified 27 Nov 2026):** MOE's central portal for student registration, school transfers, attendance and report cards across public, private and international schools.
- **Public-school eligibility for expats:** public schools prioritise Saudi citizens and exempted groups (children of Saudi mothers, GCC nationals, eligible government contractors/diplomats); general expat Iqama holders are reportedly subject to a ~15% seat cap and vacant-seat approval, so most attend private or international schools (**secondary-only**).
- **International-school fee disputes:** private/international schools require MOE approval for fee increases; parents can file complaints with the local MOE department (*Edara*) or MOE portal. Schools are reportedly barred from withholding transfer certificates or exam results mid-term over fee disputes, though re-enrolment can require cleared balances (**secondary-only**).
- **Foreign degree equivalency (`معادلة الشهادات`):** required for government jobs, regulated professions and postgraduate study. Apply via MOE's equivalency portal (or Safeer for scholarship graduates). Requires an MOE-recommended university/programme, attested certificates/transcripts (`references/business/official-documents.md`), and regular on-campus study (*Intizam*); pure distance/correspondence (*Intisab*) degrees are generally not recognised (**secondary-only**; `Equivalence.aspx` returned HTTP 404 on 27 Nov 2026).

### E-learning (NeLC)
- The eLearning Regulation applies to local and international governmental, private and nonprofit institutions engaged in e-learning/training in KSA (Art. 3).
- Institutions offering online courses/programmes must obtain licences (Art. 5). Individual instructors must deliver licensed courses via NeLC-accredited providers (Art. 6). Online providers must integrate with FutureX (Art. 7).
- Approved by NeLC Board decision 6/17/46 of 11/5/1446H (approval date; separate commencement date not verified; page updated 20 Sep 2026).

### Testing and admission
- ETEC runs standardised admission tests, including scientific Tahsili (biology, chemistry, physics, maths). Take fees, dates and scales from ETEC each cycle (**verify**).
- MOE's National Unified Admission Platform covers government universities and Saudi technical colleges. Each institution sets weighted/composite percentages; some add tests or interviews.
- Take school term dates (`references/core/everyday-life.md`) and admission windows from the current MOE announcement. Scholarships: `references/core/everyday-life.md`.

### Terms for copy and forms

| Arabic | Use for |
|---|---|
| تعليم عام أهلي، مدرسة أهلية | Private general education, private school (MOE) |
| ترخيص مبدئي / ترخيص تشغيلي | Initial licence / operating licence for a school |
| التعليم الإلكتروني، التدريب الإلكتروني | E-learning, e-training (NeLC scope) |
| اختبار التحصيل الدراسي / اختبار القدرات العامة | Tahsili achievement test / Qudurat aptitude test (ETEC) |
| القبول الموحد / النسبة الموزونة | Unified admission (MOE) / Weighted percentage |
| نظام نور / معادلة الشهادات | Noor student portal / Foreign degree equivalency (MOE) |

## Sources

[Sources for this guide](../citations/sectors/education.md)
