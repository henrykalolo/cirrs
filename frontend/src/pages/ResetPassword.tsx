import { useState } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import { confirmPasswordReset } from '../api'

export default function ResetPassword() {
  const { uid, token } = useParams()
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    try {
      await confirmPasswordReset(uid!, token!, password)
      navigate('/login')
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Invalid or expired token')
    }
  }

  return (
    <div className="max-w-md mx-auto rounded-xl bg-white p-8 shadow">
      <h2 className="text-2xl font-semibold mb-4">Set new password</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <form onSubmit={handleSubmit} className="space-y-4">
        <label className="block">
          <span className="text-sm font-medium">New password</span>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
        </label>
        <button type="submit" className="w-full rounded bg-sky-600 px-4 py-2 text-white">Reset password</button>
        <p className="text-sm text-center text-gray-600"><Link to="/login" className="text-sky-600">Back to login</Link></p>
      </form>
    </div>
  )
}
