import { useEffect, useState } from 'react'
import { fetchClaims, updateClaim } from '../api'

export default function Claims() {
  const [claims, setClaims] = useState<any>(null)
  const [error, setError] = useState('')

  const load = async () => {
    try {
      const res = await fetchClaims({ page: 1 })
      setClaims(res)
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Failed to load claims')
    }
  }

  useEffect(() => { load() }, [])

  const handleStatusChange = async (id: string, status: string) => {
    try {
      await updateClaim(id, { claim_status: status })
      load()
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Update failed')
    }
  }

  const items = claims?.results || claims || []
  const count = claims?.count || (Array.isArray(items) ? items.length : 0)

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Unmatched Claims</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <div className="overflow-x-auto rounded-xl bg-white shadow">
        <table className="min-w-full text-sm">
          <thead>
            <tr className="border-b">
              <th className="p-3 text-left">Claim Ref</th>
              <th className="p-3 text-left">Track</th>
              <th className="p-3 text-left">Artist</th>
              <th className="p-3 text-left">Status</th>
              <th className="p-3 text-left">Actions</th>
            </tr>
          </thead>
          <tbody>
            {Array.isArray(items) && items.map((c: any) => (
              <tr key={c.id} className="border-b">
                <td className="p-3">{c.claim_ref}</td>
                <td className="p-3">{c.normalized_play?.track_title || c.id}</td>
                <td className="p-3">{c.normalized_play?.artist_name || '-'}</td>
                <td className="p-3">
                  <span className={`rounded px-2 py-1 text-xs font-medium ${c.claim_status === 'open' ? 'bg-red-100 text-red-700' : c.claim_status === 'in_review' ? 'bg-yellow-100 text-yellow-700' : c.claim_status === 'resolved' ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'}`}>
                    {c.claim_status}
                  </span>
                </td>
                <td className="p-3">
                  <select value={c.claim_status} onChange={(e) => handleStatusChange(c.id, e.target.value)} className="rounded border-gray-300 p-1">
                    <option value="open">Open</option>
                    <option value="in_review">In Review</option>
                    <option value="resolved">Resolved</option>
                    <option value="rejected">Rejected</option>
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {items.length === 0 && <p className="p-4 text-gray-500">No claims found.</p>}
      </div>
    </div>
  )
}
