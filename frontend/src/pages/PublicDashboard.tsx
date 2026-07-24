import { useEffect, useState } from 'react'
import { fetchMemberSummary } from '../api'

export default function PublicDashboard() {
  const [summary, setSummary] = useState<any>(null)
  const [error, setError] = useState('')
  useEffect(() => {
    fetchMemberSummary()
      .then(setSummary)
      .catch((e) => setError(e?.response?.data?.detail || 'Failed to load summary'))
  }, [])

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Public Transparency Dashboard</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      {summary && (
        <div className="grid gap-4 md:grid-cols-2">
          <div className="rounded-xl bg-white p-6 shadow">
            <h3 className="text-lg font-medium">Aggregated Plays</h3>
            <p className="mt-4 text-3xl font-bold">{summary.total_collected_play_count}</p>
          </div>
          <div className="rounded-xl bg-white p-6 shadow">
            <h3 className="text-lg font-medium">Estimated Distributed</h3>
            <p className="mt-4 text-3xl font-bold">MWK {summary.total_distributed_amount.toFixed(2)}</p>
          </div>
        </div>
      )}
      {!summary && !error && <p>Loading...</p>}
      <div className="mt-8 rounded-xl bg-white p-6 shadow">
        <h3 className="text-lg font-medium">Methodology</h3>
        <p className="mt-2 text-sm text-gray-600">All usage data is normalized and matched via ISRC/ISWC. Distribution amounts are calculated from verified play counts using published royalty rates.</p>
      </div>
    </div>
  )
}
