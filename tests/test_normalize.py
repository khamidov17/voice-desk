import pytest

from voice_desk.tools.normalize import normalize_email, normalize_ticket_id, spell_out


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
