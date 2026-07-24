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

export async function logout() {
  await api.post('/auth/logout/')
  localStorage.removeItem('cirrs_access_token')
  delete api.defaults.headers.common.Authorization
}

export async function fetchMemberSummary() {
  const resp = await api.get('/ingestion/transparency/')
  return resp.data
}
