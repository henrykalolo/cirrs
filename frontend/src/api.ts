import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'

export const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
})

export function setAuthToken(token: string | null) {
  if (token) {
    api.defaults.headers.common.Authorization = `Bearer ${token}`
  } else {
    delete api.defaults.headers.common.Authorization
  }
}

export async function login(username: string, password: string) {
  const resp = await api.post('/token/', { username, password })
  return resp.data
}

export async function fetchMemberSummary() {
  const resp = await api.get('/ingestion/transparency/')
  return resp.data
}
