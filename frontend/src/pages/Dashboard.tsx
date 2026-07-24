import { useEffect, useState } from 'react'
import { fetchMemberSummary } from '../api'

export default function Dashboard() {
  const [summary, setSummary] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    fetchMemberSummary()
      .then(setSummary)
      .catch((e) => setError(e?.response?.data?.detail || 'Failed to load summary'))
      .finally(() => setLoading(false))
  }, [])

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Member Earnings Dashboard</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      {loading ? (
        <p>Loading earnings...</p>
      ) : summary ? (
        <div className="grid gap-4 md:grid-cols-2">
          <div className="rounded-xl bg-white p-6 shadow">
            <h3 className="text-lg font-medium">Total Collected Plays</h3>
            <p className="mt-4 text-3xl font-bold text-sky-600">{summary.total_collected_play_count}</p>
          </div>
          <div className="rounded-xl bg-white p-6 shadow">
            <h3 className="text-lg font-medium">Estimated Distributed</h3>
            <p className="mt-4 text-3xl font-bold text-emerald-600">MWK {summary.total_distributed_amount.toFixed(2)}</p>
          </div>
        </div>
      ) : (
        <p>No data available.</p>
      )}
    </div>
  )
}
