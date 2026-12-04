import { mockCalls, mockSummaries, mockTickets } from './mock'
import type { CallDetail, CallSummary, Ticket } from './types'

async function get<T>(path: string, fallback: T): Promise<{ data: T; mock: boolean }> {
  try {
    const r = await fetch(path)
    if (!r.ok) throw new Error(String(r.status))
    return { data: (await r.json()) as T, mock: false }
  } catch {
    return { data: fallback, mock: true }
  }
}

export const fetchCalls = () => get<CallSummary[]>('/api/calls', mockSummaries)
export const fetchCall = (id: string) =>
  get<CallDetail>(`/api/calls/${id}`, mockCalls.find((c) => c.id === id) ?? mockCalls[0])
export const fetchTickets = () => get<Ticket[]>('/api/tickets', mockTickets)
