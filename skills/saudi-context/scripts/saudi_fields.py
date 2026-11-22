#!/usr/bin/env python3
"""Saudi form-field normalisers and shape validators (reference implementation).

Stdlib only. Twin of saudi-fields.mjs; both must return the same results.
Run the self-test with:  python3 -I -B scripts/saudi_fields.py --test
Validate one value:      python3 -I -B scripts/saudi_fields.py <field> <value> [--flags]
                         (--help lists fields, flags and exit codes)

Implements:
  references/localization/forms-and-fields.md       (cross-field rules, Wiring: message keys)
  references/localization/fields/identity.md         (national_id)
  references/localization/fields/contact-and-address.md (mobile)
  references/localization/fields/business-and-money.md  (vat_number, unified_number, iban, parse_amount)
  references/localization/search-and-discovery.md    (arabic_search_normalize)
  references/localization/arabic-ui.md               (normalize_digits)
  references/core/calendar-time.md                   (gregorian_to_hijri, optional hijridate)
  references/localization/license-plates.md          (plate_letters, plate_digits, parse_plate)

Validation proves SHAPE ONLY. Shape validation is not identity verification:
identity, account ownership and registration are confirmed by the issuer
(Absher, Yakeen/Nafath, SPL, the bank, ZATCA) through a backend.

Validators return message keys (e.g. "id.checksum"), never user-facing text;
the UI looks up the text for the current language (forms-and-fields.md, Wiring).

Patterns use [0-9] with re.fullmatch: in Python, \\d is Unicode-aware and $
matches before a trailing newline (forms-and-fields.md, Core knowledge).
"""

from __future__ import annotations

import re
from datetime import date
import sys
import unicodedata
from typing import Any, Optional, TypedDict

# --------------------------------------------------------------------------
# Digits, bidi marks, separators (arabic-ui.md Defaults; forms-and-fields.md)
# --------------------------------------------------------------------------

# Arabic-Indic U+0660-0669 and Persian (Extended Arabic-Indic) U+06F0-06F9 -> ASCII.
_DIGITS = {0x0660 + i: ord("0") + i for i in range(10)}
_DIGITS.update({0x06F0 + i: ord("0") + i for i in range(10)})

# Bidi marks a paste may carry: LRM, RLM, ALM, LRI, RLI, FSI, PDI.
# U+202A-202E (embeddings/overrides) are deliberately NOT stripped: unexpected
# controls in identifiers are treated as spoofing (arabic-ui.md) and fail shape.
_BIDI = {cp: None for cp in (0x200E, 0x200F, 0x061C, 0x2066, 0x2067, 0x2068, 0x2069)}

# One explicit whitespace set, identical in both twins (Python \s / str.strip()
# and JS \s / trim() disagree, e.g. on U+FEFF, U+0085 and U+001C-001F).
# Listed one by one on purpose: no range may touch U+202A-202E.
WHITESPACE_CODEPOINTS = (
    0x0009, 0x000A, 0x000B, 0x000C, 0x000D, 0x0020, 0x0085, 0x00A0, 0x1680,
    0x2000, 0x2001, 0x2002, 0x2003, 0x2004, 0x2005, 0x2006, 0x2007, 0x2008,
    0x2009, 0x200A, 0x2028, 0x2029, 0x202F, 0x205F, 0x3000, 0xFEFF,
)
WHITESPACE = "".join(chr(cp) for cp in WHITESPACE_CODEPOINTS)
_WS_CLASS = "".join(f"\\u{cp:04x}" for cp in WHITESPACE_CODEPOINTS)
_WS_RE = re.compile(f"[{_WS_CLASS}]+")
# Dash-like characters: hyphen-minus, U+2010-2015, U+2212.
_DASH_CLASS = "\\-\\u2010-\\u2015\\u2212"

# Embedding/override controls U+202A-202E: checked on the RAW value, before any
# normalisation or label stripping, and rejected as spoofing (arabic-ui.md).
_BIDI_OVERRIDE_RE = re.compile("[\\u202a-\\u202e]")

# Whitespace and dash-like characters, removed only where the field rules say
# spaces/dashes are accepted (IDs, phones, IBAN, VAT, UNN).
_SPACE_DASH_RE = re.compile(f"[{_WS_CLASS}{_DASH_CLASS}]+")


def _text(value: Any) -> str:
    """None -> "" (so it gets the *.required key); anything else -> str()."""
    return "" if value is None else str(value)


def _has_bidi_override(value: Any) -> bool:
    return bool(_BIDI_OVERRIDE_RE.search(_text(value)))


def _strip_ws(s: str) -> str:
    return s.strip(WHITESPACE)


def normalize_digits(value: str, strip_spaces_dashes: bool = False) -> str:
    """Map Arabic-Indic and Persian digits to ASCII and strip bidi marks.

    With strip_spaces_dashes=True, also remove whitespace and dashes
    (identity.md: "Accept spaces, dashes, Arabic-Indic and Persian digits and
    pasted bidi marks").
    """
    s = _text(value).translate(_DIGITS).translate(_BIDI)
    if strip_spaces_dashes:
        s = _SPACE_DASH_RE.sub("", s)
    return s


def _res(ok: bool, error_key: Optional[str] = None, **extra: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"ok": ok, "error_key": error_key}
    out.update(extra)
    return out


# --------------------------------------------------------------------------
# National ID / Iqama (identity.md; forms-and-fields.md "Check digits")
# --------------------------------------------------------------------------

def luhn_ok(digits: str) -> bool:
    """Plain Luhn mod 10 over an ASCII digit string."""
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = ord(ch) - 48
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


class NationalIdResult(TypedDict):
    ok: bool
    value: str
    kind: Optional[str]
    luhn_ok: Optional[bool]
    error_key: Optional[str]


def national_id(value: str, citizen_only: bool = False) -> NationalIdResult:
    """Validate a 10-digit MOI number for citizens (1...) and residents (2...).

    Shape: ^[12][0-9]{9}$ (SAMA Account Opening Rules, Appendix C).
    kind is derived from the first digit: 1 -> citizen, 2 -> resident.

    Luhn over the 10 digits is DE FACTO, NOT OFFICIAL: SAMA confirms a
    verification digit exists but the National Information Center does not
    publish the formula; plain Luhn comes from the community
    Saudi-ID-Validator. So a Luhn failure is a soft warning: ok stays True
    (shape valid), luhn_ok is False and error_key is "id.checksum" so the UI
    can show a calm "check the digits" message and keep an operator override.

    Visitors (3, 5), pilgrims (6) and entities (7) need their own path
    (passport / border number); they get "id.kind" here.
    """
    s = normalize_digits(value, strip_spaces_dashes=True)
    if _has_bidi_override(value):
        return {"ok": False, "value": s, "kind": None, "luhn_ok": None, "error_key": "id.format"}
    if s == "":
        return {"ok": False, "value": s, "kind": None, "luhn_ok": None, "error_key": "id.required"}
    if not re.fullmatch(r"[0-9]{10}", s):
        return {"ok": False, "value": s, "kind": None, "luhn_ok": None, "error_key": "id.format"}
    if s[0] not in "12":
        return {"ok": False, "value": s, "kind": None, "luhn_ok": None, "error_key": "id.kind"}
    kind = "citizen" if s[0] == "1" else "resident"
    if citizen_only and kind != "citizen":
        return {"ok": False, "value": s, "kind": kind, "luhn_ok": None, "error_key": "id.citizen_only"}
    lok = luhn_ok(s)
    # Soft key: shape is valid; the de facto checksum only warns.
    return {"ok": True, "value": s, "kind": kind, "luhn_ok": lok, "error_key": None if lok else "id.checksum"}


# --------------------------------------------------------------------------
# Mobile (contact-and-address.md; forms-and-fields.md "Dynamic inputs")
# --------------------------------------------------------------------------

# A pasted label such as "جوال: " or "Mobile -" before the number.
_LEADING_LABEL_RE = re.compile(r"^[^0-9+]*")
# Separators people type inside a number: whitespace, dashes, brackets, dots.
_PHONE_SEP_RE = re.compile(f"[{_WS_CLASS}{_DASH_CLASS}().]+")


def mobile(value: str) -> dict[str, Any]:
    """Normalise a Saudi mobile to E.164 +9665XXXXXXXX.

    Accepts 05..., 5..., 966..., +966..., 00966... and mixes such as
    "+966 05...", with Arabic-Indic/Persian digits, spaces, dashes, brackets,
    bidi marks and a leading pasted label. Validates "5" + 8 digits after
    stripping the country code and trunk 0; operator prefixes are not checked
    (numbers are portable).

    state:
      "partial"  - a valid start ("+", "0", "00", "9", "96", "05"...); hold the
                   error ("phone.incomplete") until blur.
      "complete" - e164 holds the stored form.
      "invalid"  - can no longer become valid (e.g. "95...", a foreign
                   country code, too many digits, stray characters).

    Saudi numbers that are not mobiles get "phone.not_mobile": landlines
    (011..., +966 11...), 800 toll-free and 920 unified numbers (920033360).
    A bare 920... is read as a Saudi unified number, not as +92 (Pakistan);
    "+92..." and "0092..." stay "phone.country".
    """
    def r(state: str, key: Optional[str], e164: Optional[str] = None) -> dict[str, Any]:
        return {"ok": state == "complete", "state": state, "e164": e164, "error_key": key}

    # Before label stripping, which would otherwise eat a leading U+202E.
    if _has_bidi_override(value):
        return r("invalid", "phone.format")
    s = normalize_digits(value)
    s = _LEADING_LABEL_RE.sub("", _strip_ws(s))
    s = _PHONE_SEP_RE.sub("", s)

    if s == "":
        return r("partial", "phone.required")
    # Extra characters make the field invalid (forms-and-fields.md "Keep every character").
    if not re.fullmatch(r"\+?[0-9]*", s):
        return r("invalid", "phone.format")

    if s.startswith("+"):
        intl = s[1:]
    elif s.startswith("00"):
        intl = s[2:]
    elif s.startswith("920"):
        # Saudi unified number (9200xxxxx), dialled without a country code.
        return r("invalid", "phone.not_mobile")
    elif s.startswith("9"):
        intl = s
    else:
        intl = None

    if intl is not None:
        if len(intl) < 3:
            # "+", "+9", "00", "009", "9", "96"
            return r("partial", "phone.incomplete") if "966".startswith(intl) else r("invalid", "phone.country")
        if not intl.startswith("966"):
            return r("invalid", "phone.country")
        national = intl[3:]
    else:
        national = s

    if national.startswith("0"):  # trunk 0 (also "+966 05...")
        national = national[1:]
    if national == "":
        return r("partial", "phone.incomplete")
    if national[0] != "5":
        return r("invalid", "phone.not_mobile")
    if len(national) < 9:
        return r("partial", "phone.incomplete")
    if len(national) > 9:
        return r("invalid", "phone.too_long")
    return r("complete", None, "+966" + national)


# --------------------------------------------------------------------------
# Business identifiers (business-and-money.md) - shape only, no checksum
# --------------------------------------------------------------------------

def vat_number(value: str) -> dict[str, Any]:
    """VAT registration number: ^3[0-9]{13}3$ (ZATCA BR-KSA-40 / BR-KSA-44).

    No check digit beyond the shape is published. An 11th digit "1" marks a
    VAT group (informational only).
    """
    s = normalize_digits(value, strip_spaces_dashes=True)
    if _has_bidi_override(value):
        return _res(False, "vat.format", value=s, vat_group=None)
    if s == "":
        return _res(False, "vat.required", value=s, vat_group=None)
    if not re.fullmatch(r"3[0-9]{13}3", s):
        return _res(False, "vat.format", value=s, vat_group=None)
    return _res(True, None, value=s, vat_group=s[10] == "1")


def unified_number(value: str, accept_legacy_cr: bool = False, relax_length: bool = False) -> dict[str, Any]:
    """Unified National Number: ^7[0-9]{9}$; no check digit is published.

    The 10-digit LENGTH IS INFERRED from secondary sources and samples (one
    Ministry of Commerce guide shows a 9-digit sample); relax_length=True also
    accepts 7 + 8 digits. accept_legacy_cr=True also accepts a legacy CR number
    ^[0-9]{10}$, kept as opaque digits (old prefixes such as 1010/4030 are not
    a location code).
    """
    s = normalize_digits(value, strip_spaces_dashes=True)
    if _has_bidi_override(value):
        return _res(False, "unn.format", value=s, kind=None)
    if s == "":
        return _res(False, "unn.required", value=s, kind=None)
    unn_re = r"7[0-9]{8,9}" if relax_length else r"7[0-9]{9}"
    if re.fullmatch(unn_re, s):
        return _res(True, None, value=s, kind="unn")
    if accept_legacy_cr and re.fullmatch(r"[0-9]{10}", s):
        return _res(True, None, value=s, kind="cr")
    return _res(False, "unn.format", value=s, kind=None)


# Bank codes: SECONDARY, not a SAMA list (SAMA publishes none). Codes 80 and
# 15 are corroborated by SAMA's IBAN examples; 40 and 50 are legacy codes of
# merged banks. Current Arabic names match SAMA's licensed-banks register (Oct 2026).
# Digital-bank codes are not publicly documented. Unknown code -> no name.
BANKS: dict[str, tuple[str, str]] = {
    "05": ("مصرف الإنماء", "Alinma Bank"),
    "10": ("البنك الأهلي السعودي", "Saudi National Bank"),
    "15": ("بنك البلاد", "Bank AlBilad"),
    "20": ("بنك الرياض", "Riyad Bank"),
    "30": ("البنك العربي الوطني", "Arab National Bank"),
    "40": ("البنك الأهلي السعودي (سابقًا سامبا)", "Saudi National Bank (formerly Samba)"),
    "45": ("البنك السعودي الأول", "Saudi Awwal Bank"),
    "50": ("البنك السعودي الأول (سابقًا البنك الأول)", "Saudi Awwal Bank (formerly Alawwal Bank)"),
    "55": ("البنك السعودي الفرنسي", "Banque Saudi Fransi"),
    "60": ("بنك الجزيرة", "Bank AlJazira"),
    "65": ("البنك السعودي للاستثمار", "Saudi Investment Bank"),
    "80": ("مصرف الراجحي", "Al Rajhi Bank"),
    "90": ("بنك الخليج الدولي - السعودية", "Gulf International Bank Saudi Arabia"),
    "95": ("بنك الإمارات دبي الوطني", "Emirates NBD"),
}


def _mod97(s: str) -> int:
    rearranged = s[4:] + s[:4]
    numeric = "".join(str(int(c, 36)) for c in rearranged)
    return int(numeric) % 97


def iban(value: str) -> dict[str, Any]:
    """Saudi IBAN: 24 chars, ^SA[0-9]{4}[A-Z0-9]{18}$, ISO 13616 mod-97 == 1.

    Layout SA + 2 check digits + 2-digit bank code + 18 account characters
    (ISO/SWIFT registry, secondary). A mod-97-valid IBAN is still unconfirmed:
    account ownership is confirmed by the bank.
    """
    normalized = normalize_digits(value, strip_spaces_dashes=True)
    s = normalized.upper()
    base = {"value": s, "bank_code": None, "bank_ar": None, "bank_en": None}
    if _has_bidi_override(value):
        return _res(False, "iban.format", **base)
    if s == "":
        return _res(False, "iban.required", **base)
    if not s.startswith("SA"):
        return _res(False, "iban.country", **base)
    if len(s) != 24:
        return _res(False, "iban.length", **base)
    if not re.fullmatch(r"SA[0-9]{4}[A-Z0-9]{18}", s):
        return _res(False, "iban.format", **base)
    if not normalized.isascii():
        return _res(False, "iban.format", **base)
    # Remainder alone accepts 00/01/99 aliases of canonical 97/98/02.
    expected_check = f"{98 - _mod97('SA00' + s[4:]):02d}"
    if s[2:4] != expected_check:
        return _res(False, "iban.checksum", **base)
    code = s[4:6]
    ar, en = BANKS.get(code, (None, None))
    return _res(True, None, value=s, bank_code=code, bank_ar=ar, bank_en=en)


# --------------------------------------------------------------------------
# Amounts (business-and-money.md "Amount input")
# --------------------------------------------------------------------------

# At most 15 integer digits (< 10^15 SAR): the halala value stays below 10^17,
# inside signed 64-bit / SQL bigint, and Python never hits its int() digit
# limit. JS still needs BigInt (10^17 > 2^53). Leading zeros count.
AMOUNT_MAX_INT_DIGITS = 15

_AMOUNT_RE = re.compile(r"(?P<int>[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.(?P<frac>[0-9]+))?")


def parse_amount(value: str) -> dict[str, Any]:
    """Parse an amount to integer halalas (1 SAR = 100 halalas), never via float.

    Accepts 1234.5, 1,234.50 and ١٬٢٣٤٫٥ (U+066C thousands, U+066B decimal).
    Grouping only in valid positions (rejects 1,5); at most 2 decimals.
    The Arabic comma U+060C is punctuation, not a separator, and is rejected.
    Not specified by the reference, so rejected here: a sign, a leading ".5",
    a trailing ".", and spaces as group separators. Unit prices and quantities
    (more decimals, ZATCA) need a different parser at their own scale.
    """
    if _has_bidi_override(value):
        return _res(False, "amount.format", halalas=None)
    s = _strip_ws(normalize_digits(value)).replace("٬", ",").replace("٫", ".")
    if s == "":
        return _res(False, "amount.required", halalas=None)
    m = _AMOUNT_RE.fullmatch(s)
    if not m:
        key = "amount.grouping" if re.fullmatch(r"[0-9,]+(?:\.[0-9]*)?", s) and "," in s else "amount.format"
        return _res(False, key, halalas=None)
    frac = m.group("frac") or ""
    if len(frac) > 2:
        return _res(False, "amount.decimals", halalas=None)
    whole = m.group("int").replace(",", "")
    if len(whole) > AMOUNT_MAX_INT_DIGITS:
        return _res(False, "amount.too_long", halalas=None)
    return _res(True, None, halalas=int(whole) * 100 + int(frac.ljust(2, "0")))


# --------------------------------------------------------------------------
# Arabic search normaliser (search-and-discovery.md) - index and query only
# --------------------------------------------------------------------------

_TASHKEEL_RE = re.compile(r"[ً-ْٰـ]")
_FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ی": "ي", "ک": "ك", "ة": "ه", "ؤ": "و", "ئ": "ي"})
_FOLD_NO_HAMZA = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ی": "ي", "ک": "ك", "ة": "ه"})
# "Long enough" is not defined by the reference; this minimum is a choice.
STEM_MIN_REMAINDER = 3


# Longest first; the first prefix that matches is the only one tried. A bare
# letter (و ف ب ك ل) is never stripped unless «ال» follows it, so roots such as
# فندق، بطاقة، وزارة، فيصل، لبنان keep their first letter. ل + ال is written «لل».
_STEM_PREFIX_RE = re.compile("^(?:[وف]?[بك]ال|[وف]?لل|[وف]ال|ال)")


def _light_stem(token: str) -> str:
    m = _STEM_PREFIX_RE.match(token)
    # The remainder rule applies to the whole prefix; if it fails, strip nothing.
    if m and len(token) - m.end() >= STEM_MIN_REMAINDER:
        return token[m.end():]
    return token


def arabic_search_normalize(text: str, fold_hamza: bool = True, light_stem: bool = False) -> str:
    """Fold spelling variants for matching. Apply to the index and the query
    ONLY; never write the result back to the record.

    1. Unicode NFKC; digits to ASCII.
    2. Remove tashkeel (U+064B-U+0652, U+0670) and tatweel (U+0640).
    3. Fold أ إ آ ٱ -> ا; ى ی -> ي; ک -> ك; ة -> ه; ؤ -> و and ئ -> ي
       (fold_hamza=False keeps ؤ/ئ, for a second, more precise field).
    4. Lowercase Latin; strip bidi marks.
    5. Optional light stemming: strip one leading prefix, longest first:
       «وبال/فبال/وكال/فكال/بال/كال», «ولل/فلل/لل», «وال/فال», «ال», only when
       at least STEM_MIN_REMAINDER letters remain (else strip nothing). A lone
       و ف ب ك ل is never stripped. Don't use it for names.
    """
    s = unicodedata.normalize("NFKC", _text(text))
    s = normalize_digits(s)  # also strips bidi marks (step 4), harmless here
    s = _TASHKEEL_RE.sub("", s)
    s = s.translate(_FOLD if fold_hamza else _FOLD_NO_HAMZA)
    s = s.lower().translate(_BIDI)
    if light_stem:
        s = " ".join(_light_stem(t) for t in _WS_RE.split(s) if t)
    return s


# --------------------------------------------------------------------------
# Licence plates (license-plates.md) - letters, digits, whole pasted plate
# --------------------------------------------------------------------------

# The 17 plate letters: Arabic -> printed Latin twin (secondary-only table).
PLATE_AR_TO_LATIN = {
    "ا": "A", "ب": "B", "ح": "J", "د": "D", "ر": "R", "س": "S", "ص": "X", "ط": "T", "ع": "E",
    "ق": "G", "ك": "K", "ل": "L", "م": "Z", "ن": "N", "ه": "H", "و": "U", "ى": "V",
}
PLATE_LATIN_TO_AR = {v: k for k, v in PLATE_AR_TO_LATIN.items()}
# Variants fold onto the base letter (stored as the base).
_PLATE_AR_VARIANTS = {"أ": "ا", "إ": "ا", "آ": "ا", "ة": "ه", "ھ": "ه", "ي": "ى", "ئ": "ى", "ی": "ى", "ک": "ك"}
# Unused letters -> suggested kept letter (same shape, other dots). Latin: only
# M (م = Z) and Q (ق = G) have a suggestion; C F I O P W Y get none.
_PLATE_AR_UNUSED = {"ت": "ب", "ث": "ب", "ج": "ح", "خ": "ح", "ذ": "د", "ز": "ر", "ش": "س",
                    "ض": "ص", "ظ": "ط", "غ": "ع", "ف": "ق"}
_PLATE_LATIN_UNUSED = {"C": None, "F": None, "I": None, "M": "Z", "O": None, "P": None,
                       "Q": "G", "W": None, "Y": None}
_TATWEEL = "ـ"


def _plate_suggestion(char: str, arabic: Optional[str], latin: Optional[str]) -> dict[str, Any]:
    return {"char": char, "arabic": arabic, "latin": latin}


def plate_letters(value: str) -> dict[str, Any]:
    """Plate letters typed in ONE script -> both scripts, with the reversal.

    Arabic is taken in reading order (the logical string, right to left on
    screen); the Latin result is the printed row, left to right. Each letter
    is mapped AND the sequence is reversed: "ابح" -> "JBA", "JBA" -> "ابح".
    Accepts 1-3 letters (motorcycles have 1-2); require 3 per plate type in
    the caller. Spaces, dashes, tatweel and bidi marks are ignored.

    Error keys: plate.required, plate.format, plate.digits_in_letters,
    plate.mixed_script, plate.unused_letter (with suggestion, which may carry
    null arabic/latin when no kept letter is close), plate.letters_length.
    """
    def r(key: Optional[str], latin: Optional[str] = None, arabic: Optional[str] = None,
          suggestion: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        return {"ok": key is None, "error_key": key, "latin": latin, "arabic": arabic,
                "suggestion": suggestion}

    if _has_bidi_override(value):
        return r("plate.format")
    s = _SPACE_DASH_RE.sub("", normalize_digits(value)).replace(_TATWEEL, "")
    if s == "":
        return r("plate.required")
    if re.search("[0-9]", s):
        return r("plate.digits_in_letters")
    is_latin = [bool(re.fullmatch("[A-Za-z]", c)) for c in s]
    is_arabic = ["؀" <= c <= "ۿ" for c in s]
    if not all(a or b for a, b in zip(is_latin, is_arabic)):
        return r("plate.format")
    if any(is_latin) and any(is_arabic):
        return r("plate.mixed_script")

    if all(is_latin):
        latin = s.upper()
        for c in latin:
            if c in _PLATE_LATIN_UNUSED:
                to = _PLATE_LATIN_UNUSED[c]
                return r("plate.unused_letter", suggestion=_plate_suggestion(
                    c, PLATE_LATIN_TO_AR[to] if to else None, to))
        if not 1 <= len(latin) <= 3:
            return r("plate.letters_length")
        return r(None, latin, "".join(PLATE_LATIN_TO_AR[c] for c in reversed(latin)))

    arabic = "".join(_PLATE_AR_VARIANTS.get(c, c) for c in s)
    for c in arabic:
        if c in _PLATE_AR_UNUSED:
            to = _PLATE_AR_UNUSED[c]
            return r("plate.unused_letter", suggestion=_plate_suggestion(c, to, PLATE_AR_TO_LATIN[to]))
        if c not in PLATE_AR_TO_LATIN:
            return r("plate.format")
    if not 1 <= len(arabic) <= 3:
        return r("plate.letters_length")
    return r(None, "".join(PLATE_AR_TO_LATIN[c] for c in reversed(arabic)), arabic)


def plate_digits(value: str) -> dict[str, Any]:
    """Plate digits: 1-4, any digit set. Keeps the digits as entered (ASCII)
    for display and returns the unpadded integer for matching ("0528" -> 528).

    Error keys: plate.digits_required, plate.digits_format (non-digit or more
    than 4), plate.digits_zero (no plate numbered 0 is known).
    """
    def r(key: Optional[str], digits: Optional[str] = None, number: Optional[int] = None) -> dict[str, Any]:
        return {"ok": key is None, "error_key": key, "digits": digits, "number": number}

    if _has_bidi_override(value):
        return r("plate.digits_format")
    s = _SPACE_DASH_RE.sub("", normalize_digits(value))
    if s == "":
        return r("plate.digits_required")
    if not re.fullmatch("[0-9]{1,4}", s):
        return r("plate.digits_format")
    if int(s) == 0:
        return r("plate.digits_zero")
    return r(None, s, int(s))


def parse_plate(value: str) -> dict[str, Any]:
    """A whole plate pasted or searched as one string, digits before or after
    the letters: "JBA-3690", "0528 LUX", "ص و ل ٠٥٢٨".

    Returns latin, arabic, digits (as entered), number and canonical, the
    type-free key "LUX-528" (Latin letters + unpadded number). Prefix the
    plate type yourself for dedup ("private:LUX-528"). The first error wins,
    letters before digits; plate.format if it is not letters + digits.
    """
    def r(key: Optional[str], letters: Optional[dict[str, Any]] = None,
          digits: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        ok = key is None
        return {
            "ok": ok, "error_key": key,
            "latin": letters["latin"] if ok else None,
            "arabic": letters["arabic"] if ok else None,
            "digits": digits["digits"] if ok else None,
            "number": digits["number"] if ok else None,
            "canonical": f"{letters['latin']}-{digits['number']}" if ok else None,
            "suggestion": letters["suggestion"] if letters else None,
        }

    if _has_bidi_override(value):
        return r("plate.format")
    s = _SPACE_DASH_RE.sub("", normalize_digits(value))
    if s == "":
        return r("plate.required")
    m = re.fullmatch("([0-9]+)([^0-9]+)|([^0-9]+)([0-9]+)", s)
    if not m:
        return r("plate.format")
    letters = plate_letters(m.group(2) or m.group(3))
    digits = plate_digits(m.group(1) or m.group(4))
    if not letters["ok"]:
        return r(letters["error_key"], letters)
    if not digits["ok"]:
        return r(digits["error_key"], letters, digits)
    return r(None, letters, digits)


# --------------------------------------------------------------------------
# Hijri (calendar-time.md "Hijri implementation") - optional hijridate
# --------------------------------------------------------------------------

# hijridate bounds: 1343-01-01 to 1500-12-30 AH (1924-08-01 to 2077-11-16).
# ICU (the .mjs twin) covers 1300-1600 AH but uses a different table. Pin one
# converter/table for canonical dates; shared bounds do not ensure parity.
# A pipeline using both must at least reject outside 1343-1500 AH.
HIJRIDATE_MIN_YEAR = 1343
HIJRIDATE_MAX_YEAR = 1500

try:  # optional dependency; skipped when not installed
    from hijridate import Gregorian as _Gregorian  # type: ignore
except ImportError:  # pragma: no cover
    _Gregorian = None


def gregorian_to_hijri(year: int, month: int, day: int) -> dict[str, Any]:
    """Gregorian -> Umm al-Qura via hijridate, if installed.

    year, month and day must be integers (bool excluded; an integral float is
    accepted, as JS cannot tell 2026.0 from 2026), year 1-9999, month 1-12,
    day 1-31; anything else is "date.invalid" before any conversion.
    """
    parts = []
    for x in (year, month, day):
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            return _res(False, "date.invalid", hijri=None)
        if isinstance(x, float):
            if not x.is_integer():
                return _res(False, "date.invalid", hijri=None)
            x = int(x)
        parts.append(x)
    year, month, day = parts
    if not (1 <= year <= 9999 and 1 <= month <= 12 and 1 <= day <= 31):
        return _res(False, "date.invalid", hijri=None)
    try:
        date(year, month, day)
    except ValueError:
        return _res(False, "date.invalid", hijri=None)
    if _Gregorian is None:
        return _res(False, "date.converter_missing", hijri=None)
    try:
        h = _Gregorian(year, month, day).to_hijri()
    except OverflowError:
        return _res(False, "date.hijri_out_of_range", hijri=None)
    except ValueError:
        return _res(False, "date.invalid", hijri=None)
    if not HIJRIDATE_MIN_YEAR <= h.year <= HIJRIDATE_MAX_YEAR:
        return _res(False, "date.hijri_out_of_range", hijri=None)
    return _res(True, None, hijri={"year": h.year, "month": h.month, "day": h.day})


# --------------------------------------------------------------------------
# Self-test (vectors from the reference files)
# --------------------------------------------------------------------------

def _self_test() -> int:
    passed = failed = skipped = 0

    def check(name: str, got: Any, want: Any) -> None:
        nonlocal passed, failed
        if got == want:
            passed += 1
        else:
            failed += 1
            print(f"FAIL {name}: got {got!r}, want {want!r}")

    # Digits and bidi (arabic-ui.md, identity.md)
    check("digits arabic-indic", normalize_digits("٠١٢٣٤٥٦٧٨٩"), "0123456789")
    check("digits persian", normalize_digits("۰۱۲۳۴۵۶۷۸۹"), "0123456789")
    check("bidi strip", normalize_digits("‎⁨123⁩‏؜"), "123")
    check("spaces/dashes", normalize_digits("10 000-000 08", True), "1000000008")

    # National ID (identity.md vectors)
    r = national_id("1000000008")
    check("id luhn valid", (r["ok"], r["kind"], r["luhn_ok"], r["error_key"]), (True, "citizen", True, None))
    r = national_id("1000000000")
    check("id luhn invalid (soft)", (r["ok"], r["luhn_ok"], r["error_key"]), (True, False, "id.checksum"))
    check("id resident kind", national_id("2000000006")["kind"], "resident")
    check("id arabic-indic", national_id("١٠٠٠٠٠٠٠٠٨")["value"], "1000000008")
    check("id visitor -> kind", national_id("3000000004")["error_key"], "id.kind")
    check("id short", national_id("100000000")["error_key"], "id.format")
    check("id trailing newline", national_id("1000000008\n")["ok"], True)  # whitespace stripped
    check("id citizen only", national_id("2000000006", citizen_only=True)["error_key"], "id.citizen_only")
    check("id rtl override", national_id("‮1000000008")["error_key"], "id.format")

    # Mobile (contact-and-address.md, arabic-ui.md checklist)
    want = "+966501234567"
    for inp in ["0501234567", "501234567", "966501234567", "+966501234567", "00966501234567",
                "+966 0501234567", "+966 50 123 4567", "050-123-4567", "(050) 123 4567",
                "٠٥٠١٢٣٤٥٦٧", "۰۵۰۱۲۳۴۵۶۷", "‎+966 50 123 4567‏", "جوال: 0501234567"]:
        check(f"mobile {inp!r}", mobile(inp)["e164"], want)
    for inp in ["", "+", "0", "00", "9", "96", "05", "+966", "00966", "+9665", "050123"]:
        check(f"mobile partial {inp!r}", mobile(inp)["state"], "partial")
    for inp, key in [("95", "phone.country"), ("+44 7700 900123", "phone.country"),
                     ("0112345678", "phone.not_mobile"), ("05012345678", "phone.too_long"),
                     ("05o1234567", "phone.format"), ("+9675", "phone.country"),
                     ("920033360", "phone.not_mobile"), ("9200 33360", "phone.not_mobile"),
                     ("966920033360", "phone.not_mobile"), ("+966 9200 33360", "phone.not_mobile"),
                     ("8001244444", "phone.not_mobile"), ("800 124 4444", "phone.not_mobile"),
                     ("+966 11 234 5678", "phone.not_mobile"), ("00966112345678", "phone.not_mobile"),
                     ("92", "phone.country"), ("+92 300 1234567", "phone.country"),
                     ("0092 300 1234567", "phone.country")]:
        r = mobile(inp)
        check(f"mobile invalid {inp!r}", (r["state"], r["error_key"]), ("invalid", key))

    # VAT (business-and-money.md, arabic-ui.md fixture)
    r = vat_number("300000000000003")
    check("vat shape", (r["ok"], r["vat_group"]), (True, False))
    check("vat group 11th digit", vat_number("300000000010003")["vat_group"], True)
    check("vat bad last digit", vat_number("300000000000004")["error_key"], "vat.format")
    check("vat 14 digits", vat_number("30000000000003")["error_key"], "vat.format")

    # UNN / CR (shape only, length inferred)
    check("unn ok", unified_number("7001234567")["kind"], "unn")
    check("unn 9 digits strict", unified_number("700123456")["error_key"], "unn.format")
    check("unn 9 digits relaxed", unified_number("700123456", relax_length=True)["ok"], True)
    check("cr rejected by default", unified_number("1010123456")["ok"], False)
    check("cr legacy accepted", unified_number("1010123456", accept_legacy_cr=True)["kind"], "cr")

    # IBAN (SAMA examples)
    r = iban("SA0380000000608010167519")
    check("iban SAMA 1", (r["ok"], r["bank_code"], r["bank_en"]), (True, "80", "Al Rajhi Bank"))
    r = iban("SA3915000999103143430001")
    check("iban SAMA 2", (r["ok"], r["bank_code"], r["bank_en"]), (True, "15", "Bank AlBilad"))
    check("iban grouped", iban("SA03 8000 0000 6080 1016 7519")["ok"], True)
    check("iban lower + arabic digits", iban("sa٠٣80000000608010167519")["ok"], True)
    for valid, alias in [("SA9780000000000000000044", "SA0080000000000000000044"),
                         ("SA9880000000000000000026", "SA0180000000000000000026"),
                         ("SA0280000000000000000008", "SA9980000000000000000008")]:
        check(f"iban canonical {valid}", iban(valid)["ok"], True)
        check(f"iban noncanonical {alias}", iban(alias)["error_key"], "iban.checksum")
    check("iban corrupted", iban("SA0380000000608010167518")["error_key"], "iban.checksum")
    check("iban length", iban("SA038000000060801016751")["error_key"], "iban.length")
    check("iban country", iban("GB0380000000608010167519")["error_key"], "iban.country")
    check("iban format", iban("SA03X0000000608010167519")["error_key"], "iban.format")

    # Amounts (business-and-money.md)
    check("amount 1234.5", parse_amount("1234.5")["halalas"], 123450)
    check("amount 1,234.50", parse_amount("1,234.50")["halalas"], 123450)
    check("amount arabic", parse_amount("١٬٢٣٤٫٥")["halalas"], 123450)
    check("amount int", parse_amount("12")["halalas"], 1200)
    check("amount big", parse_amount("90,071,992,547,409.93")["halalas"], 9007199254740993)
    check("amount 1,5", parse_amount("1,5")["error_key"], "amount.grouping")
    check("amount 12,34,567", parse_amount("12,34,567")["error_key"], "amount.grouping")
    check("amount 3 decimals", parse_amount("1.234")["error_key"], "amount.decimals")
    check("amount arabic comma", parse_amount("1،5")["error_key"], "amount.format")
    check("amount negative", parse_amount("-5")["error_key"], "amount.format")

    # Shared adversarial vectors (identical in saudi-fields.mjs): explicit
    # whitespace set, U+202A-202E rejected before any stripping, amount bound.
    for inp in ["\ufeff1000000008", "\u00851000000008", "1000000008\u0085", "\u20071000000008\u202f"]:
        check(f"adv id ws {inp!r}", national_id(inp)["ok"], True)
    for inp in ["\u001c1000000008", "\u202a1000000008", "\u202d1000000008", "1000000008\u202e"]:
        check(f"adv id format {inp!r}", national_id(inp)["error_key"], "id.format")
    check("adv id None", national_id(None)["error_key"], "id.required")
    for inp in ["0501234567\u0085", "\ufeff0501234567", "\u00a0050\u2007123\u202f4567"]:
        check(f"adv mobile ws {inp!r}", mobile(inp)["e164"], "+966501234567")
    for inp in ["\u202e0501234567", "\u202d0501234567", "\u202eجوال: 0501234567", "0501234567\u202c"]:
        r = mobile(inp)
        check(f"adv mobile override {inp!r}", (r["state"], r["error_key"]), ("invalid", "phone.format"))
    check("adv mobile None", mobile(None)["error_key"], "phone.required")
    check("adv vat override", vat_number("\u202a300000000000003")["error_key"], "vat.format")
    check("adv unn override", unified_number("\u202c7001234567")["error_key"], "unn.format")
    check("adv iban override", iban("\u202eSA0380000000608010167519")["error_key"], "iban.format")
    check("iban accepts lowercase ASCII", iban("sa0380000000608010167519")["ok"], True)
    check("iban rejects Unicode long s", iban("ſA0380000000608010167519")["error_key"], "iban.format")
    check("adv iban astral", iban("SA038000000060801016751\U0001d7cf")["error_key"], "iban.format")
    check("adv amount 15 digits", parse_amount("9" * 15)["halalas"], 99999999999999900)
    for inp in ["1" + "0" * 15, "1,000,000,000,000,000", "1" * 4301, "0" * 16]:
        check(f"adv amount too long {len(inp)}", parse_amount(inp)["error_key"], "amount.too_long")
    check("adv amount ws", parse_amount("\ufeff12\u0085")["halalas"], 1200)
    check("adv amount override", parse_amount("\u202e12")["error_key"], "amount.format")
    check("adv search ws split", arabic_search_normalize("والمدينة\u0085بالرياض", light_stem=True), "مدينه رياض")
    check("adv search None", arabic_search_normalize(None), "")
    for ymd in [(2026.5, 10, 24), (2026, 10.5, 24), (2026, 10, 24.5), (True, 1, 1), ("2026", 10, 24), (10000, 1, 1), (2026, 13, 1)]:
        check(f"adv hijri invalid {ymd!r}", gregorian_to_hijri(*ymd)["error_key"], "date.invalid")

    # Calendar validity must not depend on the optional converter.
    for ymd in [(2026, 2, 30), (2025, 2, 29), (2026, 4, 31)]:
        check(f"hijri invalid calendar date {ymd!r}", gregorian_to_hijri(*ymd)["error_key"], "date.invalid")

    # Search normaliser (search-and-discovery.md)
    check("search mecca", arabic_search_normalize("مكة"), arabic_search_normalize("مكه"))
    check("search alef/tashkeel", arabic_search_normalize("إِسْلامـــيّة"), "اسلاميه")
    check("search ya", arabic_search_normalize("مستشفى"), "مستشفي")
    check("search persian ya/kaf", arabic_search_normalize("کتابی"), "كتابي")
    check("search hamza fold", arabic_search_normalize("مسؤول بيئة"), "مسوول بييه")
    check("search hamza kept", arabic_search_normalize("مسؤول", fold_hamza=False), "مسؤول")
    check("search latin+digits", arabic_search_normalize("‏iPhone ١٦"), "iphone 16")
    check("search stem", arabic_search_normalize("والمدينة بالرياض", light_stem=True), "مدينه رياض")
    check("search stem short", arabic_search_normalize("باب", light_stem=True), "باب")
    for inp, want_stem in [("فندق", "فندق"), ("بطاقة", "بطاقه"), ("وزارة", "وزاره"), ("فيصل", "فيصل"),
                           ("لبنان", "لبنان"), ("كتاب", "كتاب"), ("الفندق", "فندق"), ("للمدينة", "مدينه"),
                           ("كالعادة", "عاده"), ("فالبيت", "بيت"), ("وبالرياض", "رياض"), ("وللمدينة", "مدينه"),
                           ("والد", "والد"), ("بالغ", "بالغ"), ("الله", "الله"), ("لله", "لله")]:
        check(f"search stem {inp}", arabic_search_normalize(inp, light_stem=True), want_stem)

    # Licence plates (license-plates.md checklist)
    for inp, latin, arabic in [("ابح", "JBA", "ابح"), ("jba", "JBA", "ابح"), ("ص و ل", "LUX", "صول"),
                               ("LUX", "LUX", "صول"), ("أبة", "HBA", "ابه"), ("إبي", "VBA", "ابى"),
                               ("مق", "GZ", "مق"), ("هـ", "H", "ه"), ("‏ا-ب ح‎", "JBA", "ابح")]:
        r = plate_letters(inp)
        check(f"plate letters {inp!r}", (r["ok"], r["latin"], r["arabic"]), (True, latin, arabic))
    for inp, key, sug in [("ابج", "plate.unused_letter", {"char": "ج", "arabic": "ح", "latin": "J"}),
                          ("ززز", "plate.unused_letter", {"char": "ز", "arabic": "ر", "latin": "R"}),
                          ("ABM", "plate.unused_letter", {"char": "M", "arabic": "م", "latin": "Z"}),
                          ("ABC", "plate.unused_letter", {"char": "C", "arabic": None, "latin": None}),
                          ("اB", "plate.mixed_script", None), ("", "plate.required", None),
                          ("AB1", "plate.digits_in_letters", None), ("اب٣", "plate.digits_in_letters", None),
                          ("ABDJ", "plate.letters_length", None), ("ابء", "plate.format", None),
                          ("AÉ", "plate.format", None), ("‮ABJ", "plate.format", None)]:
        r = plate_letters(inp)
        check(f"plate letters invalid {inp!r}", (r["ok"], r["error_key"], r["suggestion"]), (False, key, sug))
    for inp, digits, number in [("٣٦٩٠", "3690", 3690), ("۳۶۹۰", "3690", 3690), ("3690", "3690", 3690),
                                ("0528", "0528", 528), ("528", "528", 528), ("7", "7", 7)]:
        r = plate_digits(inp)
        check(f"plate digits {inp!r}", (r["ok"], r["digits"], r["number"]), (True, digits, number))
    for inp, key in [("12345", "plate.digits_format"), ("0000", "plate.digits_zero"), ("0", "plate.digits_zero"),
                     ("", "plate.digits_required"), ("12a", "plate.digits_format")]:
        check(f"plate digits invalid {inp!r}", plate_digits(inp)["error_key"], key)
    for inp in ["0528 LUX", "ص و ل ٠٥٢٨", "LUX-0528", "lux528", "٠٥٢٨ صول"]:
        r = parse_plate(inp)
        check(f"plate parse {inp!r}", (r["ok"], r["canonical"], r["latin"], r["arabic"], r["number"]),
              (True, "LUX-528", "LUX", "صول", 528))
    check("plate parse JBA-3690", parse_plate("JBA-3690")["canonical"], "JBA-3690")
    for inp, key in [("", "plate.required"), ("LUX", "plate.format"), ("0528", "plate.format"),
                     ("LUX 0528 A", "plate.format"), ("ABM 12", "plate.unused_letter"),
                     ("ABJ 12345", "plate.digits_format"), ("ABJ 0000", "plate.digits_zero"),
                     ("‮ABJ 12", "plate.format")]:
        check(f"plate parse invalid {inp!r}", parse_plate(inp)["error_key"], key)

    # Hijri (calendar-time.md) - only if hijridate is importable
    if _Gregorian is None:
        skipped += 3
        print("SKIP hijri: hijridate not installed (optional; bounds 1343-1500 AH)")
    else:
        check("hijri 2026-10-19", gregorian_to_hijri(2026, 10, 19)["hijri"], {"year": 1448, "month": 5, "day": 8})
        check("hijri below bound", gregorian_to_hijri(1900, 1, 1)["error_key"], "date.hijri_out_of_range")
        check("hijri above bound", gregorian_to_hijri(2100, 1, 1)["error_key"], "date.hijri_out_of_range")

    print(f"saudi_fields.py: {passed} passed, {failed} failed, {skipped} skipped")
    return 1 if failed else 0


# --------------------------------------------------------------------------
# Command line (one value -> one JSON object; same output as the .mjs twin)
# --------------------------------------------------------------------------

_PROG = "python3 -I -B scripts/saudi_fields.py"

# field -> (description, allowed flags, example arguments)
_CLI_FIELDS: dict[str, tuple[str, tuple[str, ...], str]] = {
    "national-id": ("National ID / Iqama, 10 digits", ("--citizen-only",), "1000000008"),
    "mobile": ("Saudi mobile -> E.164; partial counts as invalid", (), "'050 123 4567'"),
    "vat": ("VAT registration number, 15 digits", (), "300000000000003"),
    "unified-number": ("Unified National Number, 7 + 9 digits", ("--legacy-cr", "--relax-length"), "7001234567"),
    "iban": ("Saudi IBAN, SA + 22 characters", (), "'SA03 8000 0000 6080 1016 7519'"),
    "amount": ("SAR amount -> halalas (a string)", (), "'1,234.50'"),
    "search": ("Arabic search normalisation", ("--stem", "--keep-hamza"), "'والمدينة بالرياض' --stem"),
    "digits": ("Arabic-Indic/Persian digits -> ASCII", ("--strip-spaces-dashes",), "'٠٥٠ ١٢٣ ٤٥٦٧' --strip-spaces-dashes"),
    "hijri": ("Gregorian YYYY-MM-DD -> Umm al-Qura", (), "2026-10-19"),
    "plate": ("Licence plate, letters + 1-4 digits, either script", (), "'ص و ل ٠٥٢٨'"),
}


def _usage(prog: str) -> str:
    lines = [
        f"usage: {prog} <field> <value> [--flags]",
        f"       {prog} --test | --help",
        "",
        "Validates or normalises one value. Prints the result as one JSON object",
        "on stdout; usage errors go to stderr. search and digits print",
        '{"ok":true,"value":"..."}; amount prints halalas as a string.',
        "",
        "fields:",
    ]
    for name, (desc, flags, _) in _CLI_FIELDS.items():
        lines.append(f"  {name:<15} {desc}" + (f"  [{' '.join(flags)}]" if flags else ""))
    lines += ["", "examples:"]
    lines += [f"  {prog} {name} {ex}" for name, (_, _, ex) in _CLI_FIELDS.items()]
    lines += [
        "",
        "exit codes:",
        "  0  valid / ok (national-id with the soft id.checksum warning is 0)",
        "  1  invalid value: ok is false, see error_key (also date.converter_missing)",
        "  2  usage error: unknown field or flag, missing value",
    ]
    return "\n".join(lines) + "\n"


def _cli_run(field: str, value: str, flags: set[str]) -> dict[str, Any]:
    if field == "national-id":
        return dict(national_id(value, citizen_only="--citizen-only" in flags))
    if field == "mobile":
        return mobile(value)
    if field == "vat":
        return vat_number(value)
    if field == "unified-number":
        return unified_number(value, accept_legacy_cr="--legacy-cr" in flags,
                              relax_length="--relax-length" in flags)
    if field == "iban":
        return iban(value)
    if field == "amount":
        out = parse_amount(value)
        if out["halalas"] is not None:
            out["halalas"] = str(out["halalas"])  # matches the JS twin's BigInt
        return out
    if field == "search":
        return {"ok": True, "value": arabic_search_normalize(
            value, fold_hamza="--keep-hamza" not in flags, light_stem="--stem" in flags)}
    if field == "digits":
        return {"ok": True, "value": normalize_digits(value, "--strip-spaces-dashes" in flags)}
    if field == "plate":
        return parse_plate(value)
    # hijri: strict YYYY-MM-DD (any digit set, outer whitespace trimmed)
    s = _strip_ws(normalize_digits(value))
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s):
        return _res(False, "date.invalid", hijri=None)
    return gregorian_to_hijri(int(s[0:4]), int(s[5:7]), int(s[8:10]))


def main(argv: list[str]) -> int:
    import json

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # -I ignores PYTHONIOENCODING
        except (AttributeError, ValueError):
            pass
    if not argv:
        sys.stderr.write(_usage(_PROG))
        return 2
    if argv[0] == "--test":
        return _self_test()
    if argv[0] in ("-h", "--help"):
        sys.stdout.write(_usage(_PROG))
        return 0
    field = argv[0]
    if field not in _CLI_FIELDS:
        sys.stderr.write(f"error: unknown field {field!r}\n\n" + _usage(_PROG))
        return 2
    if len(argv) < 2:
        sys.stderr.write(f"error: missing value for {field}\n\n" + _usage(_PROG))
        return 2
    value, flags = argv[1], argv[2:]
    if "-h" in flags or "--help" in flags:
        sys.stdout.write(_usage(_PROG))
        return 0
    allowed = _CLI_FIELDS[field][1]
    for f in flags:
        if f not in allowed:
            sys.stderr.write(f"error: unknown flag {f!r} for {field}"
                             + (f" (allowed: {' '.join(allowed)})" if allowed else " (takes no flags)") + "\n")
            return 2
    out = _cli_run(field, value, set(flags))
    sys.stdout.write(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n")
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
