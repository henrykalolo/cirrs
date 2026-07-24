import { useEffect, useState } from 'react'
import { fetchDistributionBatches, fetchDistributionLines, exportPlaysCSV } from '../api'

export default function Export() {
  const [batches, setBatches] = useState<any>(null)
  const [selectedBatch, setSelectedBatch] = useState<string | null>(null)
  const [lines, setLines] = useState<any>(null)
  const [error, setError] = useState('')

  const loadBatches = async () => {
    try {
      const res = await fetchDistributionBatches({ page: 1 })
      setBatches(res)
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Failed to load batches')
    }
  }

  useEffect(() => { loadBatches() }, [])

  const handleBatchClick = async (id: string) => {
    setSelectedBatch(id)
    try {
      const res = await fetchDistributionLines(id, { page: 1 })
      setLines(res)
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Failed to load lines')
    }
  }

  const handleExport = () => exportPlaysCSV()

  return (
    <div className="grid gap-6 md:grid-cols-2">
      <div className="rounded-xl bg-white p-6 shadow">
        <h2 className="text-xl font-semibold mb-4">Distribution Batches</h2>
        {error && <p className="text-red-600 mb-2">{error}</p>}
        <button onClick={handleExport} className="mb-4 rounded bg-emerald-600 px-4 py-2 text-white text-sm">Export Plays CSV</button>
        <ul className="space-y-2">
          {batches?.results || batches ? (batches.results || batches).map((b: any) => (
            <li key={b.id} onClick={() => handleBatchClick(b.id)} className={`cursor-pointer rounded p-2 ${selectedBatch === b.id ? 'bg-sky-50 border border-sky-200' : 'bg-gray-50'}`}>
              <div className="font-medium">{b.reporting_period}</div>
              <div className="text-xs text-gray-500">{b.status} — {b.total_lines} lines — MWK {parseFloat(b.total_amount).toFixed(2)}</div>
            </li>
          )) : <p className="text-gray-500">No batches.</p>}
        </ul>
      </div>
      <div className="rounded-xl bg-white p-6 shadow">
        <h2 className="text-xl font-semibold mb-4">Distribution Lines</h2>
        {!selectedBatch && <p className="text-gray-500">Select a batch to view lines.</p>}
        {selectedBatch && (
          <div className="overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead>
                <tr className="border-b">
                  <th className="p-2 text-left">Work ID</th>
                  <th className="p-2 text-left">Source</th>
                  <th className="p-2 text-left">Plays</th>
                  <th className="p-2 text-left">Amount</th>
                </tr>
              </thead>
              <tbody>
                {lines?.results || lines ? (lines.results || lines).map((l: any) => (
                  <tr key={l.id} className="border-b">
                    <td className="p-2">{l.wipocos_work_id || '-'}</td>
                    <td className="p-2">{l.source_name}</td>
                    <td className="p-2">{l.play_count}</td>
                    <td className="p-2">{parseFloat(l.amount).toFixed(2)}</td>
                  </tr>
                )) : <tr><td colSpan={4} className="p-2 text-gray-500">No lines.</td></tr>}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  )
}
