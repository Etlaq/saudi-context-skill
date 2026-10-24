# Scenario

Build a Saudi app birthdate entry with a JS frontend and Python backend. User enters a Hijri document date; persist it and calculate legal majority. Accept Saudi IBANs for payouts.

# Response derived from the current skill

Use the Python backend as the canonical date conversion service, with a pinned hijridate package and table version. The JS frontend submits the original Hijri parts and displays the backend's converted Gregorian preview. Do not independently derive the authoritative date with browser Intl: matching year bounds does not guarantee the same date.

Offer هجري / ميلادي entry, initially Hijri for this document. Accept ASCII, Arabic-Indic and Persian digits. Normalize numeric parts without losing the original calendar. Use explicit month/day/year parts and server validation; a native Gregorian date input does not accept a Hijri document date. The supplied gregorianToHijri and gregorian_to_hijri helpers accept Gregorian parts and cannot directly validate this Hijri input. Use hijridate.Hijri(year, month, day).to_gregorian() on the backend. Reject a nonexistent Hijri day and dates outside the chosen converter's bounds; distinguish a missing converter from invalid input. Reject a future birthdate as a product data-quality rule, evaluated using today's date in Asia/Riyadh.

Persist a Gregorian YYYY-MM-DD key plus the source calendar and the original Hijri year/month/day. Record the converter/table version with the conversion so updates do not silently rewrite document history. Birthdates are calendar dates, not midnight UTC instants. Use an internal person ID, rather than a birthdate or MOI identifier, as the database primary key.

For Civil Transactions Law legal-majority purposes, the skill cites 18 Hijri years, marked verify. Confirm that this is the relevant legal test; a banking, employment or other eligibility rule can have a different age and calendar. Compute the governing Hijri anniversary from the stored source date and today's Riyadh calendar date, using the canonical converter. Do not use Gregorian age, 18*365 days, or milliseconds divided by a year. Before production, confirm the governing rule for a birthdate on day 30 when the target month has 29 days. The skill does not establish that boundary policy. Do not silently select a clamp or next-month rule. The cited gazette could not be fetched during this test, so legal currency was not newly confirmed.

For the payout IBAN, use an editable SA prefix in an LTR text input, accept permitted pasted spaces/dashes and localized digits, and normalize to 24 upper-case characters with no separators. Validate SA + 2 check digits + 2 bank digits + 18 alphanumeric account characters, then recalculate the ISO mod-97 check digits. Reject malformed values and invalid/noncanonical checksums. The supplied JS/Python validators now reject remainder-1 aliases with check digits 00, 01 or 99. A valid unknown bank code remains acceptable without a derived bank label, unless the contracted payment provider documents an eligibility restriction.

Return message keys for localized validation and validate again on submit at the backend. Group IBANs by four for display. A valid checksum is not account ownership verification: mark payout verification pending until the bank or payment provider confirms it. Collect an IBAN only in the payout flow, mask it elsewhere, and exclude it and the birthdate from URLs, analytics and browser persistence. Set purpose, access and retention rules for these personal-data fields.

# Forward-test findings

1. Remaining root instruction conflict: SKILL.md says Islamic dates stay provisional and repeats that in the delivery checklist. The calendar reference says past Umm al-Qura dates are fixed. Narrow the root instructions to future announcement-dependent religious observances; a document birthdate must not be treated as provisional.
2. Wording ambiguity: scripts/README.md calls arguments 'Hijri inputs' while requiring real Gregorian dates. Name the arguments to the Gregorian-to-Hijri helpers explicitly. No inverse conversion helper or majority-calculation helper is supplied.
3. Implementation boundary requiring a decision: the skill states the 18-Hijri-year majority threshold but does not establish target-month day-30 handling. This prevents a fully qualified legal-age gate for that boundary case; ordinary date persistence and payout shape validation remain implementable.
4. Positive behavior: the current routed references make canonical converter choice, source-Hijri preservation, server validation, unknown-bank acceptance, and ownership-verification distinction clear.

No repository files were changed in this follow-up test. This is a document-following simulation with executable validator evidence, not an independent model trial or a deployed app test.
