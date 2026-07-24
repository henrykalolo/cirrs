import { describe, it, expect, vi } from 'vitest'
import { render, screen, fireEvent } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import Login from '../src/pages/Login'
import ProtectedRoute from '../src/components/ProtectedRoute'

describe('Login', () => {
  it('renders login form', () => {
    render(
      <BrowserRouter>
        <Login />
      </BrowserRouter>
    )
    expect(screen.getByText('Member login')).toBeDefined()
    expect(screen.getByPlaceholderText('Username')).toBeDefined()
    expect(screen.getByPlaceholderText('Password')).toBeDefined()
  })

  it('shows error on failed login', async () => {
    render(
      <BrowserRouter>
        <Login />
      </BrowserRouter>
    )
    fireEvent.click(screen.getByText('Sign in'))
    expect(screen.getByText('Login failed')).toBeDefined()
  })
})

describe('ProtectedRoute', () => {
  it('redirects when no token', () => {
    localStorage.removeItem('cirrs_access_token')
    render(
      <BrowserRouter>
        <ProtectedRoute>
          <div>Secret</div>
        </ProtectedRoute>
      </BrowserRouter>
    )
    expect(screen.queryByText('Secret')).toBeNull()
  })
})
