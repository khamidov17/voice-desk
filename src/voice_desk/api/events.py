"""Fan-out of live call events to browser websockets (see docs/events.md)."""

from __future__ import annotations

import asyncio
import time
from collections import defaultdict
from typing import Any


class EventHub:
    """Buffers events per session so a websocket that connects late still gets them."""

    def __init__(self, backlog: int = 500) -> None:
        self._backlog = backlog
        self._history: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self._subs: dict[str, set[asyncio.Queue[dict[str, Any] | None]]] = defaultdict(set)

    def publisher(self, session_id: str):
        def publish(event: dict[str, Any]) -> None:
            self.publish(session_id, event)

        return publish

    def publish(self, session_id: str, event: dict[str, Any]) -> None:
        event = {"t": time.time(), **event}
        hist = self._history[session_id]
        hist.append(event)
        del hist[: -self._backlog]
        for q in list(self._subs[session_id]):
            q.put_nowait(event)

    def close(self, session_id: str) -> None:
        for q in list(self._subs.get(session_id, ())):
            q.put_nowait(None)

    def forget(self, session_id: str) -> None:
        self._history.pop(session_id, None)
        self._subs.pop(session_id, None)

    def subscribe(self, session_id: str) -> asyncio.Queue[dict[str, Any] | None]:
        q: asyncio.Queue[dict[str, Any] | None] = asyncio.Queue()
        for e in self._history.get(session_id, ()):
            q.put_nowait(e)
        self._subs[session_id].add(q)
        return q

    def unsubscribe(self, session_id: str, q: asyncio.Queue[dict[str, Any] | None]) -> None:
        self._subs[session_id].discard(q)
