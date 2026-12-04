# Browser event protocol

The pipeline emits small JSON events while a call is live. The API relays them
to the browser over `WS /ws/events/{pc_id}` (the `pc_id` is returned by
`POST /api/offer`). Every event is an object with a `type` and a `t` (unix
seconds, float). The TypeScript contract lives in `web/src/types.ts`.

Pipeline side: `build_pipeline(..., on_event=callable)` where `on_event(event: dict)`
may be sync or async. Events must be JSON serialisable.

| type | fields | meaning |
|------|--------|---------|
| `state` | `state`: `listening` \| `thinking` \| `speaking` \| `ended` | agent state |
| `transcript` | `role`: `user` \| `assistant`, `text`, `final`: bool, `turn`: int | partial (`final=false`) or final line. Partials replace the previous partial for the same role and turn. |
| `tool` | `name`, `args`: object, `status`: `started` \| `done` \| `error`, `ms`?: number, `result`?: string, `turn` | one tool call lifecycle |
| `latency` | `turn`, `stt_ms`, `llm_ms`, `tts_ms`, `tool_ms`?, `total_ms` | per-turn latency, sent when the first TTS audio byte goes out. `total_ms` is voice-to-voice (VAD end to first audio byte). |
| `interrupted` | `turn` | user barged in while the agent was speaking |
| `call_ended` | `call_id`, `outcome`: `resolved` \| `ticket_created` \| `transferred` \| `abandoned`, `summary` | final event; call is stored in SQLite |

## REST shapes

`GET /api/calls` returns a list of calls: `id`, `started_at`, `ended_at`,
`outcome`, `intent`, `summary`, `turns` (count), `p50_ms`.
`GET /api/calls/{id}` adds `transcript`: `[{role, text, t}]`,
`latencies`: `[{turn, stt_ms, llm_ms, tts_ms, tool_ms, total_ms}]`, `tool_calls`.
`GET /api/tickets` returns `id` (e.g. `RLY-409`), `email`, `summary`,
`priority`, `status`, `created_at`.

The API reads these through `voice_desk.store`; the adapter in
`voice_desk/api/routes.py` normalises whatever the store returns to the shapes above.
