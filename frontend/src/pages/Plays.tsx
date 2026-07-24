import { useEffect, useState } from 'react'
import { fetchPlays, submitDistribution } from '../api'

export default function Plays() {
  const [data, setData] = useState<any>(null)
  const [sourceId, setSourceId] = useState('')
  const [period, setPeriod] = useState('')
  const [error, setError] = useState('')

  const load = async () => {
    try {
      const res = await fetchPlays({ page: 1, source_id: sourceId || undefined, reporting_period: period || undefined })
      setData(res)
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Failed to load plays')
    }
  }

  useEffect(() => { load() }, [])

  const handleDistribute = async () => {
    try {
      await submitDistribution(period || undefined)
      alert('Distribution submitted')
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Distribution failed')
    }
  }

  const items = data?.results || data || []
  const count = data?.count || (Array.isArray(items) ? items.length : 0)

  return (
    <div>
      <div className="flex flex-wrap items-center gap-2 mb-4">
        <h2 className="text-2xl font-semibold mr-auto">Normalized Plays</h2>
        <input value={sourceId} onChange={(e) => setSourceId(e.target.value)} placeholder="Source ID" className="rounded border-gray-300 p-2 text-sm" />
        <input type="date" value={period} onChange={(e) => setPeriod(e.target.value)} className="rounded border-gray-300 p-2 text-sm" />
        <button onClick={load} className="rounded bg-sky-600 px-4 py-2 text-white text-sm">Filter</button>
        <button onClick={handleDistribute} className="rounded bg-emerald-600 px-4 py-2 text-white text-sm">Run Distribution</button>
      </div>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <div className="overflow-x-auto rounded-xl bg-white shadow">
        <table className="min-w-full text-sm">
          <thead>
            <tr className="border-b">
              <th className="p-3 text-left">Source</th>
              <th className="p-3 text-left">Track</th>
              <th className="p-3 text-left">Artist</th>
              <th className="p-3 text-left">ISRC</th>
              <th className="p-3 text-left">Plays</th>
              <th className="p-3 text-left">Period</th>
              <th className="p-3 text-left">Matched</th>
            </tr>
          </thead>
          <tbody>
            {Array.isArray(items) && items.map((p: any) => (
              <tr key={p.id} className="border-b">
                <td className="p-3">{p.source?.name || p.source}</td>
                <td className="p-3">{p.track_title}</td>
                <td className="p-3">{p.artist_name}</td>
                <td className="p-3">{p.recording_isrc || '-'}</td>
                <td className="p-3">{p.play_count}</td>
                <td className="p-3">{p.reporting_period}</td>
                <td className="p-3">{p.matched ? 'Yes' : 'No'}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {items.length === 0 && <p className="p-4 text-gray-500">No plays found.</p>}
      </div>
    </div>
  )
}
