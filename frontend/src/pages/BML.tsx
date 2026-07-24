import { useEffect, useState } from 'react'
import { bmlDryRun, exportAuditLogCSV } from '../api'

export default function BML() {
  const [result, setResult] = useState<any>(null)
  const [period, setPeriod] = useState('')
  const [error, setError] = useState('')

  const run = async () => {
    try {
      const res = await bmlDryRun(period || undefined)
      setResult(res)
      setError('')
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Dry run failed')
    }
  }

  const handleExport = () => exportAuditLogCSV()

  return (
    <div className="grid gap-6 md:grid-cols-2">
      <div className="rounded-xl bg-white p-6 shadow">
        <h2 className="text-xl font-semibold mb-4">BML Dry Run</h2>
        {error && <p className="text-red-600 mb-2">{error}</p>}
        <div className="flex flex-wrap gap-2 mb-4">
          <input type="date" value={period} onChange={(e) => setPeriod(e.target.value)} className="rounded border-gray-300 p-2 text-sm" />
          <button onClick={run} className="rounded bg-sky-600 px-4 py-2 text-white text-sm">Run</button>
        </div>
        {result && (
          <div className="space-y-2 text-sm">
            <p><strong>Total Lines:</strong> {result.total_lines}</p>
            <p><strong>Total Amount:</strong> MWK {parseFloat(result.total_amount).toFixed(2)}</p>
            <div className="overflow-x-auto">
              <table className="min-w-full text-xs">
                <thead>
                  <tr className="border-b">
                    <th className="p-1 text-left">Work</th>
                    <th className="p-1 text-left">Source</th>
                    <th className="p-1 text-left">Plays</th>
                    <th className="p-1 text-left">Amount</th>
                  </tr>
                </thead>
                <tbody>
                  {result.lines?.map((l: any, i: number) => (
                    <tr key={i} className="border-b">
                      <td className="p-1">{l.wipocos_work_id || '-'}</td>
                      <td className="p-1">{l.source || '-'}</td>
                      <td className="p-1">{l.play_count}</td>
                      <td className="p-1">{parseFloat(l.amount).toFixed(2)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
      <div className="rounded-xl bg-white p-6 shadow">
        <h2 className="text-xl font-semibold mb-4">Audit Log Export</h2>
        <p className="text-sm text-gray-600 mb-4">Download the full audit log as CSV for compliance and review.</p>
        <button onClick={handleExport} className="rounded bg-emerald-600 px-4 py-2 text-white text-sm">Export Audit Log CSV</button>
      </div>
    </div>
  )
}
