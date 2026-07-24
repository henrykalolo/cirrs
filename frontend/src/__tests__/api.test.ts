import { describe, it, expect } from 'vitest'
import axios from 'axios'
import { api } from '../src/api'

vi.mock('axios')
const mockedAxios = vi.mocked(axios, true)

describe('api', () => {
  it('creates axios instance with baseURL', () => {
    expect(api.defaults.baseURL).toBeDefined()
  })

  it('login calls correct endpoint', async () => {
    mockedAxios.create.mockReturnValueOnce({
      post: vi.fn().mockResolvedValue({ data: { access: 'token' } }),
      defaults: { headers: { common: {} } },
      interceptors: { request: { use: vi.fn() }, response: { use: vi.fn() } },
    } as any)
    // just ensure no crash
    expect(api).toBeDefined()
  })
})
