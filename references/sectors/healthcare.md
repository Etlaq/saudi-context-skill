# Sector: Healthcare (KSA)

Clinics, hospitals, telehealth and health apps for Saudi users: who regulates, who provides, which licence. Patient services (Sehhaty, Seha sick leave, 937, Seha Virtual Hospital): `../core/government-services.md` and `../core/everyday-life.md`. Employee health insurance: `../business/operations.md`; the insurance regulator: `../core/sources.md`. Health ads and wellness-app claims: `../business/marketing.md`. Health record fields and the sick-leave code: `../localization/fields/sector-records.md`. Hosting and personal data: `../compliance/data-protection.md`.

How current is this: the split between MOH as regulator and Health Holding's clusters as provider, and the rule that a private facility needs an MOH licence, are stable. Licensing annexes, the telecare mechanism, SFDA guidance versions and which hospitals have moved into clusters change; re-check them for each deliverable. The rules below were checked against official pages on 24 Oct 2026.

## Defaults

- **Name the body before designing.** MOH licenses health facilities and telecare. SFDA regulates medical devices, including software that is a medical device (SaMD). The Insurance Authority regulates health insurance. One product can touch all three.
- **No private health institution opens without an MOH licence** («لا يجوز افتتاح مؤسسة صحية خاصة»). A CR or a software registration does not replace it. Institution licences run five years and are renewable (verify on the current law and annexes).
- Practitioner registration and classification by the Saudi Commission for Health Specialties (SCFHS, الهيئة السعودية للتخصصات الصحية) are separate from the facility licence. Check both.
- **An app launch is not authorisation to practise medicine.** Telehealth runs through a licensed Saudi health institution with licensed practitioners (MOH telecare annex 30).
- Classify a health app by its intended use before writing copy (SFDA MDS-G027). Copy that promises diagnosis, treatment or monitoring of a specific patient can make it a medical device.
- Don't call MOH the operator of every public hospital. MOH regulates and supervises; Health Holding's 20 clusters provide care. Say which one you mean.

## Decision guide

| Product | Body and route | Ask |
|---|---|---|
| Private clinic, hospital or other health facility | MOH institution licence under the private health institutions law, plus the current activity-specific MOH annex | Which annex covers the activity? Are the practitioners licensed? |
| Telehealth or virtual clinic | MOH telecare annex 30; applications go through Seha | Which licensed Saudi institution delivers the care? Own or contracted practitioners? |
| Booking, scheduling or delivery-only app | Outside the telecare clinical-centre annex; whether another MOH registration applies is unverified | Does any clinician give care through the app? |
| Software that diagnoses, treats or monitors patients | SFDA: may be SaMD, needing the applicable medical-device marketing authorisation (MDMA) pathway | What medical purpose does the manufacturer state? Is off-label medical use known? |
| General wellness or health-education app | Not automatically a medical device; Arabic and English labelling stating the non-medical purpose | Do the claims or known uses go beyond wellness? |
| Health insurance product | Insurance Authority (`../core/sources.md`) | Is the product insurance, or a discount or membership scheme? |
| Selling to public hospitals | The buyer may be a Health Holding cluster rather than MOH (inferred); tender route in `../business/sales-ecommerce.md` | Has the target hospital moved into a cluster? |

**Ask the user when** the clinical model is unclear (which licensed institution, which practitioners) or the app's intended use is undecided. Both change the licence, the copy and the launch plan.

## Core knowledge

### MOH and Health Holding
- The health transformation separates MOH's regulation and supervision from the provision of care. State-owned Health Holding (الصحة القابضة) runs 20 geographic health clusters (تجمعات صحية) that deliver integrated prevention and treatment.
- The 20-cluster map does not show that a given hospital's legal transfer is complete. Check each cluster's transfer date separately (unverified per hospital).

### Facility and practitioner licensing
- The private health institutions law and its regulations are published by MOH as a consolidated PDF dated 2019. That is the publication date of the PDF, not the law's commencement.
- Apply the activity-specific MOH licensing annex for the facility type, not a generic business or software registration.
- Practitioner licensing and SCFHS classification are a separate step from facility approval. Current SCFHS steps and fees were not checked in this review (unverified).

### Telehealth (MOH annex 30)
- Annex 30, «مركز الرعاية عن بعد والطب الاتصالي» (version 4), treats a telecare centre as an activity within a hospital, medical complex or other facility, or as a standalone centre. Care comes from the centre's own practitioners, from practitioners at other licensed private institutions in the Kingdom (with their employer's approval), or from another licensed institution under a documented contract. Every practitioner needs a valid SCFHS registration and classification. Applications go through the Seha platform (منصة صحة).
- Product rules from the annex: the patient's prior consent; the price and payment method shown before the service, with the right to refuse; consultations only through the centre's approved apps; the record kept in the patient's file and the conversation (text, voice, video) stored; e-prescribing only where no physical examination is needed; compliance with the Saudi Health Information Exchange Policies.
- Appointment-booking and delivery apps for health facilities are outside this annex («خارج نطاق مراكز الرعاية عن بعد»). Clinical duties stay with the institution and its practitioners whatever the app does.
- The annex's original commencement date was not established (the PDF was created in July 2022); quote the current version, not a start date.
- Seha Virtual Hospital is MOH's own clinical network, not a template for a consumer video-call app (`../core/everyday-life.md`).

### Digital health products (SFDA)
- SFDA Guidance on Digital Health Products, MDS-G027, version 1.0 of 11 Aug 2025, rests on the Medical Devices Law (M/54, 6/7/1442H). Classification "depends on its intended use", as the manufacturer states it.
- Software for patient-specific diagnosis, treatment or monitoring can be SaMD and need the MDMA pathway.
- General education, communication and general wellness software is not automatically a medical device. Wellness is not a safe harbour: if the manufacturer knows of medical use, SFDA classification assessment applies, and identified off-label medical use must be reported.
- A genuine wellness product carries Arabic and English labelling that states its non-medical purpose.

### Common mistakes
- Treating a CR, an app-store listing or a cloud contract as a health licence.
- Launching a "telemedicine app" with no licensed institution behind the consultations.
- Calling a symptom checker or remote-monitoring feature "wellness" to avoid SFDA.
- Writing "MOH hospital" for a cluster facility, or assuming every public hospital has already moved into a cluster.
- Showing 937 as an emergency number; it is MOH's advice and complaints line (`../localization/fields/contact-and-address.md`).
- Quoting 2019 as the private health institutions law's start date.

### Not covered here
Pharmacy and laboratory annex detail, health-data hosting and NPHIES integration rules, health-ad pre-approval steps and SCFHS classification steps were not verified in this review. Mark them unverified and check the authority (MOH, SFDA, Insurance Authority) before relying on them. Health and fitness ad claims: `../business/marketing.md`.

## Check before delivering

- [ ] The regulator (MOH, SFDA, Insurance Authority) is named for each part of the product.
- [ ] Any clinical service names the licensed Saudi institution and SCFHS-classified practitioners behind it; telecare flows show consent and price before the consultation.
- [ ] The facility licence and practitioner licences are treated as separate checks.
- [ ] The app's intended use is written down and matches its copy; patient-specific diagnosis, treatment or monitoring is routed to SFDA.
- [ ] Wellness products carry Arabic and English non-medical-purpose labelling.
- [ ] MOH (regulator) and the cluster (provider) are not confused in copy or sales plans.
- [ ] Licence terms and annex references carry verify and a check date.

## Sources

Verify on moh.gov.sa (licensing annexes, telecare), sfda.gov.sa (digital health guidance) and health.sa (clusters). Annex 30 and MDS-G027 were re-read on 25 Oct 2026; the other links were checked on 24 Oct 2026.

- MOH corporatisation: https://www.moh.gov.sa/ministry/vro/corporatization/pages/default.aspx ; Health Holding clusters (company site): https://www.health.sa/ar/clusters
- MOH private health institutions law and regulations (PDF, 2019): https://www.moh.gov.sa/Documents/2019-09-30-002.pdf ; licensing annexes: https://www.moh.gov.sa/eservices/licences/pages/regulations-annexes.aspx
- MOH annex 30, telecare: https://www.moh.gov.sa/eServices/Licences/Documents/30.pdf
- SFDA Guidance on Digital Health Products, MDS-G027 (Aug 2025): https://www.sfda.gov.sa/sites/default/files/2025-08/MDS-G027.pdf
- Unverified: per-hospital cluster transfer dates, the telecare annex's commencement date, SCFHS classification steps, health-data hosting rules.
