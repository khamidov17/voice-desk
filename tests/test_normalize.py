import pytest

from voice_desk.tools.normalize import (
    extract_email,
    normalize_email,
    normalize_ticket_id,
    spell_out,
)


@pytest.mark.parametrize("spoken,want", [
    ("R L Y four oh nine", "RLY-409"),
    ("rly 409", "RLY-409"),
    ("RLY-512", "RLY-512"),
    ("r l y dash six five zero", "RLY-650"),
    ("ticket number 377", "RLY-377"),
    ("hello", None),
])
def test_ticket_ids(spoken, want):
    assert normalize_ticket_id(spoken) == want


@pytest.mark.parametrize("spoken,want", [
    ("maria dot lopez at example dot com", "maria.lopez@example.com"),
    ("m a r i a at example dot com", "maria@example.com"),
    ("Sam.Carter@Example.com", "sam.carter@example.com"),
    ("jon underscore weber at example dot com", "jon_weber@example.com"),
    ("not an email", None),
])
def test_emails(spoken, want):
    assert normalize_email(spoken) == want


def test_spell_out():
    assert spell_out("ab.c@x.com") == "a b dot c at x dot com"


@pytest.mark.parametrize("spoken,want", [
    ("my email is alex dot kim at example dot com", "alex.kim@example.com"),
    ("It's a l e x dot k i m at example dot com, thanks", "alex.kim@example.com"),
    ("sure, j a n e at example dot com", "jane@example.com"),
    ("my email is jon underscore weber at example dot com please", "jon_weber@example.com"),
    ("it is d double a n at example dot com", "daan@example.com"),
    ("maria.lopez at example.com", "maria.lopez@example.com"),
    ("Dana-Ortiz at Example period com", "dana-ortiz@example.com"),
    ("it is sam dot carter 2 at example dot com", "sam.carter2@example.com"),
    ("yes that is correct", None),
    ("I am at home", None),
])
def test_extract_email(spoken, want):
    assert extract_email(spoken) == want


def test_extract_then_heard():
    from voice_desk.tools.normalize import email_was_heard

    said = ["my files will not sync", "my email is a l e x dot k i m at example dot com"]
    assert email_was_heard("alex.kim@example.com", said)
    assert not email_was_heard("alex.com@example.com", said)


@pytest.mark.parametrize("spoken,want", [
    ("Maria.Lopez. at example.com", "maria.lopez@example.com"),
    ("maria dot lopez dot at example dot com", "maria.lopez@example.com"),
])
def test_stray_stops_from_speech_to_text(spoken, want):
    assert normalize_email(spoken) == want


@pytest.mark.parametrize("spoken,want", [
    ("r l y five twelve", "RLY-512"),
    ("are L Y two three three", "RLY-233"),
    ("R L Y double five oh", "RLY-550"),
    ("rly five hundred twelve", "RLY-512"),
    ("rly four hundred", "RLY-400"),
    ("ticket rly twenty three", "RLY-23"),
    ("RLY-512.", "RLY-512"),
])
def test_ticket_ids_speech_to_text_quirks(spoken, want):
    assert normalize_ticket_id(spoken) == want
