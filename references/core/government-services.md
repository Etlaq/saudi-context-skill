# Government services for individuals

Everyday public services for citizens, residents and visitors: which platform, who can use it, the usual steps and what not to promise. Entity names and domains: `government-directory.md`. Employer-side HR and Iqama work: `../business/operations.md`. Document checks, POAs and deeds: `../business/official-documents.md`. Facts as of 24 Oct 2026.

How current is this: the map of which platform handles which service is fairly stable and changes over years. Fees, eligibility rules, document lists, app features and programme status change often, sometimes several times a year, and need a live check on the platform every time. Most platforms block traffic from outside the Kingdom, so much of the detail below could not be fetched and is labelled.

## Defaults

- Name the platform and send the user there for the current fee, eligibility and steps. Describe a procedure in outline only; the platform's own screens are the authority.
- **Never state a fee, fine amount, discount or processing time from memory.** Write "shown on [platform] before payment". If the user needs a number, it gets **verify** and a date.
- Ask who the person is before answering: Saudi citizen, resident with an Iqama («مقيم»), visitor, or GCC national. Most answers change with it.
- Assume a login through Nafath (النفاذ الوطني) and, for most services, a mobile number registered in Absher. Residents also need an active Iqama for most transactions (**inferred** from the login and service rules below).
- Keep citizen-only programmes labelled Saudi-only: Citizen's Account, developed social security, job-search allowance, Sakani. Don't suggest them to residents or visitors.
- Self-service is the default; offices handle exceptions. Don't invent an office visit or a call centre. **Do not state a "199" unified line** (`government-directory.md`).
- A platform link, screenshot or walkthrough is not an integration. Claims about Absher, Nafath or Nusuk follow `../../SKILL.md` default 7.

## Decision guide

Who can use what. Y = yes; Sponsor = done for them by the head of family or employer; N = no. All cells **inferred** from the sources below unless the service block says otherwise; check eligibility on the platform.

| Service | Citizen | Resident | Visitor | GCC national |
|---|---|---|---|---|
| Absher Individuals | Y | Y (own account) | unverified | unverified |
| Iqama issue and renewal | N | Sponsor (employer or head of family) | N | N |
| Exit and re-entry, final exit | N | Y for dependants via sponsor; workers per `../business/operations.md` | N | N |
| Family visit visa (inviting relatives) | Y | Y, if eligible | N | unverified |
| Driving licence, vehicle registration | Y | Y | Drive on a foreign or international licence for a limited period (unverified) | unverified |
| Saher fines, Najm | Y | Y | Y if driving | Y if driving |
| Sehhaty | Y | Y | unverified | unverified |
| Citizen's Account, social security, job-search allowance, Sakani | Y (eligibility rules apply) | N | N | N |
| Balady complaints | Y | Y | unverified | unverified |
| Tawakkalna | Y (Nafath) | Y (Nafath) | Y (passport + OTP) | Y (passport + OTP) |
| my.gov.sa | Y | Y | unverified | unverified |
| Tourist eVisa | N | N (not needed) | Y; expats living in another GCC state have a GCC-resident route (`../sectors/tourism-hospitality.md`) | Not needed (general knowledge) |

Common questions and where they go:
- "Renew my wife's Iqama" or "exit re-entry for my son": Absher Individuals, done by the head of family (Absher below).
- "Renew my own Iqama" as a worker: the employer, through Muqeem or Absher Business (`../business/operations.md`).
- "Bring my parents on a visit": family visit visa (below).
- "I got a Saher fine", "car registration expired", "small accident": Traffic (below).
- "Sick-leave note for work": Sehhaty and Seha (below).
- "Rent contract": Ejar (`../sectors/real-estate.md`). "Power of attorney" or "court case": Najiz (`../business/official-documents.md`, `../compliance/legal-system.md`).

## Core knowledge

All fees, eligibility rules, document lists and steps below: **verify** on the named platform. Labels inside a block mark claims weaker than that.

### Login and identity

- Nafath (النفاذ الوطني): the national single sign-on. Tawakkalna's site and MoHU's Rawdah permit confirm Nafath logins; most other individual platforms use it too (general knowledge). The web home at www.iam.gov.sa is **inferred** (`government-directory.md`). The user approves a login by matching a number in the Nafath app. Users with Nafath problems fix them through Nafath or Absher, not through the service they were trying to reach (**inferred**).
- Tawakkalna (توكلنا), SDAIA, ta.sdaia.gov.sa: the national all-in-one app. Its site says it holds the user's documents and personal cards and serves citizens, residents and visitors. Citizens and residents log in with Nafath; on first registration, a code goes to the mobile number registered in Absher. Visitors and GCC nationals register with passport number, mobile, date of birth and nationality, then an SMS code and a password of at least 8 characters (fetched 24 Oct 2026). Whether a digital ID in Tawakkalna or Absher is legally equal to the card is **unverified** (`../business/official-documents.md`).
- my.gov.sa (المنصة الوطنية الموحدة), DGA: the unified national platform; Tawakkalna links to it. It works as a directory of government services, guides and links to each provider's platform (**inferred**). Blocked from abroad (403); send users there to find a service, then complete it on the provider's platform.

### Absher Individuals (أبشر أفراد), MOI

absher.sa redirects to the portal; service pages could not be read from abroad. Everything in this block is general knowledge, **unverified** in detail.

- Who: citizens and residents with an Absher account tied to their ID or Iqama and a registered mobile. Heads of family manage dependants («التابعين») from their own account.
- Iqama issue and renewal: a worker's Iqama is the employer's job (Muqeem or Absher Business; `../business/operations.md`). A resident head of family renews dependants' Iqamas in Absher after paying the Iqama fee and the dependants fee by SADAD. Valid health insurance is a precondition (**inferred** from the employer mandate in `../business/operations.md`).
- Exit and re-entry visa («تأشيرة خروج وعودة»): single («مفردة») or multiple («متعددة»), issued for dependants by the head of family in Absher. Fee depends on type and duration and is shown before payment. Worker visas and who requests them: `../business/operations.md` (Labour Reform Initiative). Don't promise that an issued visa can be extended or cancelled without a fee, or after the holder has left.
- Final exit («خروج نهائي»): for dependants, by the head of family in Absher. Workers: `../business/operations.md`. Common blockers, each **unverified**: unpaid traffic fines, an expired Iqama, an open dependant file.
- Family visit visa («تأشيرة زيارة عائلية»): a citizen or eligible resident invites relatives. The request normally starts on MOFA's visa platform (`government-directory.md`), and the visitor's insurance and the visa itself follow. Extensions run through Absher. Which relatives, which professions qualify a resident, and the duration are **unverified**; check MOFA and Absher.
- Passports: Saudi passport issue and renewal for citizens and their family members through Absher, with delivery by post where offered. Residents' passports belong to their own embassy; Absher only updates the passport details linked to the Iqama.
- Iqama transfer to another employer: `../business/operations.md` (Qiwa, Labour Reform Initiative). Not an Absher Individuals service for the worker.

Don't promise: issuance "on the same day", a visa for a relative the rules don't cover, or that a dependant can stay after the head of family's Iqama ends.

### Traffic (المرور), MOI

Most traffic services sit in Absher; saher.gov.sa could not be reached from abroad. General knowledge unless a source is named; specifics **unverified**.

- Driving licence («رخصة قيادة»): issue and renewal through Absher, after a medical check and fee payment; new drivers go through a licensed driving school. Foreign licence conversion («استبدال رخصة أجنبية») is possible for holders from some countries, sometimes with a test. The country list and test rules are **unverified**; send users to Absher or the Traffic Department.
- Vehicle registration («رخصة سير», usually called «استمارة»): renewal and ownership transfer through Absher. Preconditions usually include valid motor insurance, a passed periodic inspection and paid fines (**inferred**).
- Periodic technical inspection («الفحص الفني الدوري»): per the provider's own page (mvpi.com.sa, fetched 24 Oct 2026), a new private car is first inspected three years after first licensing and then yearly; public-transport vehicles after two years and then yearly. Book an appointment first. The car is brought by the owner, a first-degree relative, a sponsored person or an authorised driver, with the owner's ID and the registration (or a Traffic printout, or the customs card for imports). Fees vary by vehicle type and by first test or re-test. Other licensed inspection providers may exist; check the Traffic Department's list (**unverified**).
- Saher (ساهر): the automated traffic-violation system. Fines appear in Absher and are paid through the bank's SADAD bill payment (SADAD: `../business/operations.md`, Finance basics; sadad.com redirects to SAMA's SADAD page). Discount periods, objection windows and penalty amounts are **unverified**; don't quote them.
- No-fault and minor accidents: Najm («نجم», najm.sa) records minor accidents for insurance claims, through its app or a field officer. Injury, a dispute or an uninsured party goes to the police (emergency numbers: `../localization/fields/contact-and-address.md`). Najm's process and the fault-share rules are **unverified** in detail.

Don't promise: that a fine will be waived or reduced, a test date, or that a foreign licence converts without a test.

### Health

- Insurance: private-sector employers must insure Saudi and non-Saudi employees and their covered family (`../business/operations.md`). Visitors buy visitor insurance with the visa. The Insurance Authority's FAQ gives the visitor policy as emergency cover up to SAR 100,000, including emergency pregnancy and delivery up to SAR 5,000 and emergency dental up to SAR 500 (**verify**). Saudi citizens are treated in government facilities; coverage and access rules beyond that are **unverified**.
- Sehhaty (صحتي), sehhaty.sa (the www host returned 404): per its site, users view vital signs, track dispensed medicines, and view and share sick leaves. Booking appointments at government primary-care centres is widely used but not on the fetched page (**unverified**). Log in with Nafath.
- Sick-leave notes («إجازة مرضية»): issued electronically through Seha (seha.sa, منصة الخدمات الصحية); the employer checks them by the service code (format: `../localization/fields/sector-records.md`). A paper note with no Seha record should be treated as unchecked (**inferred**).
- 937: MOH's health line for advice and complaints. Number and hours: `../localization/fields/contact-and-address.md`. Emergencies are 997 or 911, never 937.

Don't promise: a clinic slot, free treatment for a resident, or that an insurer must pay a claim.

### Social support (Saudi citizens only)

These programmes are for Saudi citizens. Check the platform's own criteria for any family-of-Saudi case rather than asserting or denying it.

- Citizen's Account («حساب المواطن»): monthly support to low- and middle-income Saudi households, by household size and income. ca.gov.sa could not be reached from abroad; amounts and thresholds **unverified**.
- Developed social security («الضمان الاجتماعي المطوّر»): HRSD, on «منصة الدعم والحماية الاجتماعية (الضمان الاجتماعي)» at sbis.hrsd.gov.sa (title fetched 24 Oct 2026). Criteria and amounts **unverified**.
- Job-search allowance: HRDF («صندوق تنمية الموارد البشرية – هدف») lists «إعانة البحث عن عمل» on hrdf.org.sa. "Hafiz" («حافز») is its earlier and still common name (general knowledge). Separately, GOSI's SANED («ساند») is unemployment insurance for contributing Saudi workers (general knowledge). Criteria **unverified**.
- Sakani («سكني»): owned by `../sectors/real-estate.md`; send users to sakani.sa.

Don't promise: eligibility, a payment amount or date, or that a resident married to a Saudi qualifies.

### Municipal services: Balady (بلدي), MOMAH

- balady.gov.sa lists services for individuals, businesses and government: building permits (issue, demolition, restoration, fencing of empty plots), commercial licences, and request tracking (fetched 24 Oct 2026). Business licences: `../business/operations.md`.
- Complaints («بلاغات»): through the Balady app, which offers filing and tracking. The same page shows 940 for municipal reports and 199040 next to it (both **verify**; neither is a general "199" line).
- Building permits need a deed and an engineering office's drawings in most cases (**unverified**); the user should start from the service card on Balady.

### Housing, courts and leases

- Ejar for tenants: `../sectors/real-estate.md`.
- Najiz for individuals (POAs, marriage contracts, deeds, cases): `../business/official-documents.md` and `../compliance/legal-system.md`.

### Visitors and long-stay residence

- Tourist eVisa and Umrah through Nusuk: `../sectors/tourism-hospitality.md` (fees, eligible countries, Hajj restrictions).
- Premium Residency («الإقامة المميزة»): a residence route not tied to an employer. Its site could not be reached from abroad, so the operating body, tiers, fees and conditions are all **unverified**. The Insurance Authority lists a dedicated Premium Residency insurance product. Issuance figures: `../business/cultural-differences.md`.

## Check before delivering

- [ ] The person's status is named (citizen, resident, visitor, GCC) and every service offered fits it.
- [ ] No fee, fine, discount or processing time appears without **verify**, a date and the platform to check.
- [ ] Saudi-only programmes say so; none is offered to a resident or visitor.
- [ ] Worker Iqama, exit and transfer questions go to `../business/operations.md`, not Absher Individuals.
- [ ] Nafath and, for residents, an active Iqama are stated as prerequisites where they apply.
- [ ] Unverified procedure details keep their label; no office visit or call centre was invented.
- [ ] Help numbers come from `../localization/fields/contact-and-address.md`; no "199" line.

Common mistakes AI agents make here:
- Inventing fees ("the exit re-entry costs SAR 200") or promising times ("issued within 24 hours").
- Mixing citizen and resident services: offering Citizen's Account or Sakani to a resident, or Saudi passport services to an expat.
- Telling a worker to renew their own Iqama in Absher, when the employer does it.
- Assuming a visitor has Nafath (Tawakkalna registers visitors by passport and an SMS code), or that a resident can use a service while their Iqama is expired.
- Treating Najm as the police or 937 as an emergency number.

Example. User: "My Iqama is fine but my wife's expires next month and we travel in two weeks. What do I do?" Answer shape: she is your dependant, so renew her Iqama in Absher Individuals from your account (fees shown before SADAD payment, **verify**), confirm her health insurance is active, then issue her exit and re-entry visa in Absher. Don't give a fee or say it will be done by a date.

## Sources

Re-check every fee and eligibility rule on the platform itself, from inside the Kingdom where possible. Fetch results below are from 24 Oct 2026, from abroad.

- Tawakkalna: https://ta.sdaia.gov.sa/ (registration paths, services) ; Sehhaty: https://sehhaty.sa/ ; Seha: https://www.seha.sa/ (JS app, no text) ; Balady: https://balady.gov.sa/ar ; MVPI periodic inspection: https://www.mvpi.com.sa/ar
- Insurance Authority FAQ (employer mandate, visitor cover, Premium Residency insurance): https://www.ia.gov.sa/en/help-and-supports/faqs
- HRSD social support platform: https://sbis.hrsd.gov.sa/ (title only) ; HRDF: https://www.hrdf.org.sa/
- Najm: https://najm.sa/en (title only) ; SADAD: https://www.sadad.com (redirects to sama.gov.sa) ; Absher: https://www.absher.sa (redirect only) ; MOI: https://www.moi.gov.sa
- Answered with a block (403): my.gov.sa, sakani.sa, visa.visitsaudi.com. Failed to connect from abroad: ca.gov.sa, sapr.gov.sa, saher.gov.sa, vsi.sa, hadaf.gov.sa, ksavisa.sa. These domains are not confirmed here.
- Unverified: Absher service steps and fees; family visit visa routing and eligibility; licence-conversion countries; Saher discounts and objections; how long visitors may drive; Citizen's Account, social security and job-search allowance criteria; Premium Residency tiers and fees.
