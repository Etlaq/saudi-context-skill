# Government services for individuals

Individual service routes and eligibility. Entity names and domains: `references/core/government-directory.md`. Employer-side HR and Iqama work: `references/business/operations.md`. Document checks, POAs and deeds: `references/business/official-documents.md`. Dated 24 Oct 2026.

Service routes are stable. Check fees, eligibility, documents, app features and programme status live each time.

## Defaults

- Name the platform for current fees, eligibility and steps. Give an outline; its screens are the authority.
- Never quote fees, fines, discounts or processing times from memory. Write "shown on [platform] before payment". If the user needs a number, it gets **verify** and a date.
- Ask the person's status: Saudi citizen, resident with an Iqama («مقيم»), visitor, or GCC national.
- Assume a login through Nafath (النفاذ الوطني) or an Absher digital identity, and a mobile number registered in Absher. Absher's exit and re-entry card requires an Absher digital identity without separate Nafath approval. Don't claim every service legally requires Nafath. Residents also need a valid Iqama for most transactions (Absher service cards).
- Social support is for Saudis, with written nationality exceptions (Social support below). Job-search allowance and Sakani are Saudi-only. Don't offer any of them to an ordinary resident or visitor.
- Default to self-service; offices handle exceptions. Use published contacts and office requirements, with no "199" unified line (`references/core/government-directory.md`).
- Links, screenshots and walkthroughs are not integrations. For Absher, Nafath or Nusuk claims, follow `SKILL.md` default 7.

## Decision guide

Y = yes; Sponsor = head of family or employer acts for them; N = no. Cells are **inferred** unless stated otherwise below. Check platform eligibility.

| Service | Citizen | Resident | Visitor | GCC national |
|---|---|---|---|---|
| Absher Individuals | Y | Y (own account) | **unverified** | **unverified** |
| Iqama issue and renewal | N | Sponsor (employer or head of family) | N | N |
| Exit and re-entry, final exit | N | Y for dependants via sponsor; workers per `references/business/operations.md` | N | N |
| Family visit visa (inviting relatives) | Y | Y, with a work Iqama (not a dependant one) | N | **unverified** |
| Driving licence, vehicle registration | Y | Y | Drive on a recognised foreign or international licence for up to one year from entry or until it expires (Traffic Law art. 42, **unverified**) | **unverified** |
| Saher fines, Najm | Y | Y | Y if driving | Y if driving |
| Sehhaty | Y | Y | **unverified** | **unverified** |
| Citizen's Account, social security | Y (means-tested) | Only listed exceptions (non-Saudi wife, widow or divorcee with Saudi children, mobility-card holders) | N | N |
| Job-search allowance, Sakani | Y (eligibility rules apply) | N | N | N |
| Balady complaints | Y | Y | **unverified** | **unverified** |
| Tawakkalna | Y (Nafath) | Y (Nafath) | Y (passport + OTP) | Y (passport + OTP) |
| my.gov.sa | Y | Y | **unverified** | **unverified** |
| Tourist eVisa | N | N (not needed) | Y; expats living in another GCC state have a GCC-resident route (`references/sectors/tourism-hospitality.md`) | Not needed (**general knowledge**) |

Common routes:
- "Renew my wife's Iqama" or "exit re-entry for my son": Absher Individuals, done by the head of family (Absher below).
- "Renew my own Iqama" as a worker: the employer, through Muqeem or Absher Business (`references/business/operations.md`).
- "Bring my parents on a visit": family visit visa (below).
- "I got a Saher fine", "car registration expired", "small accident": Traffic (below).
- "Sick-leave note for work": Sehhaty and Seha (below).
- "Rent contract": Ejar (`references/sectors/real-estate.md`). "Power of attorney" or "court case": Najiz (`references/business/official-documents.md`, `references/compliance/legal-system.md`).

## Core knowledge

**verify** fees, eligibility, documents and steps on the named platform. Weaker claims carry separate labels.

### Login and identity

- Nafath (النفاذ الوطني): national single sign-on, confirmed for Tawakkalna and MoHU's Rawdah permit; most other individual platforms also use it (**general knowledge**). Its official site is www.iam.gov.sa, whose contact page names Nafath and its support line 8001221111 (`references/core/government-directory.md`); nafath.sa is not documented as official (no official page endorses it; outside DNS lookups failed on 13 Nov 2026, **unverified**), so link iam.gov.sa. The user approves a login by matching a number in the Nafath app. Route Nafath login problems to Nafath or Absher (**inferred**).
- Tawakkalna (توكلنا), SDAIA, ta.sdaia.gov.sa: the national all-in-one app. Its site lists documents and personal cards for citizens, residents and visitors. Citizens and residents use Nafath; first registration sends a code to their Absher mobile. Visitors and GCC nationals register with passport number, mobile, date of birth and nationality, then an SMS code and a password of at least 8 characters. Legal equivalence of Tawakkalna or Absher digital ID to the card is **unverified** (`references/business/official-documents.md`).
- my.gov.sa (المنصة الوطنية الموحدة), DGA: the unified national platform; Tawakkalna links to it. It lists government services, guides and provider links (**inferred**). Send users there to find a service, then complete it on the provider's platform.

### Absher Individuals (أبشر أفراد), MOI

Absher's service card confirms exit/re-entry and final-exit paths and conditions (**verify**). Other Absher details remain **unverified** unless separately sourced. Exit and re-entry fees are confirmed in the gazette (**verify** before quoting).

- For citizens and residents with an ID- or Iqama-linked Absher account and registered mobile. Heads of family manage dependants («التابعين») from their own Individuals account, not the employer's business account.
- Iqama issue and renewal: a worker's Iqama is the employer's job (Muqeem or Absher Business; `references/business/operations.md`). Resident heads of family renew dependants' Iqamas in Absher after SADAD payment of Iqama and dependant fees. The dependants fee was last set officially at SAR 400 a month per dependant from July 2020 (MOF Fiscal Balance Program); no later change was found or ruled out (**unverified** for 2026). Valid health insurance is a precondition (**inferred** from the employer mandate in `references/business/operations.md`).
- Exit and re-entry visa («تأشيرة خروج وعودة»): path «خدمات أفراد الأسرة > خدمات > التأشيرات», pick the person, the type and the duration, pay, issue. Domestic workers go through Labour Services in the same account. Conditions: the person is inside the Kingdom, holds a valid Iqama, has a passport valid at least 90 days, has paid fees and traffic fines, and has biometrics from age 15. Fees (Cabinet Decision 359, Umm al-Qura, 30 Dec 2022; **verify**): single («مفردة») SAR 200 for one trip of up to two months plus SAR 100 per extra month; multiple («متعددة») SAR 500 for three months plus SAR 200 per extra month. The extra-month charge doubles when the resident is outside the Kingdom, and the visa can't run past the Iqama. A multiple visa is priced by duration, not per crossing. Worker visas: `references/business/operations.md`.
- Final exit («خروج نهائي»): for dependants, by the head of family in Absher; for domestic workers, by the employer under Labour Services. Conditions: inside the Kingdom, valid Iqama, passport valid at least 60 days, fines paid, no vehicle registered in the person's name. Private-sector workers: `references/business/operations.md`.
- Family visit visa («تأشيرة زيارة عائلية»): requested on MOFA's visa platform, not Absher (الرئيسية > أفراد > مواطن أو مقيم > طلب زيارة عائلية). MOFA covers first-degree relatives (parents, spouse, children). Resident inviters need a work Iqama, not a dependant one. No salary floor or profession list is stated. The issued visa sets entry type and stay. No universal rule was found; don't promise "one year" or "90 days". Jawazat's last dated statement (Oct 2023) allowed a single-entry visit to be extended in Absher or Muqeem up to seven days before expiry, with insurance and payment, to 180 days in total (**verify** for the current visa and nationality).
- Passports: Saudi passport issue and renewal for citizens and their family members through Absher, with delivery by post where offered. Residents' passports belong to their own embassy; Absher only updates the passport details linked to the Iqama.
- Iqama transfer to another employer: `references/business/operations.md` (Qiwa, Labour Reform Initiative). Not an Absher Individuals service for the worker.

Don't promise: issuance "on the same day", a visa for a relative the rules don't cover, or that a dependant can stay after the head of family's Iqama ends.

### Traffic (المرور), MOI

Most traffic services sit in Absher.

- Driving licence («رخصة قيادة»): issue and renewal through Absher, after a medical check and fee payment; new drivers go through a licensed driving school. Foreign licence conversion («استبدال رخصة أجنبية») depends on Traffic recognising the licence, rather than nationality: Traffic Law art. 37 exempts holders of a valid recognised foreign or international licence from the driving test, and a visitor may drive on one for up to a year from entry or until it expires, whichever is first (art. 42). No official country list was found. Don't publish a nationality whitelist. Book through Absher's Traffic appointments. (Articles as reported, not read on laws.boe.gov.sa: **unverified**.)
- Vehicle registration («رخصة سير», usually called «استمارة»): renewal and ownership transfer through Absher. Preconditions usually include valid motor insurance, a passed periodic inspection and paid fines (**inferred**).
- Periodic technical inspection («الفحص الفني الدوري»): per the provider's own page (mvpi.com.sa), inspect private cars three years after first licensing, public-transport vehicles after two, then yearly. Book an appointment first. The owner, first-degree relative, sponsored person or authorised driver brings the car, owner's ID and registration (or Traffic printout, or import customs card). Fees depend on vehicle and first test or re-test. Missing inspection is a traffic violation fined SAR 150–300, not a monthly fee (**secondary-only**, 2021 press citing Traffic). Other licensed inspection providers may exist; check the Traffic Department's list (**unverified**).
- Saher (ساهر): the automated system that records ordinary traffic violations. View them with photos in Absher; pay through the bank's SADAD bill payment, never through a link sent by message (SADAD: `references/business/operations.md`, Finance basics). Object in Absher (My Services > Traffic > Objection to Traffic Violations) within 30 days of the violation being recorded; a decided objection can't be refiled (Absher guide, **unverified**). Since 18 Apr 2024 eligible violations get 25% off when paid within the first 45 days, and a 90-day payment extension keeps the discount only for its first 30 days (MOI art. 75 FAQ, version 3 dated 7 Jul 2024; **verify**). The separate 50% discount on accumulated fines ended on 19 Apr 2025 (SPA). Penalty amounts: don't quote.
- Minor accidents: Najm («نجم», najm.sa; app «نجم», publisher Najm for Insurance Services) records accidents and assigns fault shares for insurance. There is no "no-fault" category. Object to Traffic or Najm fault shares through Absher. Najm needs at least one insured party, no injuries and a location in its coverage (**secondary-only**, Traffic as reported by Ajel, 2022). Injury, death, no insurance or a place outside coverage goes to Traffic or emergency numbers (`references/localization/fields/contact-and-address.md`). Najm may assess remotely; don't promise an officer will attend.

Don't promise: that a fine will be waived or reduced beyond the published scheme, a test date, or that a particular country's licence converts without a test.

### Health

- Insurance: private-sector employers must insure Saudi and non-Saudi employees and their covered family (`references/business/operations.md`). Visitors buy visitor insurance with the visa. The Insurance Authority's FAQ gives the visitor policy as emergency cover up to SAR 100,000, including emergency pregnancy and delivery up to SAR 5,000 and emergency dental up to SAR 500 (**verify**). Saudi citizens are treated in government facilities; coverage and access rules beyond that are **unverified**.
- Sehhaty (صحتي), sehhaty.sa (not www): per its site, users view vital signs, track dispensed medicines, and view and share sick leaves. Booking appointments at government primary-care centres is widely used but not on that page (**unverified**). Log in with Nafath.
- Sick-leave notes («إجازة مرضية»): issued electronically through Seha (seha.sa, منصة الخدمات الصحية); the employer checks them by the service code (format: `references/localization/fields/sector-records.md`). A paper note with no Seha record should be treated as unchecked (**inferred**).
- 937: MOH's health line for advice and complaints. Number and hours: `references/localization/fields/contact-and-address.md`. Emergencies are 997 or 911, never 937.

Don't promise: a clinic slot, free treatment for a resident, or that an insurer must pay a claim.

### Social support (Saudis, with listed exceptions)

Support is means-tested and mostly for Saudis. The Social Security Law (art. 10, **verify**) exempts from the nationality condition a non-Saudi wife of a Saudi, a non-Saudi widow or divorcee with Saudi children, the children of a Saudi widow or divorcee by a non-Saudi husband, and disabled people, orphans and widows with orphans who hold mobility cards («بطاقات تنقل»). Check these cases against platform criteria before confirming or denying eligibility.

- Citizen's Account («حساب المواطن»), portal.ca.gov.sa: means-tested support for low- and limited-income households, not a payment to every citizen. Eligibility depends on household income, size and financial capacity, with nationality exceptions like those above (**secondary-only** in detail). Payments normally land on the 10th of each Gregorian month, moved to Thursday the 9th when the 10th is a Friday and to Sunday the 11th when it is a Saturday (**secondary-only**, the programme as quoted by Ajel, Jul 2026).
- Developed social security («الضمان الاجتماعي المطوّر»): HRSD, on «منصة الدعم والحماية الاجتماعية» at sbis.hrsd.gov.sa, login through Nafath; registration opened 20 Nov 2021. Conditions include permanent residence in the Kingdom, income below the calculated minimum, wealth limits and set health, education or rehabilitation duties. Per HRSD (Oct 2026), the application lists everyone living in the home, linked to a verified National Address, with proof of housing: an Ejar-documented lease, a title deed or a government housing certificate. Eligibility results come out on the 27th of each Gregorian month and the pension is paid on the 1st. Amounts: **verify** on the platform.
- Job-search allowance («إعانة البحث عن عمل»), HRDF, hrdf.org.sa: for Saudis aged 20–40, permanently resident, able and seriously looking for work, not employed, studying, training, running a business or drawing a pension, and under the income and wealth limits. It targets new entrants within two years of finishing study or training and people out of work for over two years. Fifteen monthly payments (HRDF page, Oct 2026; **verify**): SAR 2,000 for four months, SAR 1,500 for four, SAR 1,000 for four, SAR 750 for three. Earlier Hafiz («حافز») payments can count toward the 15-payment ceiling, so treat Hafiz as the predecessor, not a current entitlement. Payment depends on keeping up check-ins, training and job search. Separately, GOSI's SANED («ساند») is unemployment insurance for contributing Saudi workers (**general knowledge**).
- Sakani («سكني»): owned by `references/sectors/real-estate.md`; send users to sakani.sa.

Don't promise: eligibility, a payment amount, or that a resident married to a Saudi qualifies without checking the exception.

### Municipal services: Balady (بلدي), MOMAH

- balady.gov.sa lists services for individuals, businesses and government: building permits (issue, demolition, restoration, fencing of empty plots), commercial licences, and request tracking. Business licences: `references/business/operations.md`.
- Complaints («بلاغات»): through the Balady app, which offers filing and tracking. MOMAH publishes two numbers with different jobs: 940 for municipal reports and 199040 for Balady support (MOMAH FAQ, Oct 2026). 199040 did not replace 940, and neither is a general "199" line.
- Building permits need a deed and an engineering office's drawings in most cases (**unverified**); the user should start from the service card on Balady.

### Housing, courts and leases

- Ejar for tenants: `references/sectors/real-estate.md`.
- Najiz for individuals (POAs, marriage contracts, deeds, cases): `references/business/official-documents.md` and `references/compliance/legal-system.md`.

### Visitors and long-stay residence

- Tourist eVisa and Umrah through Nusuk: `references/sectors/tourism-hospitality.md` (fees, eligible countries, Hajj restrictions).
- Premium Residency («الإقامة المميزة»), Premium Residency Center, pr.gov.sa: a residence route not tied to an employer. Seven products are confirmed in the Center's Implementing Regulations arts. 3 and 6, published by NCAR (**verify**): Limited Duration («محددة المدة», SAR 100,000 a year) and Unlimited Duration («غير محددة المدة», SAR 800,000), plus five launched on 10 Jan 2024 (Special Talent, Gifted, Investor, Entrepreneur, Real Estate Owner) with a SAR 4,000 product fee each. Conditions differ by product; read them on pr.gov.sa. A qualifying investment is not a fee, and payment is not approval. The Insurance Authority lists a dedicated Premium Residency insurance product. Issuance figures: `references/business/cultural-differences.md`.

## Check before delivering

- [ ] Services fit the person's stated status, including Saudi-only programmes and written nationality exceptions.
- [ ] Fees, fines, discounts and processing times carry **verify**, a date and a platform pointer.
- [ ] Worker Iqama, exit and transfer questions go to `references/business/operations.md`, not Absher Individuals.
- [ ] Login (Nafath or Absher digital identity) and, for residents, a valid Iqama are stated as prerequisites where the service card says so.
- [ ] Unverified details keep their label; help numbers come from `references/localization/fields/contact-and-address.md` (no "199" line, no invented office or call centre).

Common mistakes AI agents make here:
- Inventing or misreading fees ("SAR 200 per crossing on a multiple exit re-entry visa") or promising times ("issued within 24 hours").
- Offering Citizen's Account, Sakani or Saudi passport services to a resident outside the exceptions; telling a worker to renew their own Iqama in Absher (the employer does it).
- Assuming a visitor has Nafath (Tawakkalna registers visitors by passport and an SMS code), or that a resident can use a service while their Iqama is expired.
- Misidentifying Najm as police, its cases as "no-fault", or 937 as emergency dispatch.

Example. User: "My Iqama is fine but my wife's expires next month and we travel in two weeks. What do I do?" Answer shape: she is your dependant, so renew her Iqama in Absher Individuals from your account (fees shown before SADAD payment, **verify**), confirm her health insurance is active, then issue her exit and re-entry visa in Absher. Don't give a fee or say it will be done by a date.

## Sources

Citations: `references/citations/core/government-services.md`. Open only to verify or cite a claim.
