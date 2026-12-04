"""SQLite storage for tickets and call records."""

from __future__ import annotations

import json
import sqlite3
import threading
import time
from collections.abc import Iterable
from pathlib import Path
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS tickets (
  id TEXT PRIMARY KEY,
  email TEXT NOT NULL,
  summary TEXT NOT NULL,
  priority TEXT NOT NULL DEFAULT 'normal',
  status TEXT NOT NULL DEFAULT 'open',
  kind TEXT NOT NULL DEFAULT 'ticket',
  call_id TEXT,
  transcript TEXT,
  created_at REAL NOT NULL,
  updated_at REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_tickets_email ON tickets(email);
CREATE TABLE IF NOT EXISTS calls (
  id TEXT PRIMARY KEY,
  started_at REAL NOT NULL,
  ended_at REAL,
  config TEXT,
  transcript TEXT,
  summary TEXT,
  intent TEXT,
  outcome TEXT,
  tool_calls TEXT
);
CREATE TABLE IF NOT EXISTS turns (
  call_id TEXT NOT NULL,
  idx INTEGER NOT NULL,
  user_text TEXT,
  bot_text TEXT,
  interrupted INTEGER DEFAULT 0,
  endpoint_ms REAL,
  stt_ms REAL,
  llm_ttft_ms REAL,
  tool_ms REAL,
  tts_first_ms REAL,
  voice_to_voice_ms REAL,
  PRIMARY KEY (call_id, idx)
);
"""

OUTCOMES = ("resolved", "ticket_created", "transferred", "abandoned")

SEED_TICKETS = [
    ("RLY-409", "maria.lopez@example.com", "SSO login loop after IdP certificate change", "high",
     "in_progress"),
    ("RLY-512", "maria.lopez@example.com", "Invoice for March shows wrong VAT id", "normal",
     "open"),
    ("RLY-233", "sam.carter@example.com", "Webhook deliveries failing with timeout", "normal",
     "resolved"),
    ("RLY-377", "priya.shah@example.com", "Cannot export audit log as CSV", "low", "open"),
    ("RLY-650", "jon.weber@example.com", "Refund request for duplicate charge", "high",
     "in_progress"),
]


class Store:
    def __init__(self, path: str | Path = ":memory:") -> None:
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(self.path, check_same_thread=False)
        self._db.row_factory = sqlite3.Row
        self._lock = threading.Lock()
        with self._lock:
            self._db.executescript(SCHEMA)
            self._db.commit()
        self.seed()

    def seed(self) -> None:
        with self._lock:
            n = self._db.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
            if n:
                return
            now = time.time()
            for tid, email, summary, prio, status in SEED_TICKETS:
                self._db.execute(
                    "INSERT INTO tickets(id,email,summary,priority,status,kind,created_at,"
                    "updated_at) VALUES (?,?,?,?,?,?,?,?)",
                    (tid, email, summary, prio, status, "seed", now - 86400 * 3, now - 3600),
                )
            self._db.commit()

    def _q(self, sql: str, args: Iterable[Any] = ()) -> list[dict[str, Any]]:
        with self._lock:
            return [dict(r) for r in self._db.execute(sql, tuple(args)).fetchall()]

    def _x(self, sql: str, args: Iterable[Any] = ()) -> None:
        with self._lock:
            self._db.execute(sql, tuple(args))
            self._db.commit()

    # --- tickets -------------------------------------------------------
    def next_ticket_id(self) -> str:
        rows = self._q("SELECT id FROM tickets")
        top = max((int(r["id"].split("-")[1]) for r in rows), default=1000)
        return f"RLY-{max(top, 1000) + 1}"

    def create_ticket(
        self,
        email: str,
        summary: str,
        priority: str = "normal",
        *,
        kind: str = "ticket",
        call_id: str | None = None,
        transcript: str | None = None,
    ) -> dict[str, Any]:
        now = time.time()
        with self._lock:
            rows = self._db.execute("SELECT id FROM tickets").fetchall()
            top = max((int(r["id"].split("-")[1]) for r in rows), default=1000)
            tid = f"RLY-{max(top, 1000) + 1}"
            self._db.execute(
                "INSERT INTO tickets(id,email,summary,priority,status,kind,call_id,transcript,"
                "created_at,updated_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
                (tid, email.lower(), summary, priority, "open", kind, call_id, transcript, now, now),
            )
            self._db.commit()
        return self.get_ticket(tid) or {}

    def get_ticket(self, ticket_id: str) -> dict[str, Any] | None:
        rows = self._q("SELECT * FROM tickets WHERE id=?", (ticket_id.upper(),))
        return rows[0] if rows else None

    def tickets_for_email(self, email: str) -> list[dict[str, Any]]:
        return self._q(
            "SELECT * FROM tickets WHERE email=? ORDER BY created_at DESC", (email.lower(),)
        )

    def list_tickets(self, limit: int = 200) -> list[dict[str, Any]]:
        return self._q(
            "SELECT id,email,summary,priority,status,kind,call_id,created_at,updated_at "
            "FROM tickets ORDER BY created_at DESC LIMIT ?",
            (limit,),
        )

    # --- calls ---------------------------------------------------------
    def start_call(self, call_id: str, config: dict[str, Any] | None = None) -> None:
        self._x(
            "INSERT OR REPLACE INTO calls(id,started_at,config) VALUES (?,?,?)",
            (call_id, time.time(), json.dumps(config or {})),
        )

    def finish_call(
        self,
        call_id: str,
        *,
        transcript: list[dict[str, Any]],
        summary: str,
        intent: str,
        outcome: str,
        tool_calls: list[dict[str, Any]],
        turns: list[dict[str, Any]],
    ) -> None:
        self._x(
            "UPDATE calls SET ended_at=?, transcript=?, summary=?, intent=?, outcome=?, "
            "tool_calls=? WHERE id=?",
            (time.time(), json.dumps(transcript), summary, intent, outcome,
             json.dumps(tool_calls), call_id),
        )
        self._x("DELETE FROM turns WHERE call_id=?", (call_id,))
        for i, t in enumerate(turns):
            self._x(
                "INSERT INTO turns(call_id,idx,user_text,bot_text,interrupted,endpoint_ms,stt_ms,"
                "llm_ttft_ms,tool_ms,tts_first_ms,voice_to_voice_ms) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (call_id, i, t.get("user_text"), t.get("bot_text"), int(bool(t.get("interrupted"))),
                 t.get("endpoint_ms"), t.get("stt_ms"), t.get("llm_ttft_ms"), t.get("tool_ms"),
                 t.get("tts_first_ms"), t.get("voice_to_voice_ms")),
            )

    def list_calls(self, limit: int = 100) -> list[dict[str, Any]]:
        rows = self._q(
            "SELECT c.id,c.started_at,c.ended_at,c.summary,c.intent,c.outcome,"
            "(SELECT COUNT(*) FROM turns t WHERE t.call_id=c.id) AS turns,"
            "(SELECT AVG(voice_to_voice_ms) FROM turns t WHERE t.call_id=c.id) AS avg_v2v_ms "
            "FROM calls c ORDER BY c.started_at DESC LIMIT ?",
            (limit,),
        )
        return rows

    def get_call(self, call_id: str) -> dict[str, Any] | None:
        rows = self._q("SELECT * FROM calls WHERE id=?", (call_id,))
        if not rows:
            return None
        call = rows[0]
        call["transcript"] = json.loads(call["transcript"] or "[]")
        call["tool_calls"] = json.loads(call["tool_calls"] or "[]")
        call["config"] = json.loads(call["config"] or "{}")
        call["turns"] = self._q("SELECT * FROM turns WHERE call_id=? ORDER BY idx", (call_id,))
        return call
