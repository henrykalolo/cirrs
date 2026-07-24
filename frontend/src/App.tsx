import React from 'react'
import { Routes, Route, Link, useLocation } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import PublicDashboard from './pages/PublicDashboard'
import Login from './pages/Login'
import Register from './pages/Register'
import ForgotPassword from './pages/ForgotPassword'
import ResetPassword from './pages/ResetPassword'
import Upload from './pages/Upload'
import Claims from './pages/Claims'
import Sources from './pages/Sources'
import Plays from './pages/Plays'
import Reconciliation from './pages/Reconciliation'
import BML from './pages/BML'
import Export from './pages/Export'
import ProtectedRoute from './components/ProtectedRoute'
import { logout } from './api'

const navLink = (to: string, label: string) => (
  <Link key={to} to={to} className="text-sky-600 hover:underline">{label}</Link>
)

export default function App() {
  const location = useLocation()
  const isAuth = location.pathname !== '/login' && location.pathname !== '/register' && !location.pathname.startsWith('/reset-password')

  return (
    <div className="min-h-screen bg-gray-50">
      {isAuth && (
        <header className="p-4 bg-white shadow">
          <div className="container mx-auto flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
            <h1 className="text-xl font-semibold">CIRRS</h1>
            <nav className="flex flex-wrap gap-4">
              {navLink('/', 'Dashboard')}
              {navLink('/upload', 'Upload')}
              {navLink('/claims', 'Claims')}
              {navLink('/sources', 'Sources')}
              {navLink('/plays', 'Plays')}
              {navLink('/reconciliation', 'Reconciliation')}
              {navLink('/bml', 'BML')}
              {navLink('/export', 'Export')}
              {navLink('/public', 'Public')}
              <button onClick={() => logout().then(() => window.location.href = '/login')} className="bg-transparent border-0 p-0 text-sky-600 cursor-pointer">Logout</button>
            </nav>
          </div>
        </header>
      )}
      <main className="container mx-auto p-4">
        <Routes>
          <Route path="/" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
          <Route path="/public" element={<PublicDashboard />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/forgot-password" element={<ForgotPassword />} />
          <Route path="/reset-password/:uid/:token" element={<ResetPassword />} />
          <Route path="/upload" element={<ProtectedRoute><Upload /></ProtectedRoute>} />
          <Route path="/claims" element={<ProtectedRoute><Claims /></ProtectedRoute>} />
          <Route path="/sources" element={<ProtectedRoute><Sources /></ProtectedRoute>} />
          <Route path="/plays" element={<ProtectedRoute><Plays /></ProtectedRoute>} />
          <Route path="/reconciliation" element={<ProtectedRoute><Reconciliation /></ProtectedRoute>} />
          <Route path="/bml" element={<ProtectedRoute><BML /></ProtectedRoute>} />
          <Route path="/export" element={<ProtectedRoute><Export /></ProtectedRoute>} />
        </Routes>
      </main>
    </div>
  )
}
