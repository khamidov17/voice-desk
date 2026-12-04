"""Twilio Media Streams adapter (mu-law 8 kHz). Unverified against a real account."""

from __future__ import annotations

import json
from typing import Any
from xml.sax.saxutils import quoteattr

from fastapi import WebSocket


def twiml(ws_url: str) -> str:
    """TwiML that connects the call to our media-stream websocket."""
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        f"<Response><Connect><Stream url={quoteattr(ws_url)} /></Connect></Response>"
    )


def ws_url_for(host: str, scheme_secure: bool, public_url: str = "") -> str:
    if public_url:
        base = public_url.rstrip("/").replace("https://", "wss://").replace("http://", "ws://")
        return f"{base}/ws/twilio"
    return f"{'wss' if scheme_secure else 'ws'}://{host}/ws/twilio"


async def read_start(ws: WebSocket) -> dict[str, Any]:
    """Consume Twilio's 'connected' and 'start' messages and return the start payload."""
    for _ in range(5):
        msg = json.loads(await ws.receive_text())
        if msg.get("event") == "start":
            return dict(msg["start"])
    raise ValueError("Twilio start message not received")


def make_serializer(start: dict[str, Any], account_sid: str = "", auth_token: str = ""):
    from pipecat.serializers.twilio import TwilioFrameSerializer

    creds = bool(account_sid and auth_token and start.get("callSid"))
    return TwilioFrameSerializer(
        stream_sid=start["streamSid"],
        call_sid=start.get("callSid"),
        account_sid=account_sid or None,
        auth_token=auth_token or None,
        params=TwilioFrameSerializer.InputParams(auto_hang_up=creds),
    )
