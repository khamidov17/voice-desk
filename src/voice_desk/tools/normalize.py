"""Spoken-form normalization for ticket ids and email addresses."""

from __future__ import annotations

import re

_DIGITS = {
    "zero": "0", "oh": "0", "o": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
}
_EMAIL_SYMBOLS = {"at": "@", "dot": ".", "underscore": "_", "dash": "-", "hyphen": "-",
                  "plus": "+"}


def normalize_ticket_id(text: str | None) -> str | None:
    """'R L Y four oh nine', 'rly 409', 'RLY-409' -> 'RLY-409'; None if not parseable."""
    if not text:
        return None
    words = re.findall(r"[a-z]+|\d+", text.lower())
    letters = ""
    digits = ""
    for w in words:
        if w.isdigit():
            digits += w
        elif w in ("double", "triple"):
            continue
        elif w in _DIGITS and (letters.endswith("rly") or digits):
            digits += _DIGITS[w]
        elif w in ("dash", "hyphen", "number", "ticket", "id", "the", "is", "its"):
            continue
        elif len(w) <= 3 and not digits:
            letters += w
        elif not digits:
            letters += w
    if letters.endswith("rly") and digits:
        return f"RLY-{digits}"
    if digits and not letters:
        return f"RLY-{digits}"
    return None


def normalize_email(text: str | None) -> str | None:
    """'maria dot lopez at example dot com', 'm a r i a at ...' -> 'maria.lopez@example.com'."""
    if not text:
        return None
    t = text.strip().lower()
    if "@" in t:
        t = re.sub(r"\s+", "", t)
    else:
        toks = re.findall(r"[a-z0-9]+|[._+\-]", t)
        out: list[str] = []
        for tok in toks:
            if tok in _EMAIL_SYMBOLS:
                out.append(_EMAIL_SYMBOLS[tok])
            elif tok in _DIGITS and tok not in ("o",) and len(tok) > 1:
                out.append(_DIGITS[tok])
            else:
                out.append(tok)
        t = "".join(out)
    t = t.strip(".,;")
    return t if re.fullmatch(r"[a-z0-9._%+\-]+@[a-z0-9\-]+(\.[a-z0-9\-]+)+", t) else None


def spell_out(email: str) -> str:
    """Read an address back character by character: maria@x.com -> 'm a r i a at x dot com'."""
    local, _, domain = email.partition("@")
    def sp(s: str) -> str:
        return " ".join("dot" if c == "." else "dash" if c == "-" else
                        "underscore" if c == "_" else c for c in s)
    return f"{sp(local)} at {domain.replace('.', ' dot ')}"
