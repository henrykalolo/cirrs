import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'

export const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
  withCredentials: true,
})

let isRefreshing = false
let refreshSubscribers: ((token: string) => void)[] = []

function subscribeTokenRefresh(cb: (token: string) => void) {
  refreshSubscribers.push(cb)
}

function onTokenRefreshed(token: string) {
  refreshSubscribers = []
}

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('cirrs_access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config
    if (error.response?.status === 401 && !originalRequest._retry) {
      if (isRefreshing) {
        return new Promise((resolve) => {
          subscribeTokenRefresh((token) => {
            originalRequest.headers.Authorization = `Bearer ${token}`
            resolve(api(originalRequest))
          })
        })
      }

      originalRequest._retry = true
      isRefreshing = true

      try {
        const resp = await api.post('/auth/refresh/')
        const access = resp.data.access
        localStorage.setItem('cirrs_access_token', access)
        originalRequest.headers.Authorization = `Bearer ${access}`
        onTokenRefreshed(access)
        return api(originalRequest)
      } catch (e) {
        localStorage.removeItem('cirrs_access_token')
        delete api.defaults.headers.common.Authorization
        return Promise.reject(e)
      } finally {
        isRefreshing = false
        refreshSubscribers = []
      }
    }
    return Promise.reject(error)
  }
)

export function setAuthToken(token: string | null) {
  if (token) {
    api.defaults.headers.common.Authorization = `Bearer ${token}`
    localStorage.setItem('cirrs_access_token', token)
  } else {
    delete api.defaults.headers.common.Authorization
    localStorage.removeItem('cirrs_access_token')
  }
}

export async function login(username: string, password: string) {
  const resp = await api.post('/auth/login/', { username, password })
  const access = resp.data.access
  localStorage.setItem('cirrs_access_token', access)
  return resp.data
}

export async function register(username: string, password: string, email?: string) {
  const resp = await api.post('/auth/register/', { username, password, email })
  return resp.data
}

export async function logout() {
  await api.post('/auth/logout/')
  localStorage.removeItem('cirrs_access_token')
  delete api.defaults.headers.common.Authorization
}

export async function fetchMemberSummary() {
  const resp = await api.get('/ingestion/transparency/')
  return resp.data
}

export async function uploadCSV(sourceId: string, file: File, reportingPeriod?: string) {
  const form = new FormData()
  form.append('file', file)
  form.append('ingestion_source', sourceId)
  if (reportingPeriod) form.append('reporting_period', reportingPeriod)
  const resp = await api.post('/ingestion/upload/csv/', form, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return resp.data
}

export async function ingestMRA(reportingPeriod: string, imports: any[]) {
  const resp = await api.post('/ingestion/mra/ingest/', { reporting_period: reportingPeriod, imports })
  return resp.data
}

export async function fetchClaims(params?: { page?: number; claim_status?: string }) {
  const resp = await api.get('/ingestion/claims/', { params })
  return resp.data
}

export async function updateClaim(id: string, data: { claim_status?: string; notes?: string }) {
  const resp = await api.patch(`/ingestion/claims/${id}/`, data)
  return resp.data
}

export async function fetchSources() {
  const resp = await api.get('/ingestion/sources/')
  return resp.data
}

export async function createSource(data: { name: string; type: string; connection?: any; config?: any }) {
  const resp = await api.post('/ingestion/sources/', data)
  return resp.data
}

export async function updateSource(id: string, data: Partial<{ name: string; type: string; connection: any; config: any }>) {
  const resp = await api.patch(`/ingestion/sources/${id}/`, data)
  return resp.data
}

export async function deleteSource(id: string) {
  const resp = await api.delete(`/ingestion/sources/${id}/`)
  return resp.data
}

export async function fetchPlays(params?: { page?: number; source_id?: string; reporting_period?: string; matched?: string }) {
  const resp = await api.get('/ingestion/plays/', { params })
  return resp.data
}

export async function submitDistribution(reportingPeriod?: string) {
  const resp = await api.post('/ingestion/distribution/', { reporting_period: reportingPeriod })
  return resp.data
}

export async function fetchDistributionBatches(params?: { page?: number }) {
  const resp = await api.get('/ingestion/distribution/batches/', { params })
  return resp.data
}

export async function fetchDistributionLines(batchId: string, params?: { page?: number }) {
  const resp = await api.get(`/ingestion/distribution/batches/${batchId}/lines/`, { params })
  return resp.data
}

export async function fetchReconciliation(params?: { page?: number; min_confidence?: string; max_confidence?: string }) {
  const resp = await api.get('/ingestion/reconciliation/', { params })
  return resp.data
}

export async function exportPlaysCSV(params?: { source_id?: string; reporting_period?: string; matched?: string }) {
  const resp = await api.get('/ingestion/export/plays/csv/', { params, responseType: 'blob' })
  const blob = new Blob([resp.data], { type: 'text/csv' })
  const url = window.URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = 'plays.csv'
  a.click()
  window.URL.revokeObjectURL(url)
}

export async function requestPasswordReset(email: string) {
  const resp = await api.post('/auth/password-reset/', { email })
  return resp.data
}

export async function confirmPasswordReset(uid: string, token: string, password: string) {
  const resp = await api.post('/auth/password-reset/confirm/', { uid, token, password })
  return resp.data
}

export async function validateBroadcasterUpload(sourceId: string, file: File) {
  const form = new FormData()
  form.append('ingestion_source', sourceId)
  form.append('file', file)
  const resp = await api.post('/ingestion/bml/validate/', form, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return resp.data
}

export async function bmlDryRun(reportingPeriod?: string) {
  const resp = await api.post('/ingestion/bml/dry-run/', { reporting_period: reportingPeriod })
  return resp.data
}

export async function exportAuditLogCSV() {
  const resp = await api.get('/ingestion/export/audit/csv/', { responseType: 'blob' })
  const blob = new Blob([resp.data], { type: 'text/csv' })
  const url = window.URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = 'audit_log.csv'
  a.click()
  window.URL.revokeObjectURL(url)
}
