import { useEffect, useState } from 'react'
import { fetchSources, createSource, updateSource, deleteSource } from '../api'

export default function Sources() {
  const [sources, setSources] = useState<any[]>([])
  const [name, setName] = useState('')
  const [type, setType] = useState('dsp')
  const [editing, setEditing] = useState<string | null>(null)
  const [error, setError] = useState('')

  const load = async () => {
    try {
      const res = await fetchSources()
      setSources(Array.isArray(res) ? res : res.results || [])
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Failed to load sources')
    }
  }

  useEffect(() => { load() }, [])

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      await createSource({ name, type, connection: {}, config: {} })
      setName('')
      setType('dsp')
      load()
      setError('')
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Create failed')
    }
  }

  const handleUpdate = async (id: string, data: any) => {
    try {
      await updateSource(id, data)
      setEditing(null)
      load()
      setError('')
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Update failed')
    }
  }

  const handleDelete = async (id: string) => {
    if (!confirm('Delete this source?')) return
    try {
      await deleteSource(id)
      load()
      setError('')
    } catch (e: any) {
      setError(e?.response?.data?.detail || 'Delete failed')
    }
  }

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Ingestion Sources</h2>
      {error && <p className="text-red-600 mb-4">{error}</p>}
      <form onSubmit={handleCreate} className="mb-6 flex flex-wrap gap-2 rounded-xl bg-white p-4 shadow">
        <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Source name" className="rounded border-gray-300 p-2" required />
        <select value={type} onChange={(e) => setType(e.target.value)} className="rounded border-gray-300 p-2">
          <option value="dsp">DSP</option>
          <option value="broadcaster">Broadcaster</option>
          <option value="mra">MRA</option>
          <option value="other">Other</option>
        </select>
        <button type="submit" className="rounded bg-sky-600 px-4 py-2 text-white">Add</button>
      </form>
      <div className="overflow-x-auto rounded-xl bg-white shadow">
        <table className="min-w-full text-sm">
          <thead>
            <tr className="border-b">
              <th className="p-3 text-left">Name</th>
              <th className="p-3 text-left">Type</th>
              <th className="p-3 text-left">Actions</th>
            </tr>
          </thead>
          <tbody>
            {sources.map((s: any) => (
              <tr key={s.id} className="border-b">
                <td className="p-3">{editing === s.id ? <input defaultValue={s.name} onBlur={(e) => handleUpdate(s.id, { name: e.target.value })} className="rounded border-gray-300 p-1" /> : s.name}</td>
                <td className="p-3">{editing === s.id ? <select defaultValue={s.type} onChange={(e) => handleUpdate(s.id, { type: e.target.value })} className="rounded border-gray-300 p-1">
                  <option value="dsp">DSP</option>
                  <option value="broadcaster">Broadcaster</option>
                  <option value="mra">MRA</option>
                  <option value="other">Other</option>
                </select> : s.type}</td>
                <td className="p-3">
                  <button onClick={() => setEditing(s.id)} className="mr-2 rounded bg-gray-200 px-2 py-1 text-xs">Edit</button>
                  <button onClick={() => handleDelete(s.id)} className="rounded bg-red-600 px-2 py-1 text-xs text-white">Delete</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {sources.length === 0 && <p className="p-4 text-gray-500">No sources found.</p>}
      </div>
    </div>
  )
}
