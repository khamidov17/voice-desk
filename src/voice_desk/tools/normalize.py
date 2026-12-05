"""Spoken-form normalization for ticket ids and email addresses."""

from __future__ import annotations

import re

_DIGITS = {
    "zero": "0", "oh": "0", "o": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
}
_EMAIL_SYMBOLS = {"at": "@", "dot": ".", "period": ".", "point": ".", "underscore": "_",
                  "dash": "-", "hyphen": "-", "minus": "-", "plus": "+"}
_TOKEN = re.compile(r"[a-z0-9]+|[._+\-@]")


def _spoken_tokens(text: str) -> list[str]:
    """Lowercase tokens with spoken symbols ('dot', 'at', ...) mapped to characters and
    'double l' expanded to 'll'."""
    out: list[str] = []
    toks = _TOKEN.findall(text.lower().replace("'", "").replace("\u2019", ""))
    i = 0
    while i < len(toks):
        tok = toks[i]
        if tok in ("double", "triple") and i + 1 < len(toks) and len(toks[i + 1]) == 1:
            out.extend([toks[i + 1]] * (2 if tok == "double" else 3))
            i += 2
            continue
        out.append(_EMAIL_SYMBOLS.get(tok, tok))
        i += 1
    return out


_TEENS = {"ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
          "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19}
_TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
         "eighty": 80, "ninety": 90}


def _small_number(words: list[str], i: int) -> tuple[int, int] | None:
    """Value and word count of a spoken number below 100 starting at words[i]."""
    w = words[i]
    if w in _TEENS:
        return _TEENS[w], 1
    if w in _TENS:
        nxt = words[i + 1] if i + 1 < len(words) else ""
        if nxt in _DIGITS and nxt not in ("zero", "oh", "o"):
            return _TENS[w] + int(_DIGITS[nxt]), 2
        return _TENS[w], 1
    if w in _DIGITS:
        return int(_DIGITS[w]), 1
    return None


def normalize_ticket_id(text: str | None) -> str | None:
    """'R L Y four oh nine', 'rly 409', 'RLY-409', 'are L Y five twelve' -> 'RLY-...'.

    None if not parseable. Handles 'double five', teens ('five twelve' is 512) and
    'five hundred twelve'; speech-to-text often hears the letter R as 'are'.
    """
    if not text:
        return None
    t = re.sub(r"\b(are|our|ar)[\s.\-]+l[\s.\-]*y\b", "r l y", text.lower())
    words = re.findall(r"[a-z]+|\d+", t)
    letters = ""
    digits = ""
    i = 0
    while i < len(words):
        w = words[i]
        in_number = letters.endswith("rly") or bool(digits)
        if w.isdigit():
            digits += w
        elif w in ("double", "triple") and i + 1 < len(words) and (
                words[i + 1] in _DIGITS or words[i + 1].isdigit()):
            d = _DIGITS.get(words[i + 1], words[i + 1])
            digits += d * (2 if w == "double" else 3)
            i += 1
        elif in_number and w == "hundred" and digits:
            nxt = _small_number(words, i + 1) if i + 1 < len(words) else None
            if nxt:
                digits += f"{nxt[0]:02d}"
                i += nxt[1]
            else:
                digits += "00"
        elif in_number and (num := _small_number(words, i)) is not None:
            digits += str(num[0])
            i += num[1] - 1
        elif w in ("dash", "hyphen", "number", "ticket", "id", "the", "is", "its", "and"):
            pass
        elif not digits:
            letters += w
        i += 1
    if letters.endswith("rly") and digits:
        return f"RLY-{digits}"
    if digits and not letters:
        return f"RLY-{digits}"
    return None


def _compact_email(text: str) -> str:
    out = []
    for tok in _spoken_tokens(text):
        if tok in _DIGITS and tok != "o" and len(tok) > 1:
            out.append(_DIGITS[tok])
        else:
            out.append(tok)
    t = "".join(out)
    t = re.sub(r"\.{2,}", ".", t)  # speech-to-text often adds a stray full stop ("lopez. at")
    t = re.sub(r"\.+@|@\.+", "@", t)
    return t.strip(".,;")


def extract_email(text: str | None) -> str | None:
    """Find an address inside a spoken sentence.

    'my email is alex dot k i m at example dot com thanks' -> 'alex.kim@example.com'. The local
    part is the run of tokens before 'at' in which words are separated by dots, dashes,
    underscores or spelled letters; the domain is dot-separated labels after it.
    """
    if not text:
        return None
    toks = [_DIGITS[t] if t in _DIGITS and t != "o" and len(t) > 1 else t
            for t in _spoken_tokens(text)]
    for at in (i for i, t in enumerate(toks) if t == "@"):
        local: list[str] = []
        i = at - 1
        while i >= 0:
            t = toks[i]
            if t in "._+-" and len(t) == 1 and not t.isalnum():
                local.append(t)
            elif local and len(t) > 1 and local[-1][0].isalnum() and (
                    len(local[-1]) > 1 or local[-1].isalpha()):
                # a whole word right before another word or a spelled letter is filler
                # ("my email is alex", "it's a l e x"), not part of the address
                break
            else:
                local.append(t)
            i -= 1
        local.reverse()
        # drop a leading symbol and filler words glued on by single letters
        while local and not local[0][0].isalnum():
            local.pop(0)
        dom: list[str] = []
        j = at + 1
        expect_label = True
        while j < len(toks):
            t = toks[j]
            if expect_label and t.isalnum():
                dom.append(t)
                expect_label = False
            elif not expect_label and t == ".":
                dom.append(t)
                expect_label = True
            elif not expect_label and t == "-":
                dom.append(t)
                expect_label = True
            else:
                break
            j += 1
        cand = "".join(local) + "@" + "".join(dom).strip(".-")
        cand = re.sub(r"\.{2,}", ".", cand)
        cand = re.sub(r"\.+@", "@", cand)
        if re.fullmatch(r"[a-z0-9][a-z0-9._%+\-]*@[a-z0-9\-]+(\.[a-z0-9\-]+)+", cand):
            return cand
    return None


def normalize_email(text: str | None) -> str | None:
    """'maria dot lopez at example dot com', 'm a r i a at ...' -> 'maria.lopez@example.com'."""
    if not text:
        return None
    t = _compact_email(text)
    return t if re.fullmatch(r"[a-z0-9._%+\-]+@[a-z0-9\-]+(\.[a-z0-9\-]+)+", t) else None


def spell_out(email: str) -> str:
    """Read an address back character by character: maria@x.com -> 'm a r i a at x dot com'."""
    local, _, domain = email.partition("@")
    def sp(s: str) -> str:
        return " ".join("dot" if c == "." else "dash" if c == "-" else
                        "underscore" if c == "_" else c for c in s)
    return f"{sp(local)} at {domain.replace('.', ' dot ')}"


def email_was_heard(email: str, utterances: list[str]) -> bool:
    """True if the caller actually said this address (in spoken or written form) at some point."""
    return any(email in _compact_email(u) or extract_email(u) == email for u in utterances)
