import type { CallDetail, CallEvent, CallSummary, Ticket } from './types'

const now = Date.now()
const iso = (minAgo: number) => new Date(now - minAgo * 60000).toISOString()

export const mockCalls: CallDetail[] = [
  {
    id: 'c-1042', started_at: iso(12), ended_at: iso(10), outcome: 'resolved', intent: 'password_reset',
    summary: 'Caller asked how to reset a password; agent read the steps from the help center.',
    turns: 2, p50_ms: 1180,
    transcript: [
      { role: 'user', text: 'How do I reset my password?' },
      { role: 'assistant', text: 'Open Settings, choose Security, then tap Reset password. We will email you a link.' },
      { role: 'user', text: 'Great, thanks.' },
      { role: 'assistant', text: 'Happy to help. Goodbye.' },
    ],
    latencies: [
      { turn: 1, stt_ms: 210, llm_ms: 540, tts_ms: 260, total_ms: 1010 },
      { turn: 2, stt_ms: 180, llm_ms: 610, tts_ms: 290, total_ms: 1080 },
    ],
    tool_calls: [{ name: 'search_help_center', args: { query: 'reset password' }, ms: 95 }],
  },
  {
    id: 'c-1041', started_at: iso(95), ended_at: iso(92), outcome: 'ticket_created', intent: 'billing',
    summary: 'Double charge reported; ticket RLY-412 opened at high priority.',
    turns: 3, p50_ms: 1420,
    transcript: [
      { role: 'user', text: 'I was charged twice this month.' },
      { role: 'assistant', text: 'Sorry about that. Can I get your email address?' },
      { role: 'user', text: 'sam at example dot com' },
      { role: 'assistant', text: 'I opened ticket R L Y four one two for you.' },
    ],
    latencies: [
      { turn: 1, stt_ms: 230, llm_ms: 620, tts_ms: 300, total_ms: 1150 },
      { turn: 2, stt_ms: 250, llm_ms: 700, tts_ms: 310, tool_ms: 120, total_ms: 1380 },
      { turn: 3, stt_ms: 240, llm_ms: 760, tts_ms: 330, tool_ms: 180, total_ms: 1510 },
    ],
    tool_calls: [{ name: 'create_ticket', args: { email: 'sam@example.com', priority: 'high' }, ms: 180 }],
  },
  {
    id: 'c-1040', started_at: iso(300), ended_at: iso(298), outcome: 'transferred', intent: 'complaint',
    summary: 'Frustrated caller asked for a person; transferred with transcript.',
    turns: 2, p50_ms: 1290,
    transcript: [{ role: 'user', text: 'Let me talk to a human!' }, { role: 'assistant', text: 'Connecting you now.' }],
    latencies: [{ turn: 1, stt_ms: 220, llm_ms: 500, tts_ms: 280, total_ms: 1000 }],
    tool_calls: [{ name: 'transfer_to_human', args: { reason: 'angry caller' }, ms: 60 }],
  },
]

export const mockSummaries: CallSummary[] = mockCalls

export const mockTickets: Ticket[] = [
  { id: 'RLY-412', email: 'sam@example.com', summary: 'Charged twice this month', priority: 'high', status: 'open', created_at: iso(92) },
  { id: 'RLY-409', email: 'lee@example.com', summary: 'Cannot export report to CSV', priority: 'normal', status: 'in_progress', created_at: iso(900) },
  { id: 'RLY-401', email: 'ana@example.com', summary: 'Invite email never arrived', priority: 'low', status: 'resolved', created_at: iso(3000) },
]

/** Plays a scripted fake call so the UI can be seen without a backend. */
export function runMockCall(emit: (e: CallEvent) => void): () => void {
  const timers: number[] = []
  const at = (ms: number, e: CallEvent | (() => CallEvent)) =>
    timers.push(window.setTimeout(() => emit(typeof e === 'function' ? e() : e), ms))
  const t = () => Date.now() / 1000
  at(200, { type: 'state', t: t(), state: 'listening' })
  at(1200, { type: 'transcript', t: t(), role: 'user', text: 'I need to check', final: false, turn: 1 })
  at(1800, { type: 'transcript', t: t(), role: 'user', text: 'I need to check on ticket R L Y four oh nine', final: false, turn: 1 })
  at(2400, { type: 'transcript', t: t(), role: 'user', text: 'I need to check on ticket R L Y four oh nine.', final: true, turn: 1 })
  at(2450, { type: 'state', t: t(), state: 'thinking' })
  at(2700, { type: 'tool', t: t(), name: 'get_ticket_status', args: { ticket_id: 'RLY-409' }, status: 'started', turn: 1 })
  at(2900, { type: 'tool', t: t(), name: 'get_ticket_status', args: { ticket_id: 'RLY-409' }, status: 'done', ms: 140, result: 'in_progress', turn: 1 })
  at(3300, { type: 'state', t: t(), state: 'speaking' })
  at(3350, { type: 'transcript', t: t(), role: 'assistant', text: 'Ticket R L Y four oh nine is in progress.', final: true, turn: 1 })
  at(3400, { type: 'latency', t: t(), turn: 1, stt_ms: 220, llm_ms: 610, tts_ms: 270, tool_ms: 140, total_ms: 1240 })
  at(5200, { type: 'state', t: t(), state: 'listening' })
  return () => timers.forEach(clearTimeout)
}
