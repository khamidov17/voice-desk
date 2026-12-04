import { useEffect, useRef, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { fetchCall, fetchCalls, fetchTickets } from './api'
import { LatencyChart, OutcomeBadge, Waterfall, fmtTime } from './components'
import type { CallDetail, CallSummary, Ticket } from './types'
import { useCall } from './useCall'

export function CallPage() {
  const { view, start, stop, startMock, audioEl } = useCall()
  const live = view.conn === 'connected' || view.conn === 'connecting'
  const endRef = useRef<HTMLDivElement>(null)
  useEffect(() => { endRef.current?.scrollIntoView({ block: 'end' }) }, [view.lines])
  const last = view.latencies[view.latencies.length - 1]
  return (
    <>
      <audio ref={audioEl} autoPlay />
      <div className="callbar card">
        <button
          className={`callbtn ${live ? 'live' : ''}`}
          onClick={live ? stop : start}
          disabled={view.conn === 'connecting'}
          aria-label={live ? 'End call' : 'Start call'}
        >
          {view.conn === 'connecting' ? '...' : live ? 'End' : 'Call'}
        </button>
        <div className="status">
          <span className="pill" data-testid="conn">
            <span className={`dot ${view.conn}`} />
            {view.conn}{view.conn === 'connected' ? ` / agent ${view.agent}` : ''}{view.mock ? ' (demo)' : ''}
          </span>
          <div className="meter" aria-label="Microphone level"><div style={{ width: `${view.level * 100}%` }} /></div>
          {view.error && <span className="err">{view.error}</span>}
          {view.ended && <span className="note">Call ended: <OutcomeBadge outcome={view.ended.outcome} /> {view.ended.summary}</span>}
        </div>
        {!live && <button className="ghost" onClick={startMock}>Play demo</button>}
      </div>
      <div className="grid">
        <section className="card">
          <h2>Live transcript</h2>
          <div className="transcript" data-testid="transcript">
            {view.lines.length === 0 && <div className="empty">Press Call and start talking.</div>}
            {view.lines.map((l) => (
              <div key={l.key + l.final} className={`line ${l.role} ${l.final ? '' : 'partial'}`}>
                <small>{l.role === 'user' ? 'You' : 'Relay'}</small>{l.text}
              </div>
            ))}
            <div ref={endRef} />
          </div>
          {view.tools.length > 0 && (
            <>
              <h2 style={{ marginTop: 16 }}>Tool calls</h2>
              <div className="chips" data-testid="tools">
                {view.tools.map((t) => (
                  <span key={t.key + t.status} className={`chip ${t.status}`} title={t.result}>
                    <b>{t.name}</b>({Object.values(t.args).join(', ')}){t.ms != null ? ` ${Math.round(t.ms)} ms` : ' ...'}
                  </span>
                ))}
              </div>
            </>
          )}
        </section>
        <section className="card">
          <h2>Latency</h2>
          {view.latencies.length === 0 ? <div className="empty">Per-turn timings appear here.</div> : (
            <>
              {last && <div className="total" style={{ fontSize: 28, marginBottom: 12 }}>{Math.round(last.total_ms)} ms</div>}
              {view.latencies.slice().reverse().map((l) => <Waterfall key={l.turn} l={l} />)}
            </>
          )}
        </section>
      </div>
    </>
  )
}

export function HistoryPage() {
  const [calls, setCalls] = useState<CallSummary[]>([])
  const [mock, setMock] = useState(false)
  useEffect(() => { void fetchCalls().then((r) => { setCalls(r.data); setMock(r.mock) }) }, [])
  return (
    <>
      <h1>Call history</h1>
      {mock && <p className="note">API not reachable: showing sample data.</p>}
      <div className="card">
        <table>
          <thead><tr><th>Started</th><th>Intent</th><th>Outcome</th><th>Turns</th><th>p50 latency</th><th /></tr></thead>
          <tbody>
            {calls.map((c) => (
              <tr key={c.id}>
                <td>{fmtTime(c.started_at)}</td><td>{c.intent ?? '-'}</td>
                <td><OutcomeBadge outcome={c.outcome} /></td><td>{c.turns}</td>
                <td>{c.p50_ms ? `${Math.round(c.p50_ms)} ms` : '-'}</td>
                <td><Link to={`/calls/${c.id}`}>Open</Link></td>
              </tr>
            ))}
            {calls.length === 0 && <tr><td colSpan={6} className="empty">No calls yet.</td></tr>}
          </tbody>
        </table>
      </div>
    </>
  )
}

export function CallDetailPage() {
  const { id = '' } = useParams()
  const [c, setC] = useState<CallDetail | null>(null)
  useEffect(() => { void fetchCall(id).then((r) => setC(r.data)) }, [id])
  if (!c) return <p className="note">Loading...</p>
  return (
    <>
      <Link className="back" to="/history">Back to calls</Link>
      <h1>Call {c.id} <OutcomeBadge outcome={c.outcome} /></h1>
      <p className="note">{c.summary}</p>
      <div className="grid">
        <section className="card">
          <h2>Transcript</h2>
          <div className="transcript">
            {c.transcript.map((l, i) => (
              <div key={i} className={`line ${l.role}`}><small>{l.role === 'user' ? 'Caller' : 'Relay'}</small>{l.text}</div>
            ))}
          </div>
          {c.tool_calls.length > 0 && (
            <div className="chips" style={{ marginTop: 14 }}>
              {c.tool_calls.map((t, i) => <span key={i} className="chip"><b>{t.name}</b>({Object.values(t.args).join(', ')})</span>)}
            </div>
          )}
        </section>
        <section className="card">
          <h2>Latency per turn</h2>
          <LatencyChart items={c.latencies} />
          <div style={{ marginTop: 16 }}>{c.latencies.map((l) => <Waterfall key={l.turn} l={l} />)}</div>
        </section>
      </div>
    </>
  )
}

export function TicketsPage() {
  const [t, setT] = useState<Ticket[]>([])
  const [mock, setMock] = useState(false)
  useEffect(() => { void fetchTickets().then((r) => { setT(r.data); setMock(r.mock) }) }, [])
  return (
    <>
      <h1>Tickets</h1>
      {mock && <p className="note">API not reachable: showing sample data.</p>}
      <div className="card">
        <table>
          <thead><tr><th>ID</th><th>Email</th><th>Summary</th><th>Priority</th><th>Status</th><th>Created</th></tr></thead>
          <tbody>
            {t.map((x) => (
              <tr key={x.id}>
                <td><b>{x.id}</b></td><td>{x.email}</td><td>{x.summary}</td>
                <td><span className={`badge ${x.priority}`}>{x.priority}</span></td>
                <td>{x.status}</td><td>{fmtTime(x.created_at)}</td>
              </tr>
            ))}
            {t.length === 0 && <tr><td colSpan={6} className="empty">No tickets yet.</td></tr>}
          </tbody>
        </table>
      </div>
    </>
  )
}
