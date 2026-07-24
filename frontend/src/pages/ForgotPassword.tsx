import { useState } from 'react'
import { requestPasswordReset } from '../api'

export default function ForgotPassword() {
  const [email, setEmail] = useState('')
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    setError('')
    setMessage('')
    try {
      const res = await requestPasswordReset(email)
      setMessage(res.detail || 'If an account exists, a reset link has been sent.')
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to request reset')
    }
  }

  return (
    <div className="max-w-md mx-auto rounded-xl bg-white p-8 shadow">
      <h2 className="text-2xl font-semibold mb-4">Reset password</h2>
      {message && <p className="text-emerald-600 mb-4">{message}</p>}
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <form onSubmit={handleSubmit} className="space-y-4">
        <label className="block">
          <span className="text-sm font-medium">Email</span>
          <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
        </label>
        <button type="submit" className="w-full rounded bg-sky-600 px-4 py-2 text-white">Send reset link</button>
      </form>
    </div>
  )
}
