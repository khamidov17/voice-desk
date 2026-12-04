import { useCallback, useEffect, useRef, useState } from 'react'
import { runMockCall } from './mock'
import type { AgentState, CallEvent, ConnState, Latency, Outcome, ToolChip, TranscriptLine } from './types'

export interface CallView {
  conn: ConnState
  agent: AgentState
  level: number
  lines: TranscriptLine[]
  tools: ToolChip[]
  latencies: Latency[]
  ended: { outcome: Outcome; summary: string } | null
  error: string | null
  mock: boolean
}

const initial: CallView = {
  conn: 'idle', agent: 'listening', level: 0, lines: [], tools: [], latencies: [],
  ended: null, error: null, mock: false,
}

export function reduceEvent(v: CallView, e: CallEvent): CallView {
  switch (e.type) {
    case 'state':
      return { ...v, agent: e.state }
    case 'transcript': {
      const key = `${e.role}-${e.turn}`
      const line: TranscriptLine = { key, role: e.role, text: e.text, final: e.final, turn: e.turn }
      const i = v.lines.findIndex((l) => l.key === key && !l.final)
      if (i >= 0) {
        const lines = v.lines.slice()
        lines[i] = line
        return { ...v, lines }
      }
      // assistant text arrives in sentence chunks: extend the finished line of the same turn
      const j = v.lines.findIndex((l) => l.key === key)
      if (j >= 0 && e.role === 'assistant') {
        const lines = v.lines.slice()
        lines[j] = { ...line, text: e.final ? `${lines[j].text} ${e.text}`.trim() : e.text }
        return { ...v, lines }
      }
      return { ...v, lines: [...v.lines, line] }
    }
    case 'tool': {
      const key = `${e.turn}-${e.name}`
      const chip: ToolChip = { key, name: e.name, args: e.args, status: e.status, ms: e.ms, result: e.result, turn: e.turn }
      const i = v.tools.findIndex((c) => c.key === key && c.status === 'started')
      if (i >= 0) {
        const tools = v.tools.slice()
        tools[i] = chip
        return { ...v, tools }
      }
      return { ...v, tools: [...v.tools, chip] }
    }
    case 'latency':
      return { ...v, latencies: [...v.latencies.filter((l) => l.turn !== e.turn), e] }
    case 'interrupted':
      return { ...v, agent: 'listening' }
    case 'call_ended':
      return { ...v, agent: 'ended', ended: { outcome: e.outcome, summary: e.summary } }
  }
}

export function useCall() {
  const [view, setView] = useState<CallView>(initial)
  const pc = useRef<RTCPeerConnection | null>(null)
  const ws = useRef<WebSocket | null>(null)
  const stream = useRef<MediaStream | null>(null)
  const audioEl = useRef<HTMLAudioElement | null>(null)
  const raf = useRef(0)
  const audioCtx = useRef<AudioContext | null>(null)
  const stopMock = useRef<(() => void) | null>(null)

  const apply = useCallback((e: CallEvent) => setView((v) => reduceEvent(v, e)), [])

  const cleanup = useCallback(() => {
    cancelAnimationFrame(raf.current)
    stopMock.current?.()
    stopMock.current = null
    ws.current?.close()
    ws.current = null
    pc.current?.close()
    pc.current = null
    stream.current?.getTracks().forEach((t) => t.stop())
    stream.current = null
    void audioCtx.current?.close()
    audioCtx.current = null
    if (audioEl.current) audioEl.current.srcObject = null
  }, [])

  useEffect(() => cleanup, [cleanup])

  const meter = useCallback((s: MediaStream) => {
    const ctx = new AudioContext()
    audioCtx.current = ctx
    const an = ctx.createAnalyser()
    an.fftSize = 512
    ctx.createMediaStreamSource(s).connect(an)
    const buf = new Uint8Array(an.fftSize)
    const tick = () => {
      an.getByteTimeDomainData(buf)
      let sum = 0
      for (const b of buf) sum += ((b - 128) / 128) ** 2
      const rms = Math.sqrt(sum / buf.length)
      setView((v) => ({ ...v, level: Math.min(1, rms * 4) }))
      raf.current = requestAnimationFrame(tick)
    }
    tick()
  }, [])

  const start = useCallback(async () => {
    setView({ ...initial, conn: 'connecting' })
    try {
      const s = await navigator.mediaDevices.getUserMedia({
        audio: { echoCancellation: true, noiseSuppression: true },
      })
      stream.current = s
      meter(s)
      const conn = new RTCPeerConnection({ iceServers: [{ urls: 'stun:stun.l.google.com:19302' }] })
      pc.current = conn
      s.getTracks().forEach((t) => conn.addTrack(t, s))
      conn.ontrack = (ev) => {
        if (audioEl.current) {
          audioEl.current.srcObject = ev.streams[0]
          void audioEl.current.play().catch(() => undefined)
        }
      }
      conn.onconnectionstatechange = () => {
        const st = conn.connectionState
        if (st === 'connected') setView((v) => ({ ...v, conn: 'connected' }))
        if (st === 'failed') setView((v) => ({ ...v, conn: 'error', error: 'Connection failed' }))
        if (st === 'closed' || st === 'disconnected') setView((v) => ({ ...v, conn: 'closed' }))
      }
      conn.createDataChannel('events')
      const offer = await conn.createOffer()
      await conn.setLocalDescription(offer)
      await new Promise<void>((res) => {
        if (conn.iceGatheringState === 'complete') return res()
        const t = setTimeout(res, 2000)
        conn.onicegatheringstatechange = () => {
          if (conn.iceGatheringState === 'complete') { clearTimeout(t); res() }
        }
      })
      const r = await fetch('/api/offer', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sdp: conn.localDescription?.sdp, type: conn.localDescription?.type }),
      })
      if (!r.ok) throw new Error(`offer failed (${r.status})`)
      const ans = (await r.json()) as { sdp: string; type: RTCSdpType; pc_id: string }
      await conn.setRemoteDescription({ sdp: ans.sdp, type: ans.type })
      const proto = location.protocol === 'https:' ? 'wss' : 'ws'
      const sock = new WebSocket(`${proto}://${location.host}/ws/events/${encodeURIComponent(ans.pc_id)}`)
      ws.current = sock
      sock.onmessage = (m) => apply(JSON.parse(m.data as string) as CallEvent)
    } catch (err) {
      cleanup()
      setView({ ...initial, conn: 'error', error: err instanceof Error ? err.message : String(err) })
    }
  }, [apply, cleanup, meter])

  const startMock = useCallback(() => {
    cleanup()
    setView({ ...initial, conn: 'connected', mock: true })
    stopMock.current = runMockCall(apply)
  }, [apply, cleanup])

  const stop = useCallback(() => {
    cleanup()
    setView((v) => ({ ...v, conn: 'closed', level: 0 }))
  }, [cleanup])

  return { view, start, stop, startMock, audioEl }
}
