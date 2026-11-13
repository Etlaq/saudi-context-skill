# Official documents

Check a Saudi document's status, pick the attestation route, plan translation, draft documents that will pass the official chain. UNN: Unified National Number. Facts as of 24 Oct 2026. Field formats: `references/localization/fields/identity.md`, `references/localization/fields/business-and-money.md`, `references/localization/fields/sector-records.md`. Entity names and domains: `references/core/government-directory.md`. Court language and contract law: `references/compliance/legal-system.md`.

## Defaults

- **Check a document against its issuer's live record, not the PDF.** Saudi records now live in registries: CRs no longer expire, POAs can be revoked online (فسخ), deeds move to the Real Estate Registry. Name the check (table below).
- Verify a QR code by its issuer's scheme. A CR certificate QR opens a lookup; a ZATCA invoice QR is TLV data in Base64, not a URL (`references/compliance/tax-einvoicing.md`). A QR code that encodes a URL should open a `.gov.sa` domain or a platform domain listed in the directory; a forged code can point anywhere (**inferred**).
- Treat a POA as valid only if it is active on Najiz at the time of use (**inferred**).
- A document headed for MOFA attestation carries the stamp and signature of the issuing body's authorised official, with no erasures or additions.
- Plan a certified Arabic translation for any foreign-language document used in court (Sharia Procedure Law Art. 23, **verify**).
- A QR scan or a portal lookup is a manual check. Write "verified via Wathq" or "integrated with Najiz" only when a subscription or integration is live (`SKILL.md` default 7).
- Name the cross-border route: Apostille or the legalisation chain.

## Decision guide

Which record decides status:

| Document | Check with |
|---|---|
| CR or UNN certificate | The QR code on the certificate, an inquiry on the Ministry of Commerce (MoC) site, or Wathq's Commercial Register API (SAMA circular 106900951, **verify**) |
| Articles of association, partners, managers' powers | Wathq Company Contracts API, data from MoC (**inferred** from the product list) |
| Power of attorney | Najiz verification services; Wathq Judicial Powers of Attorney (MoJ data) |
| Title deed | rer.sa «التحقق من وثائق ملكية العقار» in announced real-estate areas; Najiz deed verification elsewhere; Wathq Real Estate Deeds |
| Saudi Apostille | ratification.mofa.gov.sa, by certificate number and date |
| Marriage contract | Najiz inquiry and verification |
| Employment contract | Qiwa (`references/business/operations.md`) |
| Lease | Ejar (`references/sectors/real-estate.md`) |
| National Address, GOSI employment | Wathq (SPL and GOSI data) |
| Tax invoice | ZATCA QR and e-invoice rules (`references/compliance/tax-einvoicing.md`) |
| National ID or Iqama | The issuer, via Absher or a licensed Yakeen or Nafath integration (`references/localization/fields/identity.md`) |

Apostille or legalisation (rows 1, 2 and 4 **inferred**, row 1 from the Convention; fees **verify**):

| Situation | Route |
|---|---|
| Foreign document from a Convention party, for use in KSA | Apostille from the issuing state |
| Foreign document from a non-party, including the UAE, Qatar and Kuwait | Issuing authority, that state's foreign ministry, the Saudi embassy or consulate, then often MOFA in KSA |
| Saudi document for a Convention state, including Bahrain and Oman | MOFA Apostille, SAR 30 |
| Saudi document for a non-party | MOFA attestation, SAR 30, then the destination's embassy |

Ask whether the receiving Saudi body also wants a certified Arabic translation (outside court use: Certified translation).

Common requests (routes **inferred** from the rules above):
- A counterparty sends a CR PDF. Check status by the QR code, an MoC inquiry or Wathq, and match the UNN; the PDF's date proves nothing.
- A foreign parent signs a POA or board resolution for use in KSA: Apostille in its home state if that state is a party, otherwise the legalisation chain; then a certified Arabic translation if it goes to court.
- A Saudi company document goes to a GCC client. Bahrain or Oman: MOFA Apostille. UAE, Qatar or Kuwait: MOFA attestation, then that state's embassy.
- A Saudi agent acts under a Najiz POA. Confirm the POA is active on Najiz on the day, and that its scope covers the act.
- A buyer shows a title deed. Ask whether the area is announced on rer.sa; verify there or on Najiz, never from a photo.

What MOFA's Apostille search returns: certificate number, issue date, ratification type, signer's capacity, document type, signer, place of issue and issuer. Compare each field with the paper.

## Core knowledge

### Identity and civil documents

- National ID and Iqama numbers match `^[12]\d{9}$`; shapes and checks live in `references/localization/fields/identity.md`. Only the issuer verifies an identity.
- Issuers, **general knowledge** and unsourced: the National ID, family record and civil events come from the Civil Status Agency (الأحوال المدنية, MOI); the Iqama and passports from Jawazat (MOI).
- Absher Individuals has offered a digital ID since Mar 2021, plus birth and death registration and marital-status updates (**secondary-only**). Whether an Absher or Tawakkalna digital ID is legally equivalent to the card was not confirmed (**unverified**).
- Marriage contracts are issued by licensed officiants (مأذون) listed in the Najiz directory. The Personal Status Law requires marriages to be documented (Art. 8, **verify**).
- MOFA attests civil documents, including birth certificates, marriage contracts and criminal records. Saudis are exempt from the SAR 30 fee only for birth, academic and death certificates.

### Company documents

- The CR rules (no expiry, annual confirmation, the UNN starting with 7) are owned by `references/business/operations.md`. A PDF says nothing about current status; use the QR code, an MoC inquiry or Wathq.
- Wathq (developer.wathq.sa) sells self-serve API packages, 24 APIs in all: Commercial Register and Company Contracts (MoC), Judicial Powers of Attorney and Real Estate Deeds (MoJ), National Address (SPL), employee data (GOSI), foreign-investing entities (MISA). Prices are not on the landing page.
- Other company certificates, **general knowledge** and unsourced: VAT and zakat certificates from ZATCA, the GOSI certificate from GOSI, the Nitaqat certificate from Qiwa, chamber membership from the regional chamber, the municipal licence from Balady. Which of these Etimad bids and bank KYC require is **unverified**.
- MOFA attests commercial documents, including MoC registrations. Chamber attestation before MOFA is reported as common practice (**unverified**).

### Powers of attorney and notarisation

- Najiz issues, verifies and registers POAs. The principal or agent can revoke one online («فسخ وكالة»), which issues a «صك الفسخ» and notifies the parties (MoJ e-service page). Whether a separate «تعطيل» (deactivation) service also exists is **unverified**.
- A POA for use abroad has its own MOFA request type: «طلب تصديق وكالة إلكترونية».
- Notarisation (التوثيق) runs through MoJ; the Najiz developer portal lists 49 notarisation API products. MoJ appointed 100 women notaries in Oct 2020 (**secondary-only**). Private notaries licensed by MoJ work through الموثق (Al-Muwathiq, mwathiq.sa), which needs an active national digital identity; MoJ lists property transactions, financial acknowledgments, POAs and company contracts among its services, within each notary's competence (MoJ e-services, **verify**). Fees and steps are **unverified**.
- POA and deed number formats: **not publicly documented**; store them as trimmed strings (`references/localization/fields/sector-records.md`).

### Title deeds

In announced real-estate areas, the Real Estate Registry (rer.sa, السجل العقاري) issues a «صك تسجيل الملكية» and a property sheet («الصحيفة العقارية»), both downloadable, with its own verification service. Its registrars are licensed by REGA (الهيئة العامة للعقار). Elsewhere, Najiz handles deed inquiry, transfer (إفراغ), updates, replacements and verification (**secondary-only**). Ask which system holds the property before requesting a document.

### Contracts on government platforms

Employment contracts are documented on Qiwa, with the Arabic text prevailing (`references/business/operations.md`). Leases use Ejar's unified contract (`references/sectors/real-estate.md`). Whether an Ejar lease is an executive instrument (سند تنفيذي) is widely repeated but **unverified**.

### Electronic records

The Electronic Transactions Law (Royal Decree M/18 of 8/3/1428H, 27 Mar 2007) gives electronic records and signatures legal effect, subject to its conditions (metadata **verify**; articles not read). Digital evidence under the Evidence Law: `references/business/business-culture.md` (Contracts).

### Apostille and attestation

First two points and the attestation fee: **verify**.

- Saudi Arabia acceded to the Hague Apostille Convention on 8 Apr 2022; it entered into force for Saudi Arabia on 7 Dec 2022 (HCCH status table).
- The competent authority is the Minister of Foreign Affairs. Requests and verification run through ratification.mofa.gov.sa, and the fee is SAR 30 (HCCH authority page, updated 4 Jun 2026). HCCH lists no e-Apostille.
- Bahrain and Oman are parties. The UAE, Qatar and Kuwait were not on the HCCH table on 24 Oct 2026, so documents moving between them and Saudi Arabia still need legalisation.
- MOFA attestation (تصديق) is separate from the Apostille. Per the portal, the issuing body's authorised official must stamp and sign first, then the document passes the chain ending at MOFA; erasures or additions may cause rejection. The fee is SAR 30 per attestation, paid electronically, and requests go to MOFA HQ, a branch or a mission abroad, by Saudi Post or a visit.

### Certified translation

- Court: the certified Arabic translation rule (Sharia Procedure Law Art. 23) is owned by `references/compliance/legal-system.md`. One reading of Art. 23 requires a translation "from a licensed office" (**verify**); no licensing rule was confirmed, so treat it as unresolved.
- Commercial agency registration needs a certified Arabic translation, and the Arabic controls there (**secondary-only**).
- Translation offices need an activity licence from the Ministry of Culture's Literature, Publishing and Translation Commission on the Abdea platform, valid one year, with CR activity 749010 and registered translators and languages; a CR alone is not enough (**unverified**: reported from the Abdea and my.gov.sa service pages).
- No nationwide sworn-translator status was found, nor any rule that a licensed office's translation is accepted by every court or agency. Ask the receiving body what translation and authentication it accepts.

### Drafting conventions

- Letter skeleton, formulae and honorifics: `references/language/dialects.md`. Dates, Hijri and Gregorian: `references/core/calendar-time.md`. Letterhead (UNN, VAT number, National Address) and the stamp check: `references/business/operations.md` default 5.
- MOFA's stamp-and-signature rule gives the stamp an official basis for any document that enters the attestation chain. Sign and stamp such documents from the start and keep them free of handwritten changes (**inferred**).
- Bilingual documents state which language prevails. Court language and controlling language are separate questions: `references/compliance/legal-system.md`.
- Both **unverified**: whether a contract needs a stamp to be valid, and the layout seen in practice (Arabic first or in the right-hand column, «صفحة (x) من (y)», each page initialled, clause numbers in both scripts).

## Check before delivering

- [ ] Each document's status was checked against its issuer's live record, and the check is named.
- [ ] QR codes verified by the issuer's scheme; the ZATCA QR is decoded, not opened.
- [ ] POAs confirmed active at the time of use.
- [ ] The cross-border route is named, with the UAE, Qatar and Kuwait on the legalisation chain; fees carry "**verify**".
- [ ] A certified Arabic translation is planned for court use; the receiving body's translation requirements were asked, not assumed.
- [ ] No portal lookup is described as an integration.

## Sources

Citations: `references/citations/business/official-documents.md`. Open only to verify or cite a claim.
