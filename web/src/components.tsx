import type { Latency, Outcome } from './types'

const SEGS = [
  ['stt_ms', 'STT', 'var(--stt)'],
  ['llm_ms', 'LLM', 'var(--llm)'],
  ['tts_ms', 'TTS', 'var(--tts)'],
] as const

export function Waterfall({ l }: { l: Latency }) {
  const sum = l.stt_ms + l.llm_ms + l.tts_ms + (l.tool_ms ?? 0)
  const denom = Math.max(sum, l.total_ms, 1)
  const segs: [string, string, number][] = [
    ['STT', 'var(--stt)', l.stt_ms],
    ['LLM', 'var(--llm)', l.llm_ms],
    ...(l.tool_ms ? ([['Tool', 'var(--tool)', l.tool_ms]] as [string, string, number][]) : []),
    ['TTS', 'var(--tts)', l.tts_ms],
  ]
  return (
    <div className="wf" data-testid="waterfall">
      <div className="row">
        <span>Turn {l.turn}</span>
        <span className="total">{Math.round(l.total_ms)} ms voice-to-voice</span>
      </div>
      <div className="bar" title={segs.map((s) => `${s[0]} ${Math.round(s[2])}ms`).join(' | ')}>
        {segs.map(([n, c, v]) => (
          <span key={n} style={{ width: `${(v / denom) * 100}%`, background: c }} title={`${n} ${Math.round(v)} ms`} />
        ))}
      </div>
      <div className="legend">
        {segs.map(([n, c, v]) => (
          <span key={n}><i style={{ background: c }} />{n} {Math.round(v)} ms</span>
        ))}
      </div>
    </div>
  )
}

export function LatencyChart({ items }: { items: Latency[] }) {
  const max = Math.max(...items.map((i) => i.total_ms), 1)
  return (
    <div className="chart" aria-label="Latency per turn">
      {items.map((l) => (
        <div className="col" key={l.turn} title={`Turn ${l.turn}: ${Math.round(l.total_ms)} ms`}>
          {SEGS.map(([k, , c]) => (
            <div key={k} style={{ height: `${(l[k] / max) * 100}%`, background: c }} />
          ))}
        </div>
      ))}
    </div>
  )
}

export function OutcomeBadge({ outcome }: { outcome: Outcome | null }) {
  if (!outcome) return <span className="badge abandoned">in progress</span>
  return <span className={`badge ${outcome}`}>{outcome.replace('_', ' ')}</span>
}

export const fmtTime = (iso: string) => new Date(iso).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' })
