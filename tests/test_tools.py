from voice_desk.tools import DeskTools


async def test_status_requires_matching_email(session):
    t = DeskTools(session)
    assert (await t.get_ticket_status(ticket_id="R L Y four oh nine",
                                      email="maria dot lopez at example dot com"))["found"]
    wrong = await t.get_ticket_status(ticket_id="RLY-409", email="sam.carter@example.com")
    assert wrong["found"] is False and "RLY" not in str(wrong) and "SSO" not in str(wrong)
    assert (await t.get_ticket_status(ticket_id="RLY-409"))["error"] == "email_required"


async def test_create_ticket_needs_confirmation(session):
    t = DeskTools(session)
    r = await t.create_ticket(email="a@b.com", summary="x", email_confirmed=False)
    assert r["error"] == "email_not_confirmed"
    r = await t.create_ticket(email="a@b.com", summary="Cannot log in", priority="high",
                              email_confirmed=True)
    assert r["ticket_id"].startswith("RLY-")
    assert session.store.get_ticket(r["ticket_id"])["email"] == "a@b.com"
    assert session.final_outcome() == "ticket_created"


async def test_transfer_creates_ticket_with_transcript(session):
    session.add_transcript("user", "I want a human")
    t = DeskTools(session)
    r = await t.transfer_to_human(reason="angry caller")
    tk = session.store.get_ticket(r["ticket_id"])
    assert tk["kind"] == "handoff" and "I want a human" in tk["transcript"]
    assert session.final_outcome() == "transferred"


async def test_search(session):
    r = await DeskTools(session).search_help_center(query="how long is the invite link valid")
    assert r["results"] and "7 days" in str(r["results"])


def test_speakable_keeps_table_facts(kb):
    hits = kb.search("maximum file size Business plan", 3)
    assert any("2 GB" in h.speakable() for h in hits)
