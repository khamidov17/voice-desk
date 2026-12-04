import { useState } from 'react'
import { BrowserRouter, NavLink, Navigate, Route, Routes } from 'react-router-dom'
import { CallDetailPage, CallPage, HistoryPage, TicketsPage } from './pages'

export default function App() {
  const [theme, setTheme] = useState<string>(() => localStorage.getItem('theme') ?? 'auto')
  const toggle = () => {
    const dark = document.documentElement.dataset.theme === 'dark' ||
      (theme === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches)
    const next = dark ? 'light' : 'dark'
    setTheme(next)
    localStorage.setItem('theme', next)
    document.documentElement.dataset.theme = next
  }
  if (theme !== 'auto') document.documentElement.dataset.theme = theme
  return (
    <BrowserRouter>
      <header className="top">
        <span className="brand">Voice Desk</span>
        <nav>
          <NavLink to="/call">Call</NavLink>
          <NavLink to="/history">History</NavLink>
          <NavLink to="/tickets">Tickets</NavLink>
        </nav>
        <button className="ghost" onClick={toggle}>Light / dark</button>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Navigate to="/call" replace />} />
          <Route path="/call" element={<CallPage />} />
          <Route path="/history" element={<HistoryPage />} />
          <Route path="/calls/:id" element={<CallDetailPage />} />
          <Route path="/tickets" element={<TicketsPage />} />
        </Routes>
      </main>
    </BrowserRouter>
  )
}
