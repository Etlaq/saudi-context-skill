# Sector: Healthcare (KSA)

Regulators, providers and licences for clinics, hospitals, telehealth and health apps. Patient services (Sehhaty, Seha sick leave, 937, Seha Virtual Hospital): `references/core/social-support-and-residency.md` and `references/core/everyday-life.md`. Employee health insurance: `references/business/hr-and-workforce.md`; the insurance regulator: `references/core/sources.md`. Health ads and wellness-app claims: `references/business/marketing-channels-and-compliance.md`. Health record fields and the sick-leave code: `references/localization/fields/sector-records.md`. Hosting and personal data: `references/compliance/data-protection.md`.

## Defaults

- MOH licenses health facilities and telecare. SFDA regulates medical devices, including software that is a medical device (SaMD). The Insurance Authority regulates health insurance. All three regulators may cover the same product.
- No private health institution opens without an MOH licence («لا يجوز افتتاح مؤسسة صحية خاصة»). A CR, software registration, app-store listing or cloud contract does not replace it. Institution licences run five years and are renewable (**verify** on the current law and annexes, with a check date).
- Check practitioner registration and classification by the Saudi Commission for Health Specialties (SCFHS, الهيئة السعودية للتخصصات الصحية) separately from the facility licence.
- Telehealth needs a licensed Saudi health institution with licensed practitioners (MOH telecare annex 30).
- Classify a health app by its intended use before writing copy (SFDA MDS-G027). Copy that promises diagnosis, symptom checking, treatment or monitoring of a specific patient can make it a medical device.
- MOH regulates and supervises; Health Holding's 20 clusters provide care. Name the right body.
- 937 is MOH's advice and complaints line, not an emergency number (`references/localization/fields/contact-and-address.md`).

## Decision guide

| Product | Body and route | Ask |
|---|---|---|
| Private clinic, hospital or other health facility | MOH institution licence under the private health institutions law, plus the current activity-specific MOH annex | Which annex covers the activity? Are the practitioners licensed? |
| Telehealth or virtual clinic | MOH telecare annex 30; applications go through Seha | Which licensed Saudi institution delivers the care? Own or contracted practitioners? |
| Booking, scheduling or delivery-only app | Outside the telecare clinical-centre annex; whether another MOH registration applies is **unverified** | Does any clinician give care through the app? |
| Software that diagnoses, treats or monitors patients | SFDA: may be SaMD, needing the applicable medical-device marketing authorisation (MDMA) pathway | What medical purpose does the manufacturer state? Is off-label medical use known? |
| General wellness or health-education app | Not automatically a medical device; Arabic and English labelling stating the non-medical purpose | Do the claims or known uses go beyond wellness? |
| Health insurance product | Insurance Authority (`references/core/sources.md`) | Is the product insurance, or a discount or membership scheme? |
| Selling to public hospitals | The buyer may be a Health Holding cluster rather than MOH (**inferred**); tender route in `references/business/b2b-b2g-sales.md` | Has the target hospital moved into a cluster? |

Before choosing a licence, drafting copy or planning a launch, ask what the app does and which licensed institution and practitioners provide care.

## Core knowledge

### MOH and Health Holding
- State-owned Health Holding (الصحة القابضة) runs 20 geographic health clusters (تجمعات صحية) that deliver integrated prevention and treatment.
- Check each hospital’s legal transfer separately. The 20-cluster map does not confirm whether a particular hospital has transferred (**unverified** per hospital).

### Facility and practitioner licensing
- MOH's consolidated private health institutions law and regulations PDF dates to 2019. This is its publication date, not the law's commencement.
- Apply the MOH licensing annex for the facility type.
- Check SCFHS for the classification or registration route and its current profession-specific fees (**verify**).

### Telehealth (MOH annex 30)
- Annex 30, «مركز الرعاية عن بعد والطب الاتصالي» (version 4), allows telecare within a hospital, medical complex or other facility, or as a standalone centre. Care may come from the centre's practitioners, practitioners at other licensed private Saudi institutions with employer approval, or another licensed institution under a documented contract. Every practitioner needs a valid SCFHS registration and classification. Applications go through the Seha platform (منصة صحة).
- The annex requires prior patient consent, advance display of price and payment method, and the right to refuse. Use only the centre's approved apps. Keep the record in the patient's file and store the text, voice or video conversation. E-prescribe only when no physical exam is needed. Follow the Saudi Health Information Exchange Policies.
- Appointment-booking and delivery apps for health facilities are outside this annex («خارج نطاق مراكز الرعاية عن بعد»). Clinical duties stay with the institution and its practitioners whatever the app does.
- Commencement is unknown; the PDF was created in July 2022. Quote the current version.
- Seha Virtual Hospital is MOH's own clinical network, not a template for a consumer video-call app (`references/core/everyday-life.md`).

### Digital health products (SFDA)
- SFDA Guidance on Digital Health Products, MDS-G027, version 1.0 of 11 Aug 2025, rests on the Medical Devices Law (M/54, 6/7/1442H). Classification "depends on its intended use", as the manufacturer states it.
- Software for patient-specific diagnosis, symptom checking, treatment or monitoring can be SaMD and need the MDMA pathway.
- General education, communication and wellness software is not automatically a medical device. If the manufacturer knows of medical use, SFDA classification assessment applies; report identified off-label medical use.
- A genuine wellness product carries Arabic and English labelling stating its non-medical purpose.

### Unverified scope
Pharmacy and laboratory annexes, health-data hosting, NPHIES integration, health-ad pre-approval and SCFHS classification steps are **unverified** here; confirm them with MOH, SFDA or the Insurance Authority. Health and fitness ad claims: `references/business/marketing-channels-and-compliance.md`.

## Sources

[Sources for this guide](../citations/sectors/healthcare.md)
