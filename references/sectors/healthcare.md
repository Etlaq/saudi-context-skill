# Sector: Healthcare (KSA)

Regulators, providers and licences for clinics, hospitals, telehealth and health apps. Patient services (Sehhaty, Seha sick leave, 937, Seha Virtual Hospital): `../core/government-services.md` and `../core/everyday-life.md`. Employee health insurance: `../business/operations.md`; the insurance regulator: `../core/sources.md`. Health ads and wellness-app claims: `../business/marketing.md`. Health record fields and the sick-leave code: `../localization/fields/sector-records.md`. Hosting and personal data: `../compliance/data-protection.md`.

Official pages checked 24 Oct 2026. Re-check licensing annexes, telecare rules, SFDA guidance versions and hospital transfers for each deliverable.

## Defaults

- MOH licenses health facilities and telecare. SFDA regulates medical devices, including software that is a medical device (SaMD). The Insurance Authority regulates health insurance. One product can touch all three.
- No private health institution opens without an MOH licence («لا يجوز افتتاح مؤسسة صحية خاصة»). A CR or a software registration does not replace it. Institution licences run five years and are renewable (verify on the current law and annexes).
- Check practitioner registration and classification by the Saudi Commission for Health Specialties (SCFHS, الهيئة السعودية للتخصصات الصحية) separately from the facility licence.
- Telehealth needs a licensed Saudi health institution with licensed practitioners (MOH telecare annex 30).
- Classify a health app by its intended use before writing copy (SFDA MDS-G027). Copy that promises diagnosis, treatment or monitoring of a specific patient can make it a medical device.
- MOH regulates and supervises; Health Holding's 20 clusters provide care. Name the right body.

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

Ask which licensed institution and practitioners provide care, and the app's intended use. These determine licensing, copy and launch.

## Core knowledge

### MOH and Health Holding
- State-owned Health Holding (الصحة القابضة) runs 20 geographic health clusters (تجمعات صحية) that deliver integrated prevention and treatment.
- Check each hospital's legal transfer separately; the 20-cluster map does not confirm completion (unverified per hospital).

### Facility and practitioner licensing
- MOH's consolidated private health institutions law and regulations PDF dates to 2019. This is its publication date, not the law's commencement.
- Apply the MOH licensing annex for the facility type.
- Current SCFHS steps and fees remain unverified.

### Telehealth (MOH annex 30)
- Annex 30, «مركز الرعاية عن بعد والطب الاتصالي» (version 4), allows telecare within a hospital, medical complex or other facility, or as a standalone centre. Care may come from the centre's practitioners, practitioners at other licensed private Saudi institutions with employer approval, or another licensed institution under a documented contract. Every practitioner needs a valid SCFHS registration and classification. Applications go through the Seha platform (منصة صحة).
- The annex requires prior patient consent, advance display of price and payment method, and the right to refuse. Use only the centre's approved apps. Keep the record in the patient's file and store the text, voice or video conversation. E-prescribe only when no physical exam is needed. Follow the Saudi Health Information Exchange Policies.
- Appointment-booking and delivery apps for health facilities are outside this annex («خارج نطاق مراكز الرعاية عن بعد»). Clinical duties stay with the institution and its practitioners whatever the app does.
- Commencement is unknown; the PDF was created in July 2022. Quote the current version.
- Seha Virtual Hospital is MOH's own clinical network, not a template for a consumer video-call app (`../core/everyday-life.md`).

### Digital health products (SFDA)
- SFDA Guidance on Digital Health Products, MDS-G027, version 1.0 of 11 Aug 2025, rests on the Medical Devices Law (M/54, 6/7/1442H). Classification "depends on its intended use", as the manufacturer states it.
- Software for patient-specific diagnosis, treatment or monitoring can be SaMD and need the MDMA pathway.
- General education, communication and wellness software is not automatically a medical device. If the manufacturer knows of medical use, SFDA classification assessment applies; report identified off-label medical use.
- A genuine wellness product carries Arabic and English labelling stating its non-medical purpose.

### Common mistakes
- Treating a CR, app-store listing or cloud contract as a health licence; calling symptom checkers or remote monitoring "wellness" to avoid SFDA. Use the licensing and classification rules above.
- Showing 937 as an emergency number. It is MOH's advice and complaints line (`../localization/fields/contact-and-address.md`).

### Not covered here
Pharmacy and laboratory annexes, health-data hosting, NPHIES integration, health-ad pre-approval and SCFHS classification steps remain unverified. Check MOH, SFDA or the Insurance Authority before relying on them. Health and fitness ad claims: `../business/marketing.md`.

## Check before delivering

- [ ] The regulator (MOH, SFDA, Insurance Authority) is named for each part of the product.
- [ ] Any clinical service names the licensed Saudi institution and SCFHS-classified practitioners behind it; telecare flows show consent and price before the consultation.
- [ ] Facility and practitioner licences are separate checks.
- [ ] The app's intended use is written down and matches its copy; patient-specific diagnosis, treatment or monitoring is routed to SFDA.
- [ ] Wellness products carry Arabic and English non-medical-purpose labelling; MOH (regulator) and the cluster (provider) are not confused in copy or sales plans.
- [ ] Licence terms and annex references carry verify and a check date.

## Sources

Verify on moh.gov.sa (licensing annexes, telecare), sfda.gov.sa (digital health guidance) and health.sa (clusters). Annex 30 and MDS-G027 were re-read on 25 Oct 2026; the other links were checked on 24 Oct 2026.

- MOH corporatisation: https://www.moh.gov.sa/ministry/vro/corporatization/pages/default.aspx ; Health Holding clusters (company site): https://www.health.sa/ar/clusters
- MOH private health institutions law and regulations (PDF, 2019): https://www.moh.gov.sa/Documents/2019-09-30-002.pdf ; licensing annexes: https://www.moh.gov.sa/eservices/licences/pages/regulations-annexes.aspx
- MOH annex 30, telecare: https://www.moh.gov.sa/eServices/Licences/Documents/30.pdf
- SFDA Guidance on Digital Health Products, MDS-G027 (Aug 2025): https://www.sfda.gov.sa/sites/default/files/2025-08/MDS-G027.pdf
- Unverified: per-hospital cluster transfer dates, the telecare annex's commencement date, SCFHS classification steps, health-data hosting rules.
