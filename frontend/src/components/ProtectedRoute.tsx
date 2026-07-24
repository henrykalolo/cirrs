import { Navigate } from 'react-router-dom'
import { logout } from '../api'

export default function ProtectedRoute({ children }: { children: JSX.Element }) {
  const token = localStorage.getItem('cirrs_access_token')
  if (!token) {
    return <Navigate to="/login" replace />
  }
  return children
}
