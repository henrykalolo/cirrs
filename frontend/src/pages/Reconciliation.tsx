import { useEffect, useState } from 'react'
import { fetchReconciliation } from '../api'

export default function Reconciliation() {
  const [data, setData] = useState<any>(null)
  const [minConf, setMinConf] = useState('')
  const [maxConf, setMaxConf] = useState('')
  const [error, setError] = useState('')

  const load = async () => {
    try {
      const res = await fetchReconciliation({ page: 1, min_confidence: minConf || undefined, max_confidence: maxConf || undefined })
      setData(res)
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Failed to load reconciliation')
    }
  }

  useEffect(() => { load() }, [])

  const items = data?.results || data || []
  const count = data?.count || (Array.isArray(items) ? items.length : 0)

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Low-Confidence Fuzzy Matches</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <div className="mb-4 flex flex-wrap gap-2">
        <input value={minConf} onChange={(e) => setMinConf(e.target.value)} placeholder="Min confidence" type="number" className="rounded border-gray-300 p-2 text-sm" />
        <input value={maxConf} onChange={(e) => setMaxConf(e.target.value)} placeholder="Max confidence" type="number" className="rounded border-gray-300 p-2 text-sm" />
        <button onClick={load} className="rounded bg-sky-600 px-4 py-2 text-white text-sm">Filter</button>
      </div>
      <div className="overflow-x-auto rounded-xl bg-white shadow">
        <table className="min-w-full text-sm">
          <thead>
            <tr className="border-b">
              <th className="p-3 text-left">Track</th>
              <th className="p-3 text-left">Artist</th>
              <th className="p-3 text-left">ISRC</th>
              <th className="p-3 text-left">Confidence</th>
              <th className="p-3 text-left">Work ID</th>
            </tr>
          </thead>
          <tbody>
            {Array.isArray(items) && items.map((p: any) => (
              <tr key={p.id} className="border-b">
                <td className="p-3">{p.track_title}</td>
                <td className="p-3">{p.artist_name}</td>
                <td className="p-3">{p.recording_isrc || '-'}</td>
                <td className="p-3">{p.confidence_score ?? '-'}</td>
                <td className="p-3">{p.wipocos_work_id || '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {items.length === 0 && <p className="p-4 text-gray-500">No low-confidence matches found.</p>}
      </div>
    </div>
  )
}
