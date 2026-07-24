import { useEffect, useState } from 'react'
import { uploadCSV, ingestMRA, fetchSources } from '../api'

export default function Upload() {
  const [sources, setSources] = useState<any[]>([])
  const [sourceId, setSourceId] = useState('')
  const [reportingPeriod, setReportingPeriod] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [mraPayload, setMraPayload] = useState('')
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    fetchSources().then((r) => setSources(r.results || r)).catch(() => {})
  }, [])

  const handleCSV = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!file || !sourceId) return
    try {
      const res = await uploadCSV(sourceId, file, reportingPeriod)
      setMessage(`Job ${res.job_id} created`)
      setError('')
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Upload failed')
      setMessage('')
    }
  }

  const handleMRA = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!mraPayload || !reportingPeriod) return
    try {
      const imports = JSON.parse(mraPayload)
      const res = await ingestMRA(reportingPeriod, imports)
      setMessage(`Job ${res.job_id} created`)
      setError('')
    } catch {
      setError('Invalid JSON payload')
      setMessage('')
    }
  }

  return (
    <div className="grid gap-6 md:grid-cols-2">
      <div className="rounded-xl bg-white p-6 shadow">
        <h2 className="text-xl font-semibold mb-4">CSV Upload</h2>
        {message && <p className="text-emerald-600 mb-2">{message}</p>}
        {error && <p className="text-red-600 mb-2">{error}</p>}
        <form onSubmit={handleCSV} className="space-y-4">
          <label className="block">
            <span className="text-sm font-medium">Source</span>
            <select value={sourceId} onChange={(e) => setSourceId(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required>
              <option value="">Select source</option>
              {sources.map((s) => (
                <option key={s.id} value={s.id}>{s.name} ({s.type})</option>
              ))}
            </select>
          </label>
          <label className="block">
            <span className="text-sm font-medium">Reporting period</span>
            <input type="date" value={reportingPeriod} onChange={(e) => setReportingPeriod(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
          </label>
          <label className="block">
            <span className="text-sm font-medium">CSV file</span>
            <input type="file" accept=".csv,.txt" onChange={(e) => setFile(e.target.files?.[0] || null)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
          </label>
          <button type="submit" className="w-full rounded bg-sky-600 px-4 py-2 text-white">Upload CSV</button>
        </form>
      </div>

      <div className="rounded-xl bg-white p-6 shadow">
        <h2 className="text-xl font-semibold mb-4">MRA Ingest</h2>
        {message && <p className="text-emerald-600 mb-2">{message}</p>}
        {error && <p className="text-red-600 mb-2">{error}</p>}
        <form onSubmit={handleMRA} className="space-y-4">
          <label className="block">
            <span className="text-sm font-medium">Reporting period</span>
            <input type="date" value={reportingPeriod} onChange={(e) => setReportingPeriod(e.target.value)} className="mt-1 block w-full rounded border-gray-300 p-2" required />
          </label>
          <label className="block">
            <span className="text-sm font-medium">MRA imports JSON</span>
            <textarea value={mraPayload} onChange={(e) => setMraPayload(e.target.value)} rows={8} className="mt-1 block w-full rounded border-gray-300 p-2 font-mono text-sm" required />
          </label>
          <button type="submit" className="w-full rounded bg-sky-600 px-4 py-2 text-white">Ingest MRA</button>
        </form>
      </div>
    </div>
  )
}
