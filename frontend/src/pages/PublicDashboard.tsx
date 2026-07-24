import { useEffect, useState } from 'react'
import { fetchMemberSummary } from '../api'

export default function PublicDashboard() {
  const [summary, setSummary] = useState<any>(null)
  useEffect(() => {
    fetchMemberSummary().then(setSummary)
  }, [])

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Public Transparency Dashboard</h2>
      <div className="grid gap-4 md:grid-cols-2">
        <div className="rounded-xl bg-white p-6 shadow">
          <h3 className="text-lg font-medium">Aggregated Plays</h3>
          <p className="mt-4 text-3xl font-bold">{summary?.total_collected_play_count ?? '0'}</p>
        </div>
        <div className="rounded-xl bg-white p-6 shadow">
          <h3 className="text-lg font-medium">Estimated Distributed</h3>
          <p className="mt-4 text-3xl font-bold">MWK {summary?.total_distributed_amount?.toFixed(2) ?? '0.00'}</p>
        </div>
      </div>
      <div className="mt-8 rounded-xl bg-white p-6 shadow">
        <h3 className="text-lg font-medium">Methodology</h3>
        <p className="mt-2 text-sm text-gray-600">All usage data is normalized and matched via ISRC/ISWC. Distribution amounts are calculated from verified play counts using published royalty rates.</p>
      </div>
    </div>
  )
}
