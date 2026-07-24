import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { register } from '../api'

export default function Register() {
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [email, setEmail] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    try {
      await register(username, password, email)
      navigate('/')
    } catch (err: any) {
      const detail = err?.response?.data?.detail || 'Registration failed'
      setError(detail)
    }
  }

  return (
    <div className="max-w-md mx-auto rounded-xl bg-white p-8 shadow">
      <h2 className="text-2xl font-semibold mb-4">Create account</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <form onSubmit={handleSubmit} className="space-y-4">
        <label className="block">
          <span className="text-sm font-medium">Username</span>
          <input value={username} onChange={(e) => setUsername(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
        </label>
        <label className="block">
          <span className="text-sm font-medium">Email</span>
          <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" />
        </label>
        <label className="block">
          <span className="text-sm font-medium">Password</span>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
        </label>
        <button type="submit" className="w-full rounded bg-sky-600 px-4 py-2 text-white">Sign up</button>
        <p className="text-sm text-center text-gray-600">Already have an account? <Link to="/login" className="text-sky-600">Sign in</Link></p>
      </form>
    </div>
  )
}
