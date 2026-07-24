# Frontend — CIRRS Member & Transparency Portal

React + TypeScript + Vite + Tailwind frontend for the CIRRS platform.

## Tech Stack

- **React 18** with TypeScript
- **Vite 5** for build tooling
- **Tailwind CSS** for styling
- **Axios** for API communication
- **React Router** for routing

## Quick Start

```bash
cd frontend
npm install
npm run dev
```

The app will be available at `http://localhost:5173`.

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `VITE_API_BASE` | No | `http://localhost:8000/api` | Backend API base URL |

## Build

```bash
npm run build
```

Output goes to `dist/`.

## Pages

| Route | Description |
|-------|-------------|
| `/login` | JWT login with automatic token refresh |
| `/` | Protected member earnings dashboard |
| `/public` | Public transparency dashboard |

## Auth Flow

- Login obtains an access token and sets an HTTP-only refresh cookie (`cirrs_refresh`).
- Axios interceptors automatically refresh the access token on 401 responses.
- Logout clears the refresh cookie and removes the access token.