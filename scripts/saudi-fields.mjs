#!/usr/bin/env node
// Saudi form-field normalisers and shape validators (reference implementation).
//
// ESM, no dependencies. Twin of saudi_fields.py; both must return the same results.
// Run the self-test with:  node scripts/saudi-fields.mjs --test
// Validate one value:      node scripts/saudi-fields.mjs <field> <value> [--flags]
//                          (--help lists fields, flags and exit codes)
//
// Implements:
//   references/localization/forms-and-fields.md          (cross-field rules, Wiring: message keys)
//   references/localization/fields/identity.md            (nationalId)
//   references/localization/fields/contact-and-address.md (mobile)
//   references/localization/fields/business-and-money.md  (vatNumber, unifiedNumber, iban, parseAmount)
//   references/localization/search-and-discovery.md       (arabicSearchNormalize)
//   references/localization/arabic-ui.md                  (normalizeDigits)
//   references/core/calendar-time.md                      (gregorianToHijri via Intl/ICU)
//
// Validation proves SHAPE ONLY. Shape validation is not identity verification:
// identity, account ownership and registration are confirmed by the issuer
// (Absher, Yakeen/Nafath, SPL, the bank, ZATCA) through a backend.
//
// Validators return message keys (e.g. "id.checksum"), never user-facing text;
// the UI looks up the text for the current language (forms-and-fields.md, Wiring).
// Patterns use [0-9], not \d, to match the Python twin exactly.

// ---------------------------------------------------------------------------
// Digits, bidi marks, separators (arabic-ui.md Defaults; forms-and-fields.md)
// ---------------------------------------------------------------------------

// Bidi marks a paste may carry: LRM, RLM, ALM, LRI, RLI, FSI, PDI.
// U+202A-202E (embeddings/overrides) are deliberately NOT stripped: unexpected
// controls in identifiers are treated as spoofing (arabic-ui.md) and fail shape.
const BIDI_RE = /[‎‏؜⁦-⁩]/g;
// One explicit whitespace set, identical in both twins (Python \s / str.strip()
// and JS \s / trim() disagree, e.g. on U+FEFF, U+0085 and U+001C-001F).
// Listed one by one on purpose: no range may touch U+202A-202E.
export const WHITESPACE_CODEPOINTS = [
  0x0009, 0x000a, 0x000b, 0x000c, 0x000d, 0x0020, 0x0085, 0x00a0, 0x1680,
  0x2000, 0x2001, 0x2002, 0x2003, 0x2004, 0x2005, 0x2006, 0x2007, 0x2008,
  0x2009, 0x200a, 0x2028, 0x2029, 0x202f, 0x205f, 0x3000, 0xfeff,
];
const WS_CLASS = WHITESPACE_CODEPOINTS.map((cp) => "\\u" + cp.toString(16).padStart(4, "0")).join("");
const WS_RE = new RegExp(`[${WS_CLASS}]+`);
const WS_TRIM_RE = new RegExp(`^[${WS_CLASS}]+|[${WS_CLASS}]+$`, "g");
// Dash-like characters: hyphen-minus, U+2010-2015, U+2212.
const DASH_CLASS = "\\-\\u2010-\\u2015\\u2212";

// Embedding/override controls U+202A-202E: checked on the RAW value, before any
// normalisation or label stripping, and rejected as spoofing (arabic-ui.md).
const BIDI_OVERRIDE_RE = /[\u202a-\u202e]/;

// Whitespace and dash-like characters, removed only where the field rules say
// spaces/dashes are accepted (IDs, phones, IBAN, VAT, UNN).
const SPACE_DASH_RE = new RegExp(`[${WS_CLASS}${DASH_CLASS}]+`, "g");

// null/undefined -> "" (so they get the *.required key); anything else -> String().
const text = (value) => (value == null ? "" : String(value));
const hasBidiOverride = (value) => BIDI_OVERRIDE_RE.test(text(value));
const stripWs = (s) => s.replace(WS_TRIM_RE, "");
// Code points, like Python len(); .length counts UTF-16 units.
const cpLen = (s) => Array.from(s).length;

/**
 * Map Arabic-Indic (U+0660-0669) and Persian (U+06F0-06F9) digits to ASCII and
 * strip bidi marks. With stripSpacesDashes, also remove whitespace and dashes
 * (identity.md: "Accept spaces, dashes, Arabic-Indic and Persian digits and
 * pasted bidi marks").
 */
export function normalizeDigits(value, stripSpacesDashes = false) {
  let s = text(value)
    .replace(/[٠-٩]/g, (c) => String(c.charCodeAt(0) - 0x0660))
    .replace(/[۰-۹]/g, (c) => String(c.charCodeAt(0) - 0x06f0))
    .replace(BIDI_RE, "");
  if (stripSpacesDashes) s = s.replace(SPACE_DASH_RE, "");
  return s;
}

// ---------------------------------------------------------------------------
// National ID / Iqama (identity.md; forms-and-fields.md "Check digits")
// ---------------------------------------------------------------------------

/** Plain Luhn mod 10 over an ASCII digit string. */
export function luhnOk(digits) {
  let total = 0;
  for (let i = 0; i < digits.length; i++) {
    let n = digits.charCodeAt(digits.length - 1 - i) - 48;
    if (i % 2 === 1) {
      n *= 2;
      if (n > 9) n -= 9;
    }
    total += n;
  }
  return total % 10 === 0;
}

/**
 * Validate a 10-digit MOI number for citizens (1...) and residents (2...).
 *
 * Shape: ^[12][0-9]{9}$ (SAMA Account Opening Rules, Appendix C).
 * kind is derived from the first digit: 1 -> citizen, 2 -> resident.
 *
 * Luhn over the 10 digits is DE FACTO, NOT OFFICIAL: SAMA confirms a
 * verification digit exists but the National Information Center does not
 * publish the formula; plain Luhn comes from the community Saudi-ID-Validator.
 * So a Luhn failure is a soft warning: ok stays true (shape valid), luhn_ok is
 * false and error_key is "id.checksum" so the UI can show a calm "check the
 * digits" message and keep an operator override.
 *
 * Visitors (3, 5), pilgrims (6) and entities (7) need their own path
 * (passport / border number); they get "id.kind" here.
 */
export function nationalId(value, { citizenOnly = false } = {}) {
  const s = normalizeDigits(value, true);
  const fail = (key, kind = null) => ({ ok: false, value: s, kind, luhn_ok: null, error_key: key });
  if (hasBidiOverride(value)) return fail("id.format");
  if (s === "") return fail("id.required");
  if (!/^[0-9]{10}$/.test(s)) return fail("id.format");
  if (s[0] !== "1" && s[0] !== "2") return fail("id.kind");
  const kind = s[0] === "1" ? "citizen" : "resident";
  if (citizenOnly && kind !== "citizen") return fail("id.citizen_only", kind);
  const lok = luhnOk(s);
  // Soft key: shape is valid; the de facto checksum only warns.
  return { ok: true, value: s, kind, luhn_ok: lok, error_key: lok ? null : "id.checksum" };
}

// ---------------------------------------------------------------------------
// Mobile (contact-and-address.md; forms-and-fields.md "Dynamic inputs")
// ---------------------------------------------------------------------------

// A pasted label such as "جوال: " or "Mobile -" before the number.
const LEADING_LABEL_RE = /^[^0-9+]*/;
// Separators people type inside a number: whitespace, dashes, brackets, dots.
const PHONE_SEP_RE = new RegExp(`[${WS_CLASS}${DASH_CLASS}().]+`, "g");

/**
 * Normalise a Saudi mobile to E.164 +9665XXXXXXXX.
 *
 * Accepts 05..., 5..., 966..., +966..., 00966... and mixes such as "+966 05...",
 * with Arabic-Indic/Persian digits, spaces, dashes, brackets, bidi marks and a
 * leading pasted label. Validates "5" + 8 digits after stripping the country
 * code and trunk 0; operator prefixes are not checked (numbers are portable).
 *
 * state:
 *   "partial"  - a valid start ("+", "0", "00", "9", "96", "05"...); hold the
 *                error ("phone.incomplete") until blur.
 *   "complete" - e164 holds the stored form.
 *   "invalid"  - can no longer become valid (e.g. "95...", a foreign country
 *                code, too many digits, stray characters).
 *
 * Saudi numbers that are not mobiles get "phone.not_mobile": landlines
 * (011..., +966 11...), 800 toll-free and 920 unified numbers (920033360).
 * A bare 920... is read as a Saudi unified number, not as +92 (Pakistan);
 * "+92..." and "0092..." stay "phone.country".
 */
export function mobile(value) {
  const r = (state, key, e164 = null) => ({ ok: state === "complete", state, e164, error_key: key });
  // Before label stripping, which would otherwise eat a leading U+202E.
  if (hasBidiOverride(value)) return r("invalid", "phone.format");
  const s = stripWs(normalizeDigits(value)).replace(LEADING_LABEL_RE, "").replace(PHONE_SEP_RE, "");

  if (s === "") return r("partial", "phone.required");
  // Extra characters make the field invalid (forms-and-fields.md "Keep every character").
  if (!/^\+?[0-9]*$/.test(s)) return r("invalid", "phone.format");

  let intl = null;
  if (s.startsWith("+")) intl = s.slice(1);
  else if (s.startsWith("00")) intl = s.slice(2);
  // Saudi unified number (9200xxxxx), dialled without a country code.
  else if (s.startsWith("920")) return r("invalid", "phone.not_mobile");
  else if (s.startsWith("9")) intl = s;

  let national;
  if (intl !== null) {
    if (intl.length < 3) {
      // "+", "+9", "00", "009", "9", "96"
      return "966".startsWith(intl) ? r("partial", "phone.incomplete") : r("invalid", "phone.country");
    }
    if (!intl.startsWith("966")) return r("invalid", "phone.country");
    national = intl.slice(3);
  } else {
    national = s;
  }

  if (national.startsWith("0")) national = national.slice(1); // trunk 0 (also "+966 05...")
  if (national === "") return r("partial", "phone.incomplete");
  if (national[0] !== "5") return r("invalid", "phone.not_mobile");
  if (national.length < 9) return r("partial", "phone.incomplete");
  if (national.length > 9) return r("invalid", "phone.too_long");
  return r("complete", null, "+966" + national);
}

// ---------------------------------------------------------------------------
// Business identifiers (business-and-money.md) - shape only, no checksum
// ---------------------------------------------------------------------------

/**
 * VAT registration number: ^3[0-9]{13}3$ (ZATCA BR-KSA-40 / BR-KSA-44).
 * No check digit beyond the shape is published. An 11th digit "1" marks a VAT
 * group (informational only).
 */
export function vatNumber(value) {
  const s = normalizeDigits(value, true);
  if (hasBidiOverride(value)) return { ok: false, error_key: "vat.format", value: s, vat_group: null };
  if (s === "") return { ok: false, error_key: "vat.required", value: s, vat_group: null };
  if (!/^3[0-9]{13}3$/.test(s)) return { ok: false, error_key: "vat.format", value: s, vat_group: null };
  return { ok: true, error_key: null, value: s, vat_group: s[10] === "1" };
}

/**
 * Unified National Number: ^7[0-9]{9}$; no check digit is published.
 *
 * The 10-digit LENGTH IS INFERRED from secondary sources and samples (one
 * Ministry of Commerce guide shows a 9-digit sample); relaxLength also accepts
 * 7 + 8 digits. acceptLegacyCr also accepts a legacy CR number ^[0-9]{10}$,
 * kept as opaque digits (old prefixes such as 1010/4030 are not a location code).
 */
export function unifiedNumber(value, { acceptLegacyCr = false, relaxLength = false } = {}) {
  const s = normalizeDigits(value, true);
  if (hasBidiOverride(value)) return { ok: false, error_key: "unn.format", value: s, kind: null };
  if (s === "") return { ok: false, error_key: "unn.required", value: s, kind: null };
  const unnRe = relaxLength ? /^7[0-9]{8,9}$/ : /^7[0-9]{9}$/;
  if (unnRe.test(s)) return { ok: true, error_key: null, value: s, kind: "unn" };
  if (acceptLegacyCr && /^[0-9]{10}$/.test(s)) return { ok: true, error_key: null, value: s, kind: "cr" };
  return { ok: false, error_key: "unn.format", value: s, kind: null };
}

// Bank codes: SECONDARY, not a SAMA list (SAMA publishes none). Codes 80 and 15
// are corroborated by SAMA's IBAN examples; 40 and 50 are legacy codes of merged
// banks. Current Arabic names match SAMA's licensed-banks register. Digital-bank
// codes are not publicly documented. Unknown code -> no name.
export const BANKS = {
  "05": ["مصرف الإنماء", "Alinma Bank"],
  "10": ["البنك الأهلي السعودي", "Saudi National Bank"],
  "15": ["بنك البلاد", "Bank AlBilad"],
  "20": ["بنك الرياض", "Riyad Bank"],
  "30": ["البنك العربي الوطني", "Arab National Bank"],
  "40": ["البنك الأهلي السعودي (سابقًا سامبا)", "Saudi National Bank (formerly Samba)"],
  "45": ["البنك السعودي الأول", "Saudi Awwal Bank"],
  "50": ["البنك السعودي الأول (سابقًا البنك الأول)", "Saudi Awwal Bank (formerly Alawwal Bank)"],
  "55": ["البنك السعودي الفرنسي", "Banque Saudi Fransi"],
  "60": ["بنك الجزيرة", "Bank AlJazira"],
  "65": ["البنك السعودي للاستثمار", "Saudi Investment Bank"],
  "80": ["مصرف الراجحي", "Al Rajhi Bank"],
  "90": ["بنك الخليج الدولي - السعودية", "Gulf International Bank Saudi Arabia"],
  "95": ["بنك الإمارات دبي الوطني", "Emirates NBD"],
};

function mod97(s) {
  const rearranged = s.slice(4) + s.slice(0, 4);
  let numeric = "";
  for (const c of rearranged) numeric += parseInt(c, 36).toString();
  // Chunked remainder: the numeric string is far beyond Number precision.
  let rem = 0;
  for (let i = 0; i < numeric.length; i += 7) {
    rem = Number(String(rem) + numeric.slice(i, i + 7)) % 97;
  }
  return rem;
}

/**
 * Saudi IBAN: 24 chars, ^SA[0-9]{4}[A-Z0-9]{18}$, ISO 13616 mod-97 === 1.
 * Layout SA + 2 check digits + 2-digit bank code + 18 account characters
 * (ISO/SWIFT registry, secondary). A mod-97-valid IBAN is still unconfirmed:
 * account ownership is confirmed by the bank.
 */
export function iban(value) {
  const normalized = normalizeDigits(value, true);
  const s = normalized.toUpperCase();
  const fail = (key) => ({ ok: false, error_key: key, value: s, bank_code: null, bank_ar: null, bank_en: null });
  if (hasBidiOverride(value)) return fail("iban.format");
  if (s === "") return fail("iban.required");
  if (!s.startsWith("SA")) return fail("iban.country");
  if (cpLen(s) !== 24) return fail("iban.length");
  if (!/^SA[0-9]{4}[A-Z0-9]{18}$/.test(s)) return fail("iban.format");
  if (/[^\x00-\x7f]/.test(normalized)) return fail("iban.format");
  // Recalculate rather than testing remainder alone: 00/01/99 can alias
  // canonical check digits 97/98/02 under modulo 97.
  const expectedCheck = String(98 - mod97("SA00" + s.slice(4))).padStart(2, "0");
  if (s.slice(2, 4) !== expectedCheck) return fail("iban.checksum");
  const code = s.slice(4, 6);
  const [ar, en] = BANKS[code] ?? [null, null];
  return { ok: true, error_key: null, value: s, bank_code: code, bank_ar: ar, bank_en: en };
}

// ---------------------------------------------------------------------------
// Amounts (business-and-money.md "Amount input")
// ---------------------------------------------------------------------------

// At most 15 integer digits (< 10^15 SAR): the halala value stays below 10^17,
// inside signed 64-bit / SQL bigint, and the Python twin never hits its int()
// digit limit. BigInt is still needed here (10^17 > 2^53). Leading zeros count.
export const AMOUNT_MAX_INT_DIGITS = 15;

const AMOUNT_RE = /^([0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.([0-9]+))?$/;

/**
 * Parse an amount to integer halalas (1 SAR = 100 halalas) as a BigInt, built
 * from the digit strings, never via float (business-and-money.md: bigint above
 * 2^53). Note JSON.stringify throws on BigInt; convert at the boundary.
 *
 * Accepts 1234.5, 1,234.50 and ١٬٢٣٤٫٥ (U+066C thousands, U+066B decimal).
 * Grouping only in valid positions (rejects 1,5); at most 2 decimals.
 * The Arabic comma U+060C is punctuation, not a separator, and is rejected.
 * Not specified by the reference, so rejected here: a sign, a leading ".5",
 * a trailing ".", and spaces as group separators. Unit prices and quantities
 * (more decimals, ZATCA) need a different parser at their own scale.
 */
export function parseAmount(value) {
  if (hasBidiOverride(value)) return { ok: false, error_key: "amount.format", halalas: null };
  const s = stripWs(normalizeDigits(value)).replace(/٬/g, ",").replace(/٫/g, ".");
  if (s === "") return { ok: false, error_key: "amount.required", halalas: null };
  const m = AMOUNT_RE.exec(s);
  if (!m) {
    const key = /^[0-9,]+(?:\.[0-9]*)?$/.test(s) && s.includes(",") ? "amount.grouping" : "amount.format";
    return { ok: false, error_key: key, halalas: null };
  }
  const frac = m[2] ?? "";
  if (frac.length > 2) return { ok: false, error_key: "amount.decimals", halalas: null };
  const whole = m[1].replace(/,/g, "");
  if (whole.length > AMOUNT_MAX_INT_DIGITS) return { ok: false, error_key: "amount.too_long", halalas: null };
  return { ok: true, error_key: null, halalas: BigInt(whole) * 100n + BigInt(frac.padEnd(2, "0")) };
}

// ---------------------------------------------------------------------------
// Arabic search normaliser (search-and-discovery.md) - index and query only
// ---------------------------------------------------------------------------

const TASHKEEL_RE = /[ً-ْٰـ]/g;
const FOLD = { "أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ی": "ي", "ک": "ك", "ة": "ه", "ؤ": "و", "ئ": "ي" };
const FOLD_RE = /[أإآٱىیکةؤئ]/g;
const FOLD_NO_HAMZA_RE = /[أإآٱىیکة]/g;
// "Long enough" is not defined by the reference; this minimum is a choice.
export const STEM_MIN_REMAINDER = 3;

// Longest first; the first prefix that matches is the only one tried. A bare
// letter (و ف ب ك ل) is never stripped unless «ال» follows it, so roots such as
// فندق، بطاقة، وزارة، فيصل، لبنان keep their first letter. ل + ال is written «لل».
const STEM_PREFIX_RE = /^(?:[وف]?[بك]ال|[وف]?لل|[وف]ال|ال)/;

function lightStem(token) {
  const m = STEM_PREFIX_RE.exec(token);
  // The remainder rule applies to the whole prefix; if it fails, strip nothing.
  // The prefix is BMP-only; Array.from counts code points, like Python len().
  if (m && Array.from(token).length - m[0].length >= STEM_MIN_REMAINDER) return token.slice(m[0].length);
  return token;
}

/**
 * Fold spelling variants for matching. Apply to the index and the query ONLY;
 * never write the result back to the record.
 *
 * 1. Unicode NFKC; digits to ASCII.
 * 2. Remove tashkeel (U+064B-U+0652, U+0670) and tatweel (U+0640).
 * 3. Fold أ إ آ ٱ -> ا; ى ی -> ي; ک -> ك; ة -> ه; ؤ -> و and ئ -> ي
 *    (foldHamza=false keeps ؤ/ئ, for a second, more precise field).
 * 4. Lowercase Latin; strip bidi marks.
 * 5. Optional light stemming: strip one leading prefix, longest first:
 *    «وبال/فبال/وكال/فكال/بال/كال», «ولل/فلل/لل», «وال/فال», «ال», only when
 *    at least STEM_MIN_REMAINDER letters remain (else strip nothing). A lone
 *    و ف ب ك ل is never stripped. Don't use it for names.
 */
export function arabicSearchNormalize(input, { foldHamza = true, lightStem: stem = false } = {}) {
  let s = text(input).normalize("NFKC");
  s = normalizeDigits(s); // also strips bidi marks (step 4), harmless here
  s = s.replace(TASHKEEL_RE, "");
  s = s.replace(foldHamza ? FOLD_RE : FOLD_NO_HAMZA_RE, (c) => FOLD[c]);
  s = s.toLowerCase().replace(BIDI_RE, "");
  if (stem) s = s.split(WS_RE).filter(Boolean).map(lightStem).join(" ");
  return s;
}

// ---------------------------------------------------------------------------
// Licence plates (license-plates.md) - letters, digits, whole pasted plate
// ---------------------------------------------------------------------------

/** The 17 plate letters: Arabic -> printed Latin twin (secondary-only table). */
export const PLATE_AR_TO_LATIN = {
  "ا": "A", "ب": "B", "ح": "J", "د": "D", "ر": "R", "س": "S", "ص": "X", "ط": "T", "ع": "E",
  "ق": "G", "ك": "K", "ل": "L", "م": "Z", "ن": "N", "ه": "H", "و": "U", "ى": "V",
};
export const PLATE_LATIN_TO_AR = Object.fromEntries(Object.entries(PLATE_AR_TO_LATIN).map(([a, l]) => [l, a]));
// Variants fold onto the base letter (stored as the base).
const PLATE_AR_VARIANTS = { "أ": "ا", "إ": "ا", "آ": "ا", "ة": "ه", "ھ": "ه", "ي": "ى", "ئ": "ى", "ی": "ى", "ک": "ك" };
// Unused letters -> suggested kept letter (same shape, other dots). Latin: only
// M (م = Z) and Q (ق = G) have a suggestion; C F I O P W Y get none.
const PLATE_AR_UNUSED = { "ت": "ب", "ث": "ب", "ج": "ح", "خ": "ح", "ذ": "د", "ز": "ر", "ش": "س",
  "ض": "ص", "ظ": "ط", "غ": "ع", "ف": "ق" };
const PLATE_LATIN_UNUSED = { C: null, F: null, I: null, M: "Z", O: null, P: null, Q: "G", W: null, Y: null };
const TATWEEL_RE = /ـ/g;
const has = (obj, k) => Object.hasOwn(obj, k);

/**
 * Plate letters typed in ONE script -> both scripts, with the reversal.
 * Arabic is taken in reading order (the logical string); the Latin result is
 * the printed row, left to right: "ابح" -> "JBA", "JBA" -> "ابح".
 * Accepts 1-3 letters (motorcycles have 1-2); require 3 per plate type in the
 * caller. Spaces, dashes, tatweel and bidi marks are ignored.
 * Error keys: plate.required, plate.format, plate.digits_in_letters,
 * plate.mixed_script, plate.unused_letter (with suggestion), plate.letters_length.
 */
export function plateLetters(value) {
  const r = (key, latin = null, arabic = null, suggestion = null) =>
    ({ ok: key === null, error_key: key, latin, arabic, suggestion });
  if (hasBidiOverride(value)) return r("plate.format");
  const s = normalizeDigits(value).replace(SPACE_DASH_RE, "").replace(TATWEEL_RE, "");
  if (s === "") return r("plate.required");
  if (/[0-9]/.test(s)) return r("plate.digits_in_letters");
  const chars = Array.from(s);
  const isLatin = chars.map((c) => /^[A-Za-z]$/.test(c));
  const isArabic = chars.map((c) => c >= "؀" && c <= "ۿ");
  if (!chars.every((_, i) => isLatin[i] || isArabic[i])) return r("plate.format");
  if (isLatin.some(Boolean) && isArabic.some(Boolean)) return r("plate.mixed_script");

  if (isLatin.every(Boolean)) {
    const latin = s.toUpperCase();
    for (const c of latin) {
      if (has(PLATE_LATIN_UNUSED, c)) {
        const to = PLATE_LATIN_UNUSED[c];
        return r("plate.unused_letter", null, null, { char: c, arabic: to ? PLATE_LATIN_TO_AR[to] : null, latin: to });
      }
    }
    if (latin.length < 1 || latin.length > 3) return r("plate.letters_length");
    return r(null, latin, Array.from(latin).reverse().map((c) => PLATE_LATIN_TO_AR[c]).join(""));
  }

  const arabic = chars.map((c) => (has(PLATE_AR_VARIANTS, c) ? PLATE_AR_VARIANTS[c] : c));
  for (const c of arabic) {
    if (has(PLATE_AR_UNUSED, c)) {
      const to = PLATE_AR_UNUSED[c];
      return r("plate.unused_letter", null, null, { char: c, arabic: to, latin: PLATE_AR_TO_LATIN[to] });
    }
    if (!has(PLATE_AR_TO_LATIN, c)) return r("plate.format");
  }
  if (arabic.length < 1 || arabic.length > 3) return r("plate.letters_length");
  return r(null, [...arabic].reverse().map((c) => PLATE_AR_TO_LATIN[c]).join(""), arabic.join(""));
}

/**
 * Plate digits: 1-4, any digit set. Keeps the digits as entered (ASCII) for
 * display and returns the unpadded number for matching ("0528" -> 528).
 * Error keys: plate.digits_required, plate.digits_format, plate.digits_zero.
 */
export function plateDigits(value) {
  const r = (key, digits = null, number = null) => ({ ok: key === null, error_key: key, digits, number });
  if (hasBidiOverride(value)) return r("plate.digits_format");
  const s = normalizeDigits(value).replace(SPACE_DASH_RE, "");
  if (s === "") return r("plate.digits_required");
  if (!/^[0-9]{1,4}$/.test(s)) return r("plate.digits_format");
  if (Number(s) === 0) return r("plate.digits_zero");
  return r(null, s, Number(s));
}

/**
 * A whole plate pasted or searched as one string, digits before or after the
 * letters: "JBA-3690", "0528 LUX", "ص و ل ٠٥٢٨". canonical is the type-free
 * key "LUX-528"; prefix the plate type for dedup ("private:LUX-528"). The
 * first error wins, letters before digits; plate.format if not letters + digits.
 */
export function parsePlate(value) {
  const r = (key, letters = null, digits = null) => {
    const ok = key === null;
    return {
      ok, error_key: key,
      latin: ok ? letters.latin : null,
      arabic: ok ? letters.arabic : null,
      digits: ok ? digits.digits : null,
      number: ok ? digits.number : null,
      canonical: ok ? `${letters.latin}-${digits.number}` : null,
      suggestion: letters ? letters.suggestion : null,
    };
  };
  if (hasBidiOverride(value)) return r("plate.format");
  const s = normalizeDigits(value).replace(SPACE_DASH_RE, "");
  if (s === "") return r("plate.required");
  const m = /^(?:([0-9]+)([^0-9]+)|([^0-9]+)([0-9]+))$/u.exec(s);
  if (!m) return r("plate.format");
  const letters = plateLetters(m[2] ?? m[3]);
  const digits = plateDigits(m[1] ?? m[4]);
  if (!letters.ok) return r(letters.error_key, letters);
  if (!digits.ok) return r(digits.error_key, letters, digits);
  return r(null, letters, digits);
}

// ---------------------------------------------------------------------------
// Hijri (calendar-time.md "Hijri implementation") - Intl / ICU islamic-umalqura
// ---------------------------------------------------------------------------

// ICU's Umm al-Qura table covers 1300-1600 AH; outside it ICU silently falls
// back to the arithmetic calendar (older ICU builds covered 1318-1480).
// Python hijridate covers 1343-1500 AH but uses a different table. Pin one
// converter/table for canonical dates; matching bounds do not ensure parity.
// A pipeline using both must at least reject outside 1343-1500 AH.
export const ICU_MIN_YEAR = 1300;
export const ICU_MAX_YEAR = 1600;

const HIJRI_FMT = new Intl.DateTimeFormat("en-SA-u-ca-islamic-umalqura-nu-latn", {
  timeZone: "UTC",
  year: "numeric",
  month: "numeric",
  day: "numeric",
});

/**
 * Gregorian -> Umm al-Qura parts. The date is fixed at 12:00 UTC and formatted
 * in the UTC zone to avoid off-by-one errors at midnight.
 *
 * year, month and day must be finite integers (year 1-9999, month 1-12,
 * day 1-31); anything else is "date.invalid" before any Date is built.
 */
export function gregorianToHijri(year, month, day, { minYear = ICU_MIN_YEAR, maxYear = ICU_MAX_YEAR } = {}) {
  const fail = (key) => ({ ok: false, error_key: key, hijri: null });
  if (![year, month, day].every(Number.isInteger)) return fail("date.invalid");
  if (!(year >= 1 && year <= 9999 && month >= 1 && month <= 12 && day >= 1 && day <= 31)) return fail("date.invalid");
  if (HIJRI_FMT.resolvedOptions().calendar !== "islamic-umalqura") return fail("date.converter_missing");
  const d = new Date(Date.UTC(year, month - 1, day, 12));
  d.setUTCFullYear(year); // Date.UTC maps years 0-99 to 1900-1999
  if (Number.isNaN(d.getTime()) || d.getUTCMonth() !== month - 1 || d.getUTCDate() !== day) return fail("date.invalid");
  const parts = Object.fromEntries(HIJRI_FMT.formatToParts(d).map((p) => [p.type, p.value]));
  const hijri = { year: Number(parts.year), month: Number(parts.month), day: Number(parts.day) };
  if (!(hijri.year >= minYear && hijri.year <= maxYear)) return fail("date.hijri_out_of_range");
  return { ok: true, error_key: null, hijri };
}

// ---------------------------------------------------------------------------
// Self-test (vectors from the reference files)
// ---------------------------------------------------------------------------

function selfTest() {
  let passed = 0;
  let failed = 0;
  const eq = (a, b) => JSON.stringify(a, (_, v) => (typeof v === "bigint" ? `${v}n` : v)) ===
    JSON.stringify(b, (_, v) => (typeof v === "bigint" ? `${v}n` : v));
  const check = (name, got, want) => {
    if (eq(got, want)) passed++;
    else {
      failed++;
      console.log(`FAIL ${name}: got ${String(JSON.stringify(got, (_, v) => (typeof v === "bigint" ? `${v}n` : v)))}, want ${JSON.stringify(want, (_, v) => (typeof v === "bigint" ? `${v}n` : v))}`);
    }
  };

  // Digits and bidi (arabic-ui.md, identity.md)
  check("digits arabic-indic", normalizeDigits("٠١٢٣٤٥٦٧٨٩"), "0123456789");
  check("digits persian", normalizeDigits("۰۱۲۳۴۵۶۷۸۹"), "0123456789");
  check("bidi strip", normalizeDigits("‎⁨123⁩‏؜"), "123");
  check("spaces/dashes", normalizeDigits("10 000-000 08", true), "1000000008");

  // National ID (identity.md vectors)
  let r = nationalId("1000000008");
  check("id luhn valid", [r.ok, r.kind, r.luhn_ok, r.error_key], [true, "citizen", true, null]);
  r = nationalId("1000000000");
  check("id luhn invalid (soft)", [r.ok, r.luhn_ok, r.error_key], [true, false, "id.checksum"]);
  check("id resident kind", nationalId("2000000006").kind, "resident");
  check("id arabic-indic", nationalId("١٠٠٠٠٠٠٠٠٨").value, "1000000008");
  check("id visitor -> kind", nationalId("3000000004").error_key, "id.kind");
  check("id short", nationalId("100000000").error_key, "id.format");
  check("id trailing newline", nationalId("1000000008\n").ok, true);
  check("id citizen only", nationalId("2000000006", { citizenOnly: true }).error_key, "id.citizen_only");
  check("id rtl override", nationalId("‮1000000008").error_key, "id.format");

  // Mobile (contact-and-address.md, arabic-ui.md checklist)
  const want = "+966501234567";
  for (const inp of ["0501234567", "501234567", "966501234567", "+966501234567", "00966501234567",
    "+966 0501234567", "+966 50 123 4567", "050-123-4567", "(050) 123 4567",
    "٠٥٠١٢٣٤٥٦٧", "۰۵۰۱۲۳۴۵۶۷", "‎+966 50 123 4567‏", "جوال: 0501234567"]) {
    check(`mobile ${JSON.stringify(inp)}`, mobile(inp).e164, want);
  }
  for (const inp of ["", "+", "0", "00", "9", "96", "05", "+966", "00966", "+9665", "050123"]) {
    check(`mobile partial ${JSON.stringify(inp)}`, mobile(inp).state, "partial");
  }
  for (const [inp, key] of [["95", "phone.country"], ["+44 7700 900123", "phone.country"],
    ["0112345678", "phone.not_mobile"], ["05012345678", "phone.too_long"],
    ["05o1234567", "phone.format"], ["+9675", "phone.country"],
    ["920033360", "phone.not_mobile"], ["9200 33360", "phone.not_mobile"],
    ["966920033360", "phone.not_mobile"], ["+966 9200 33360", "phone.not_mobile"],
    ["8001244444", "phone.not_mobile"], ["800 124 4444", "phone.not_mobile"],
    ["+966 11 234 5678", "phone.not_mobile"], ["00966112345678", "phone.not_mobile"],
    ["92", "phone.country"], ["+92 300 1234567", "phone.country"],
    ["0092 300 1234567", "phone.country"]]) {
    r = mobile(inp);
    check(`mobile invalid ${JSON.stringify(inp)}`, [r.state, r.error_key], ["invalid", key]);
  }

  // VAT (business-and-money.md, arabic-ui.md fixture)
  r = vatNumber("300000000000003");
  check("vat shape", [r.ok, r.vat_group], [true, false]);
  check("vat group 11th digit", vatNumber("300000000010003").vat_group, true);
  check("vat bad last digit", vatNumber("300000000000004").error_key, "vat.format");
  check("vat 14 digits", vatNumber("30000000000003").error_key, "vat.format");

  // UNN / CR (shape only, length inferred)
  check("unn ok", unifiedNumber("7001234567").kind, "unn");
  check("unn 9 digits strict", unifiedNumber("700123456").error_key, "unn.format");
  check("unn 9 digits relaxed", unifiedNumber("700123456", { relaxLength: true }).ok, true);
  check("cr rejected by default", unifiedNumber("1010123456").ok, false);
  check("cr legacy accepted", unifiedNumber("1010123456", { acceptLegacyCr: true }).kind, "cr");

  // IBAN (SAMA examples)
  r = iban("SA0380000000608010167519");
  check("iban SAMA 1", [r.ok, r.bank_code, r.bank_en], [true, "80", "Al Rajhi Bank"]);
  r = iban("SA3915000999103143430001");
  check("iban SAMA 2", [r.ok, r.bank_code, r.bank_en], [true, "15", "Bank AlBilad"]);
  check("iban grouped", iban("SA03 8000 0000 6080 1016 7519").ok, true);
  check("iban lower + arabic digits", iban("sa٠٣80000000608010167519").ok, true);
  for (const [valid, alias] of [["SA9780000000000000000044", "SA0080000000000000000044"],
    ["SA9880000000000000000026", "SA0180000000000000000026"],
    ["SA0280000000000000000008", "SA9980000000000000000008"]]) {
    check(`iban canonical ${valid}`, iban(valid).ok, true);
    check(`iban noncanonical ${alias}`, iban(alias).error_key, "iban.checksum");
  }
  check("iban corrupted", iban("SA0380000000608010167518").error_key, "iban.checksum");
  check("iban length", iban("SA038000000060801016751").error_key, "iban.length");
  check("iban country", iban("GB0380000000608010167519").error_key, "iban.country");
  check("iban format", iban("SA03X0000000608010167519").error_key, "iban.format");

  // Amounts (business-and-money.md)
  check("amount 1234.5", parseAmount("1234.5").halalas, 123450n);
  check("amount 1,234.50", parseAmount("1,234.50").halalas, 123450n);
  check("amount arabic", parseAmount("١٬٢٣٤٫٥").halalas, 123450n);
  check("amount int", parseAmount("12").halalas, 1200n);
  check("amount big", parseAmount("90,071,992,547,409.93").halalas, 9007199254740993n);
  check("amount 1,5", parseAmount("1,5").error_key, "amount.grouping");
  check("amount 12,34,567", parseAmount("12,34,567").error_key, "amount.grouping");
  check("amount 3 decimals", parseAmount("1.234").error_key, "amount.decimals");
  check("amount arabic comma", parseAmount("1،5").error_key, "amount.format");
  check("amount negative", parseAmount("-5").error_key, "amount.format");

  // Shared adversarial vectors (identical in saudi_fields.py): explicit
  // whitespace set, U+202A-202E rejected before any stripping, amount bound.
  for (const inp of ["\ufeff1000000008", "\u00851000000008", "1000000008\u0085", "\u20071000000008\u202f"]) {
    check(`adv id ws ${JSON.stringify(inp)}`, nationalId(inp).ok, true);
  }
  for (const inp of ["\u001c1000000008", "\u202a1000000008", "\u202d1000000008", "1000000008\u202e"]) {
    check(`adv id format ${JSON.stringify(inp)}`, nationalId(inp).error_key, "id.format");
  }
  check("adv id undefined", nationalId(undefined).error_key, "id.required");
  for (const inp of ["0501234567\u0085", "\ufeff0501234567", "\u00a0050\u2007123\u202f4567"]) {
    check(`adv mobile ws ${JSON.stringify(inp)}`, mobile(inp).e164, "+966501234567");
  }
  for (const inp of ["\u202e0501234567", "\u202d0501234567", "\u202eجوال: 0501234567", "0501234567\u202c"]) {
    r = mobile(inp);
    check(`adv mobile override ${JSON.stringify(inp)}`, [r.state, r.error_key], ["invalid", "phone.format"]);
  }
  check("adv mobile undefined", mobile(undefined).error_key, "phone.required");
  check("adv vat override", vatNumber("\u202a300000000000003").error_key, "vat.format");
  check("adv unn override", unifiedNumber("\u202c7001234567").error_key, "unn.format");
  check("adv iban override", iban("\u202eSA0380000000608010167519").error_key, "iban.format");
  check("iban accepts lowercase ASCII", iban("sa0380000000608010167519").ok, true);
  check("iban rejects Unicode long s", iban("ſA0380000000608010167519").error_key, "iban.format");
  check("adv iban astral", iban("SA038000000060801016751\u{1d7cf}").error_key, "iban.format");
  check("adv amount 15 digits", parseAmount("9".repeat(15)).halalas, 99999999999999900n);
  for (const inp of ["1" + "0".repeat(15), "1,000,000,000,000,000", "1".repeat(4301), "0".repeat(16)]) {
    check(`adv amount too long ${inp.length}`, parseAmount(inp).error_key, "amount.too_long");
  }
  check("adv amount ws", parseAmount("\ufeff12\u0085").halalas, 1200n);
  check("adv amount override", parseAmount("\u202e12").error_key, "amount.format");
  check("adv search ws split", arabicSearchNormalize("والمدينة\u0085بالرياض", { lightStem: true }), "مدينه رياض");
  check("adv search undefined", arabicSearchNormalize(undefined), "");
  for (const ymd of [[2026.5, 10, 24], [2026, 10.5, 24], [2026, 10, 24.5], [true, 1, 1], ["2026", 10, 24], [10000, 1, 1], [2026, 13, 1]]) {
    check(`adv hijri invalid ${JSON.stringify(ymd)}`, gregorianToHijri(...ymd).error_key, "date.invalid");
  }

  // Search normaliser (search-and-discovery.md)
  check("search mecca", arabicSearchNormalize("مكة"), arabicSearchNormalize("مكه"));
  check("search alef/tashkeel", arabicSearchNormalize("إِسْلامـــيّة"), "اسلاميه");
  check("search ya", arabicSearchNormalize("مستشفى"), "مستشفي");
  check("search persian ya/kaf", arabicSearchNormalize("کتابی"), "كتابي");
  check("search hamza fold", arabicSearchNormalize("مسؤول بيئة"), "مسوول بييه");
  check("search hamza kept", arabicSearchNormalize("مسؤول", { foldHamza: false }), "مسؤول");
  check("search latin+digits", arabicSearchNormalize("‏iPhone ١٦"), "iphone 16");
  check("search stem", arabicSearchNormalize("والمدينة بالرياض", { lightStem: true }), "مدينه رياض");
  check("search stem short", arabicSearchNormalize("باب", { lightStem: true }), "باب");
  for (const [inp, wantStem] of [["فندق", "فندق"], ["بطاقة", "بطاقه"], ["وزارة", "وزاره"], ["فيصل", "فيصل"],
    ["لبنان", "لبنان"], ["كتاب", "كتاب"], ["الفندق", "فندق"], ["للمدينة", "مدينه"],
    ["كالعادة", "عاده"], ["فالبيت", "بيت"], ["وبالرياض", "رياض"], ["وللمدينة", "مدينه"],
    ["والد", "والد"], ["بالغ", "بالغ"], ["الله", "الله"], ["لله", "لله"]]) {
    check(`search stem ${inp}`, arabicSearchNormalize(inp, { lightStem: true }), wantStem);
  }

  // Licence plates (license-plates.md checklist) - same vectors as the Python twin
  for (const [inp, latin, arabic] of [["ابح", "JBA", "ابح"], ["jba", "JBA", "ابح"], ["ص و ل", "LUX", "صول"],
    ["LUX", "LUX", "صول"], ["أبة", "HBA", "ابه"], ["إبي", "VBA", "ابى"],
    ["مق", "GZ", "مق"], ["هـ", "H", "ه"], ["‏ا-ب ح‎", "JBA", "ابح"]]) {
    const r = plateLetters(inp);
    check(`plate letters ${inp}`, [r.ok, r.latin, r.arabic], [true, latin, arabic]);
  }
  for (const [inp, key, sug] of [["ابج", "plate.unused_letter", { char: "ج", arabic: "ح", latin: "J" }],
    ["ززز", "plate.unused_letter", { char: "ز", arabic: "ر", latin: "R" }],
    ["ABM", "plate.unused_letter", { char: "M", arabic: "م", latin: "Z" }],
    ["ABC", "plate.unused_letter", { char: "C", arabic: null, latin: null }],
    ["اB", "plate.mixed_script", null], ["", "plate.required", null],
    ["AB1", "plate.digits_in_letters", null], ["اب٣", "plate.digits_in_letters", null],
    ["ABDJ", "plate.letters_length", null], ["ابء", "plate.format", null],
    ["AÉ", "plate.format", null], ["‮ABJ", "plate.format", null]]) {
    const r = plateLetters(inp);
    check(`plate letters invalid ${inp}`, [r.ok, r.error_key, r.suggestion], [false, key, sug]);
  }
  for (const [inp, digits, number] of [["٣٦٩٠", "3690", 3690], ["۳۶۹۰", "3690", 3690], ["3690", "3690", 3690],
    ["0528", "0528", 528], ["528", "528", 528], ["7", "7", 7]]) {
    const r = plateDigits(inp);
    check(`plate digits ${inp}`, [r.ok, r.digits, r.number], [true, digits, number]);
  }
  for (const [inp, key] of [["12345", "plate.digits_format"], ["0000", "plate.digits_zero"], ["0", "plate.digits_zero"],
    ["", "plate.digits_required"], ["12a", "plate.digits_format"]]) {
    check(`plate digits invalid ${inp}`, plateDigits(inp).error_key, key);
  }
  for (const inp of ["0528 LUX", "ص و ل ٠٥٢٨", "LUX-0528", "lux528", "٠٥٢٨ صول"]) {
    const r = parsePlate(inp);
    check(`plate parse ${inp}`, [r.ok, r.canonical, r.latin, r.arabic, r.number], [true, "LUX-528", "LUX", "صول", 528]);
  }
  check("plate parse JBA-3690", parsePlate("JBA-3690").canonical, "JBA-3690");
  for (const [inp, key] of [["", "plate.required"], ["LUX", "plate.format"], ["0528", "plate.format"],
    ["LUX 0528 A", "plate.format"], ["ABM 12", "plate.unused_letter"],
    ["ABJ 12345", "plate.digits_format"], ["ABJ 0000", "plate.digits_zero"],
    ["‮ABJ 12", "plate.format"]]) {
    check(`plate parse invalid ${inp}`, parsePlate(inp).error_key, key);
  }

  // Hijri (calendar-time.md): 19 October 2026 = 8 Jumada I 1448
  check("hijri calendar resolved", HIJRI_FMT.resolvedOptions().calendar, "islamic-umalqura");
  check("hijri 2026-10-19", gregorianToHijri(2026, 10, 19).hijri, { year: 1448, month: 5, day: 8 });
  check("hijri today 2026-10-24", gregorianToHijri(2026, 10, 24).hijri, { year: 1448, month: 5, day: 13 });
  check("hijri invalid date", gregorianToHijri(2026, 2, 30).error_key, "date.invalid");
  check("hijri below ICU bound", gregorianToHijri(1850, 1, 1).error_key, "date.hijri_out_of_range");
  check("hijri above ICU bound", gregorianToHijri(2200, 1, 1).error_key, "date.hijri_out_of_range");
  check("hijri hijridate bounds", gregorianToHijri(1900, 1, 1, { minYear: 1343, maxYear: 1500 }).error_key, "date.hijri_out_of_range");

  console.log(`saudi-fields.mjs: ${passed} passed, ${failed} failed (node ${process.version}, ICU ${process.versions.icu})`);
  return failed ? 1 : 0;
}

// ---------------------------------------------------------------------------
// Command line (one value -> one JSON object; same output as the Python twin)
// ---------------------------------------------------------------------------

const PROG = "node scripts/saudi-fields.mjs";

// field -> [description, allowed flags, example arguments]
const CLI_FIELDS = {
  "national-id": ["National ID / Iqama, 10 digits", ["--citizen-only"], "1000000008"],
  "mobile": ["Saudi mobile -> E.164; partial counts as invalid", [], "'050 123 4567'"],
  "vat": ["VAT registration number, 15 digits", [], "300000000000003"],
  "unified-number": ["Unified National Number, 7 + 9 digits", ["--legacy-cr", "--relax-length"], "7001234567"],
  "iban": ["Saudi IBAN, SA + 22 characters", [], "'SA03 8000 0000 6080 1016 7519'"],
  "amount": ["SAR amount -> halalas (a string)", [], "'1,234.50'"],
  "search": ["Arabic search normalisation", ["--stem", "--keep-hamza"], "'والمدينة بالرياض' --stem"],
  "digits": ["Arabic-Indic/Persian digits -> ASCII", ["--strip-spaces-dashes"], "'٠٥٠ ١٢٣ ٤٥٦٧' --strip-spaces-dashes"],
  "hijri": ["Gregorian YYYY-MM-DD -> Umm al-Qura", [], "2026-10-19"],
  "plate": ["Licence plate, letters + 1-4 digits, either script", [], "'ص و ل ٠٥٢٨'"],
};

function usage(prog) {
  const lines = [
    `usage: ${prog} <field> <value> [--flags]`,
    `       ${prog} --test | --help`,
    "",
    "Validates or normalises one value. Prints the result as one JSON object",
    "on stdout; usage errors go to stderr. search and digits print",
    '{"ok":true,"value":"..."}; amount prints halalas as a string.',
    "",
    "fields:",
  ];
  for (const [name, [desc, flags]] of Object.entries(CLI_FIELDS)) {
    lines.push(`  ${name.padEnd(15)} ${desc}` + (flags.length ? `  [${flags.join(" ")}]` : ""));
  }
  lines.push("", "examples:");
  for (const [name, [, , ex]] of Object.entries(CLI_FIELDS)) lines.push(`  ${prog} ${name} ${ex}`);
  lines.push(
    "",
    "exit codes:",
    "  0  valid / ok (national-id with the soft id.checksum warning is 0)",
    "  1  invalid value: ok is false, see error_key (also date.converter_missing)",
    "  2  usage error: unknown field or flag, missing value",
  );
  return lines.join("\n") + "\n";
}

function cliRun(field, value, flags) {
  switch (field) {
    case "national-id": return nationalId(value, { citizenOnly: flags.has("--citizen-only") });
    case "mobile": return mobile(value);
    case "vat": return vatNumber(value);
    case "unified-number":
      return unifiedNumber(value, { acceptLegacyCr: flags.has("--legacy-cr"), relaxLength: flags.has("--relax-length") });
    case "iban": return iban(value);
    case "amount": {
      const out = parseAmount(value);
      if (out.halalas !== null) out.halalas = out.halalas.toString(); // BigInt -> string
      return out;
    }
    case "search":
      return { ok: true, value: arabicSearchNormalize(value, { foldHamza: !flags.has("--keep-hamza"), lightStem: flags.has("--stem") }) };
    case "digits": return { ok: true, value: normalizeDigits(value, flags.has("--strip-spaces-dashes")) };
    case "plate": return parsePlate(value);
    default: {
      // hijri: strict YYYY-MM-DD (any digit set, outer whitespace trimmed)
      const s = stripWs(normalizeDigits(value));
      if (!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(s)) return { ok: false, error_key: "date.invalid", hijri: null };
      return gregorianToHijri(Number(s.slice(0, 4)), Number(s.slice(5, 7)), Number(s.slice(8, 10)));
    }
  }
}

export function main(argv) {
  const out = (t) => process.stdout.write(t);
  const err = (t) => process.stderr.write(t);
  if (argv.length === 0) { err(usage(PROG)); return 2; }
  if (argv[0] === "--test") return selfTest();
  if (argv[0] === "-h" || argv[0] === "--help") { out(usage(PROG)); return 0; }
  const field = argv[0];
  if (!Object.hasOwn(CLI_FIELDS, field)) { err(`error: unknown field ${JSON.stringify(field)}\n\n` + usage(PROG)); return 2; }
  if (argv.length < 2) { err(`error: missing value for ${field}\n\n` + usage(PROG)); return 2; }
  const [value, ...flags] = argv.slice(1);
  if (flags.includes("-h") || flags.includes("--help")) { out(usage(PROG)); return 0; }
  const allowed = CLI_FIELDS[field][1];
  for (const f of flags) {
    if (!allowed.includes(f)) {
      err(`error: unknown flag ${JSON.stringify(f)} for ${field}` +
        (allowed.length ? ` (allowed: ${allowed.join(" ")})` : " (takes no flags)") + "\n");
      return 2;
    }
  }
  const result = cliRun(field, value, new Set(flags));
  out(JSON.stringify(result) + "\n");
  return result.ok ? 0 : 1;
}

// Run the CLI only when executed directly, not when imported. No top-level
// await, so require() of this module keeps working in Node.
if (typeof process !== "undefined" && process.argv?.[1]) {
  Promise.all([import("node:fs"), import("node:url")]).then(([{ realpathSync }, { fileURLToPath }]) => {
    let isMain = false;
    try {
      isMain = realpathSync(process.argv[1]) === realpathSync(fileURLToPath(import.meta.url));
    } catch {
      isMain = false;
    }
    if (isMain) process.exitCode = main(process.argv.slice(2));
  });
}
