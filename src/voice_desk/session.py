"""Per-call state: transcript, tool calls, per-turn latency records, outcome."""

from __future__ import annotations

import inspect
import re
import time
from collections.abc import Awaitable, Callable
from typing import Any

from .config import Settings
from .store import Store

EventSink = Callable[[dict[str, Any]], Awaitable[None] | None]

INTENT_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("handoff", re.compile(r"\b(human|agent|manager|supervisor|representative|escalat)", re.I)),
    ("ticket_status", re.compile(r"\b(status of|ticket|case number|RLY)", re.I)),
    ("billing", re.compile(r"\b(bill|invoice|charge|refund|payment|price|plan|subscription|"
                           r"upgrade|downgrade|seat)", re.I)),
    ("account_access", re.compile(r"\b(password|login|log in|sign in|locked|two.factor|2fa|"
                                  r"sso|email address)", re.I)),
    ("how_to", re.compile(r"\b(how (do|can|to)|where (do|can)|set up|configure|export|invite|"
                          r"integrat|webhook|api)", re.I)),
]


class CallSession:
    def __init__(
        self,
        call_id: str,
        settings: Settings,
        store: Store,
        kb: Any,
        on_event: EventSink | None = None,
    ) -> None:
        self.call_id = call_id
        self.settings = settings
        self.store = store
        self.kb = kb
        self.on_event = on_event
        self.started = time.time()
        self.transcript: list[dict[str, Any]] = []
        self.tool_calls: list[dict[str, Any]] = []
        self.turns: list[dict[str, Any]] = []
        self.outcome: str | None = None
        self.ended = False
        self.end_requested = False
        self.ticket_ids: list[str] = []

    @property
    def turn(self) -> int:
        return max(len(self.turns) - 1, 0)

    async def emit(self, type_: str, **fields: Any) -> None:
        if self.on_event is None:
            return
        event = {"type": type_, "t": time.time(), **fields}
        try:
            res = self.on_event(event)
            if inspect.isawaitable(res):
                await res
        except Exception:  # never let a UI listener break the call
            pass

    def add_transcript(self, role: str, text: str) -> None:
        if text.strip():
            self.transcript.append({"role": role, "text": text.strip(), "t": time.time()})

    # --- end of call ---------------------------------------------------
    def detect_intent(self) -> str:
        names = [c["name"] for c in self.tool_calls]
        if "transfer_to_human" in names:
            return "handoff"
        if "create_ticket" in names:
            return "new_ticket"
        if "get_ticket_status" in names:
            return "ticket_status"
        users = " ".join(t["text"] for t in self.transcript if t["role"] == "user")
        if not users:
            return "none"
        if "search_help_center" not in names and not self.tool_calls:
            for name, pat in INTENT_RULES:
                if name == "handoff" and pat.search(users):
                    return "handoff"
        for name, pat in INTENT_RULES[1:]:
            if pat.search(users):
                return name
        return "off_topic" if not names else "kb_question"

    def final_outcome(self) -> str:
        if self.outcome:
            return self.outcome
        names = {c["name"] for c in self.tool_calls}
        if "transfer_to_human" in names:
            return "transferred"
        if self.ticket_ids:
            return "ticket_created"
        has_bot = any(t["role"] == "assistant" for t in self.transcript)
        if has_bot and ("search_help_center" in names or "get_ticket_status" in names
                        or self.end_requested):
            return "resolved"
        return "abandoned"

    def heuristic_summary(self) -> str:
        users = [t["text"] for t in self.transcript if t["role"] == "user"]
        if not users:
            return "Caller hung up before speaking."
        first = users[0][:160]
        used = ", ".join(dict.fromkeys(c["name"] for c in self.tool_calls)) or "no tools"
        return f"Caller asked: {first} Agent used {used}. Outcome: {self.final_outcome()}."

    def transcript_text(self) -> str:
        return "\n".join(f"{t['role']}: {t['text']}" for t in self.transcript)
