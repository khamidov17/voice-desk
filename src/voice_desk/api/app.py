"""FastAPI app factory."""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request, Response, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from loguru import logger
from pydantic import BaseModel

from voice_desk.api import shape, twilio
from voice_desk.api.events import EventHub
from voice_desk.api.session import CallRunner, default_runner, new_call_id
from voice_desk.config import Settings, get_settings
from voice_desk.store import Store

WEB_DIST = Path(__file__).resolve().parents[3] / "web" / "dist"


class OfferBody(BaseModel):
    sdp: str
    type: str
    pc_id: str | None = None
    restart_pc: bool | None = None


def create_app(
    settings: Settings | None = None,
    store: Store | None = None,
    runner: CallRunner | None = None,
    web_dist: Path | None = WEB_DIST,
) -> FastAPI:
    settings = settings or get_settings()
    if store is None:
        settings.db_path.parent.mkdir(parents=True, exist_ok=True)
        store = Store(settings.db_path)
        store.seed()
    run_call = runner or default_runner
    hub = EventHub()
    tasks: set[asyncio.Task[None]] = set()
    handler: Any = None

    def get_handler() -> Any:
        nonlocal handler
        if handler is None:
            from pipecat.transports.smallwebrtc.request_handler import SmallWebRTCRequestHandler

            handler = SmallWebRTCRequestHandler()
        return handler

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        yield
        for t in list(tasks):
            t.cancel()
        if handler is not None:
            await handler.close()

    app = FastAPI(title="Voice Desk", lifespan=lifespan)
    app.state.store = store
    app.state.hub = hub

    def spawn(coro: Any) -> None:
        t = asyncio.create_task(coro)
        tasks.add(t)
        t.add_done_callback(tasks.discard)

    async def guarded(transport: Any, call_id: str, session: str, channel: str) -> None:
        pub = hub.publisher(session)
        try:
            await run_call(transport, call_id, pub, channel)
        except Exception:
            logger.exception(f"call {call_id} crashed")
        finally:
            pub({"type": "state", "state": "ended"})
            hub.close(session)

    @app.get("/healthz")
    async def healthz() -> dict[str, Any]:
        return {"ok": True, "cloud": settings.is_cloud, "llm_model": settings.llm_model}

    @app.post("/api/offer")
    async def offer(body: OfferBody) -> dict[str, Any]:
        from pipecat.transports.base_transport import TransportParams
        from pipecat.transports.smallwebrtc.request_handler import SmallWebRTCRequest
        from pipecat.transports.smallwebrtc.transport import SmallWebRTCTransport

        async def on_connection(conn: Any) -> None:
            transport = SmallWebRTCTransport(
                webrtc_connection=conn,
                params=TransportParams(
                    audio_in_enabled=True, audio_out_enabled=True, audio_out_10ms_chunks=2
                ),
            )
            spawn(guarded(transport, new_call_id(), conn.pc_id, "web"))

        req = SmallWebRTCRequest(
            sdp=body.sdp, type=body.type, pc_id=body.pc_id, restart_pc=body.restart_pc
        )
        answer = await get_handler().handle_web_request(req, on_connection)
        if answer is None:
            raise HTTPException(500, "no answer")
        return dict(answer)

    @app.websocket("/ws/events/{session_id}")
    async def events_ws(ws: WebSocket, session_id: str) -> None:
        await ws.accept()
        q = hub.subscribe(session_id)
        try:
            while True:
                ev = await q.get()
                if ev is None:
                    break
                await ws.send_json(ev)
        except WebSocketDisconnect:
            pass
        finally:
            hub.unsubscribe(session_id, q)
            try:
                await ws.close()
            except RuntimeError:
                pass

    @app.get("/api/calls")
    async def calls() -> list[dict[str, Any]]:
        return [shape.call_summary(c) for c in store.list_calls()]

    @app.get("/api/calls/{call_id}")
    async def call(call_id: str) -> dict[str, Any]:
        c = store.get_call(call_id)
        if c is None:
            raise HTTPException(404, "call not found")
        return shape.call_detail(c)

    @app.get("/api/tickets")
    async def tickets() -> list[dict[str, Any]]:
        return [shape.ticket(t) for t in store.list_tickets()]

    # --- Twilio (unverified against a real account) ---------------------
    @app.post("/api/twilio/voice")
    async def twilio_voice(request: Request) -> Response:
        public = getattr(settings, "public_url", "") or ""
        url = twilio.ws_url_for(
            request.headers.get("host", "localhost"), request.url.scheme == "https", public
        )
        return Response(twilio.twiml(url), media_type="application/xml")

    @app.websocket("/ws/twilio")
    async def twilio_ws(ws: WebSocket) -> None:
        from pipecat.transports.websocket.fastapi import (
            FastAPIWebsocketParams,
            FastAPIWebsocketTransport,
        )

        await ws.accept()
        start = await twilio.read_start(ws)
        serializer = twilio.make_serializer(
            start,
            getattr(settings, "twilio_account_sid", "") or "",
            getattr(settings, "twilio_auth_token", "") or "",
        )
        transport = FastAPIWebsocketTransport(
            websocket=ws,
            params=FastAPIWebsocketParams(
                audio_in_enabled=True,
                audio_out_enabled=True,
                add_wav_header=False,
                serializer=serializer,
            ),
        )
        call_id = new_call_id()
        await guarded(transport, call_id, call_id, "twilio")

    if web_dist and (web_dist / "index.html").exists():
        app.mount("/assets", StaticFiles(directory=web_dist / "assets"), name="assets")

        @app.get("/{path:path}", include_in_schema=False)
        async def spa(path: str) -> Response:
            f = (web_dist / path).resolve()
            if path and f.is_file() and web_dist.resolve() in f.parents:
                from fastapi.responses import FileResponse

                return FileResponse(f)
            from fastapi.responses import FileResponse

            return FileResponse(web_dist / "index.html")

    return app
