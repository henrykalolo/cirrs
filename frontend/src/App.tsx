import React from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import PublicDashboard from './pages/PublicDashboard'
import Login from './pages/Login'
import ProtectedRoute from './components/ProtectedRoute'
import { logout } from './api'

export default function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="p-4 bg-white shadow">
        <div className="container mx-auto flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
          <h1 className="text-xl font-semibold">CIRRS</h1>
          <nav className="flex flex-wrap gap-4 text-sky-600">
            <Link to="/">Member</Link>
            <Link to="/public">Public</Link>
            <button onClick={() => logout().then(() => window.location.href = '/login')} className="bg-transparent border-0 p-0 text-sky-600 cursor-pointer">Logout</button>
          </nav>
        </div>
      </header>
      <main className="container mx-auto p-4">
        <Routes>
          <Route path="/" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
          <Route path="/public" element={<PublicDashboard />} />
          <Route path="/login" element={<Login />} />
        </Routes>
      </main>
    </div>
  )
}
