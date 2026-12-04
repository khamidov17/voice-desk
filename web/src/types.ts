// Contract for the events the pipeline sends to the browser. See docs/events.md.
export type AgentState = 'listening' | 'thinking' | 'speaking' | 'ended'
export type Outcome = 'resolved' | 'ticket_created' | 'transferred' | 'abandoned'

export type CallEvent =
  | { type: 'state'; t: number; state: AgentState }
  | { type: 'transcript'; t: number; role: 'user' | 'assistant'; text: string; final: boolean; turn: number }
  | {
      type: 'tool'
      t: number
      name: string
      args: Record<string, unknown>
      status: 'started' | 'done' | 'error'
      ms?: number
      result?: string
      turn: number
    }
  | ({ type: 'latency'; t: number } & Latency)
  | { type: 'interrupted'; t: number; turn: number }
  | { type: 'call_ended'; t: number; call_id: string; outcome: Outcome; summary: string }

export interface Latency {
  turn: number
  stt_ms: number
  llm_ms: number
  tts_ms: number
  tool_ms?: number
  total_ms: number
}

export interface TranscriptLine {
  key: string
  role: 'user' | 'assistant'
  text: string
  final: boolean
  turn: number
}

export interface ToolChip {
  key: string
  name: string
  args: Record<string, unknown>
  status: 'started' | 'done' | 'error'
  ms?: number
  result?: string
  turn: number
}

export interface CallSummary {
  id: string
  started_at: string
  ended_at: string | null
  outcome: Outcome | null
  intent: string | null
  summary: string | null
  turns: number
  p50_ms: number | null
}

export interface CallDetail extends CallSummary {
  transcript: { role: 'user' | 'assistant'; text: string; t?: number }[]
  latencies: Latency[]
  tool_calls: { name: string; args: Record<string, unknown>; ms?: number; result?: string }[]
}

export interface Ticket {
  id: string
  email: string
  summary: string
  priority: 'low' | 'normal' | 'high' | 'urgent' | string
  status: string
  created_at: string
}

export type ConnState = 'idle' | 'connecting' | 'connected' | 'error' | 'closed'
