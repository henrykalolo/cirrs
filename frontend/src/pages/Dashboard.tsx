import { useEffect, useState } from 'react'
import { fetchMemberSummary } from '../api'

export default function Dashboard() {
  const [summary, setSummary] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchMemberSummary()
      .then(setSummary)
      .finally(() => setLoading(false))
  }, [])

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Member Earnings Dashboard</h2>
      {loading ? (
        <p>Loading earnings...</p>
      ) : (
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
      )}
    </div>
  )
}
