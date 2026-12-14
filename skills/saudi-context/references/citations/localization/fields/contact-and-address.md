# Sources: Fields: contact and address

Direct-link access notes are from 27 Nov 2026. An indexed copy or alternate official source may still be readable.

Citations for `references/localization/fields/contact-and-address.md`. Open only to verify or cite a claim.

CST may merge the geographic ranges into a single `01`: re-check the numbering plan before tightening landline rules, and SPL's current component labels before relabelling fields.

- CST National Numbering Plan RR08, 5th version (February 2024), https://www.cst.gov.sa/en/regulations-and-licenses/regulations/national-numbering-plan-1573 ; ITU E.129 Saudi plan: https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000B70006PDFE.pdf
- Emergency numbers: SPA, 911 centres (Jun 2026): https://www.spa.gov.sa/fa/N2615201 (no readable page text) ; national directory: https://my.gov.sa/en/emergency-contact (HTTP 403)
- SPL National Address: https://splonline.com.sa/en/national-address-1/ ; API overview: https://splonline.com.sa/en/national-address-api/
- National Address API developer documentation (search, verification, geocoding and region/city/district lookups): https://api.address.gov.sa/apidocumentation . Documentation is not evidence of an onboarded integration.
- **Secondary-only**: short-address letter meanings; the postal-code region digits. Full record: [sources-and-research](https://github.com/Etlaq/saudi-context-skill/blob/main/research/sources-and-research.md) (reader returned no page).
- SPA reported four operating 911 regions on 22 Nov 2026. **Verify** regional coverage before release: https://www.spa.gov.sa/en/N2733787 (no readable page text)

The bounded pasted-label list and unsupported-character examples are **inferred** UX choices under [shared normalization](../../localization/forms-validation-and-ux.md). See [parcel sources](../../sectors/logistics.md) for dispatch scope.

14 Dec 2026 · [Zod email patterns](https://zod.dev/api#emails), [HTML email state](https://html.spec.whatwg.org/multipage/input.html#email-state-(type=email)), [RFC 6531 §3.2](https://www.rfc-editor.org/rfc/rfc6531#section-3.2) and [IDNA definitions](https://www.rfc-editor.org/rfc/rfc5890#section-2.3.2.1). The synthetic pair tests domain conversion only. Actual delivery depends on the sender and recipient.

The labelled paste cases with parentheses and Arabic vowel marks are **inferred** interface fixtures (14 Dec 2026). They do not change the numbering plan.
