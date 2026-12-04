import json
import xml.dom.minidom

from fastapi.testclient import TestClient

from voice_desk.api import shape, twilio
from voice_desk.api.app import create_app
from voice_desk.api.events import EventHub
from voice_desk.config import Settings
from voice_desk.store import Store


def make_client():
    store = Store(":memory:")
    store.seed()
    store.start_call("c-1")
    store.finish_call(
        "c-1",
        transcript=[{"role": "user", "text": "hi"}],
        summary="s",
        intent="faq",
        outcome="resolved",
        tool_calls=[],
        turns=[{"user_text": "hi", "bot_text": "yo", "stt_ms": 100, "llm_ttft_ms": 300,
                "tts_first_ms": 200, "voice_to_voice_ms": 700}],
    )
    app = create_app(settings=Settings(), store=store, web_dist=None)
    return TestClient(app)


def test_healthz():
    assert make_client().get("/healthz").json()["ok"] is True


def test_calls_and_detail():
    c = make_client()
    lst = c.get("/api/calls").json()
    assert lst[0]["id"] == "c-1" and lst[0]["turns"] == 1
    assert lst[0]["started_at"].endswith("+00:00")
    d = c.get("/api/calls/c-1").json()
    assert d["latencies"][0] == {"turn": 1, "stt_ms": 100.0, "llm_ms": 300.0, "tts_ms": 200.0,
                                 "tool_ms": None, "total_ms": 700.0}
    assert d["p50_ms"] == 700.0
    assert c.get("/api/calls/nope").status_code == 404


def test_tickets():
    t = make_client().get("/api/tickets").json()
    assert any(x["id"] == "RLY-409" for x in t)
    assert set(t[0]) >= {"id", "email", "summary", "priority", "status", "created_at"}


async def test_event_hub_backlog_and_close():
    hub = EventHub()
    hub.publish("s", {"type": "state", "state": "listening"})
    q = hub.subscribe("s")
    first = await q.get()
    assert first is not None
    assert first["state"] == "listening"
    hub.close("s")
    assert await q.get() is None


def test_events_ws_replays_backlog():
    c = make_client()
    hub = c.app.state.hub
    hub.publish("pc1", {"type": "state", "state": "thinking"})
    hub.close("pc1")
    with c.websocket_connect("/ws/events/pc1") as ws:
        assert ws.receive_json()["state"] == "thinking"


def test_shape_iso_none():
    assert shape.iso(None) is None


def test_twiml_and_url():
    url = twilio.ws_url_for("abc.ngrok.app", True)
    assert url == "wss://abc.ngrok.app/ws/twilio"
    doc = xml.dom.minidom.parseString(twilio.twiml(url))
    assert doc.getElementsByTagName("Stream")[0].getAttribute("url") == url
    assert twilio.ws_url_for("x", False, "https://pub.example/") == "wss://pub.example/ws/twilio"


def test_twilio_voice_endpoint():
    r = make_client().post("/api/twilio/voice", headers={"host": "h.example"})
    assert r.headers["content-type"].startswith("application/xml")
    assert "ws://h.example/ws/twilio" in r.text


async def test_twilio_serializer_roundtrip():
    from pipecat.frames.frames import InputAudioRawFrame, OutputAudioRawFrame

    ser = twilio.make_serializer({"streamSid": "MZ123", "callSid": "CA1"})
    import pipecat.frames.frames as f

    await ser.setup(f.StartFrame(audio_in_sample_rate=16000, audio_out_sample_rate=16000))
    out = await ser.serialize(OutputAudioRawFrame(audio=b"\x00\x01" * 320, sample_rate=16000,
                                                  num_channels=1))
    msg = json.loads(out)
    assert msg["event"] == "media" and msg["streamSid"] == "MZ123"
    import base64
    mulaw = base64.b64encode(b"\xff" * 160).decode()
    frame = await ser.deserialize(json.dumps({"event": "media", "media": {"payload": mulaw}}))
    assert isinstance(frame, InputAudioRawFrame) and frame.sample_rate == 16000


def test_twilio_ws_with_fake_runner():
    seen = {}

    async def runner(transport, call_id, on_event, channel):
        seen["channel"] = channel
        on_event({"type": "state", "state": "listening"})

    store = Store(":memory:")
    app = create_app(settings=Settings(), store=store, runner=runner, web_dist=None)
    c = TestClient(app)
    with c.websocket_connect("/ws/twilio") as ws:
        ws.send_text(json.dumps({"event": "connected"}))
        start = {"streamSid": "MZ1", "callSid": "CA1"}
        ws.send_text(json.dumps({"event": "start", "start": start}))
    assert seen["channel"] == "twilio"
