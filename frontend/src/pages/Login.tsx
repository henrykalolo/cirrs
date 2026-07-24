import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { login, setAuthToken } from '../api'

export default function Login() {
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    try {
      const data = await login(username, password)
      setAuthToken(data.access)
      localStorage.setItem('cirrs_token', data.access)
      navigate('/')
    } catch (err) {
      setError('Login failed')
    }
  }

  return (
    <div className="max-w-md mx-auto rounded-xl bg-white p-8 shadow">
      <h2 className="text-2xl font-semibold mb-4">Member login</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <form onSubmit={handleSubmit} className="space-y-4">
        <label className="block">
          <span className="text-sm font-medium">Username</span>
          <input value={username} onChange={(e) => setUsername(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" />
        </label>
        <label className="block">
          <span className="text-sm font-medium">Password</span>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" />
        </label>
        <button type="submit" className="w-full rounded bg-sky-600 px-4 py-2 text-white">Sign in</button>
      </form>
    </div>
  )
}
