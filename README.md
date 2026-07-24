# CIRRS — Rights & Royalty System

A platform for ingesting DSP usage reports, normalizing them, matching them to rights-holder works, and preparing distribution lines for royalty payouts.

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Django](https://img.shields.io/badge/django-4.2%2B-green)
![React](https://img.shields.io/badge/react-18%2B-cyan)
![TypeScript](https://img.shields.io/badge/typescript-5%2B-blue)
![Docker](https://img.shields.io/badge/docker-compose-supported-blue)

## Overview

CIRRS is a rights and royalty management platform built to handle the full lifecycle of music usage reporting:

1. **Ingestion** — Upload CSV reports from DSPs (Spotify, YouTube, Apple Music) or ingest MRA JSON payloads via API. An SFTP poller can also automatically pull reports from configured DSP sources.
2. **Normalization** — Per-DSP parsers transform raw CSV rows into a canonical schema (`NormalizedPlay`).
3. **Matching** — Each normalized play is matched to a rights-holder work via ISRC, ISWC, or fuzzy title/artist lookup through an external WIPOCOS integration.
4. **Distribution** — Matched plays are aggregated into distribution lines using configurable per-source royalty rates, ready for payout processing.
5. **Transparency** — Public and member dashboards expose aggregated play counts and estimated distribution totals.

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Frontend  │────▶│   Backend   │────▶│  PostgreSQL │
│ (React/TS)  │     │  (Django)   │     │             │
└─────────────┘     └──────┬──────┘     └─────────────┘
                           │
                    ┌──────┴──────┐
                    │    Redis    │
                    └──────┬──────┘
                           │
                    ┌──────┴──────┐
                    │   Celery    │
                    │   Worker    │
                    └─────────────┘
```

### Backend (`dine/`)
- **Django 4.2** with Django REST Framework
- **Celery 5.3** + Redis 7 for async CSV processing
- **PostgreSQL 15** for relational storage
- **SimpleJWT** for authentication
- **Paramiko** for SFTP ingestion
- **FuzzyWuzzy** for fallback title/artist matching

### Frontend (`frontend/`)
- **React 18** + **TypeScript** + **Vite 5**
- **Tailwind CSS** for styling
- **Axios** for API communication with automatic token refresh
- **React Router** for protected/public routes

## Key Features

- **Multi-DSP parsers**: Built-in normalizers for Spotify, YouTube, and Apple Music report formats.
- **WIPOCOS integration**: ISRC/ISWC lookup with automatic retry and fallback fuzzy matching.
- **SFTP automation**: Scheduled polling of configured DSP sources with idempotency tracking.
- **Configurable matching**: Per-source fuzzy match thresholds via `IngestionSource.config`.
- **Configurable rates**: Per-source distribution rates stored in `IngestionSource.config`.
- **Audit logging**: All state changes are recorded with entity type, action, and payload.
- **Unmatched claims**: Automatic creation of reviewable claims for low-confidence or missed matches.
- **Transparency API**: Public endpoint for aggregated usage and distribution summaries.
- **JWT auth with refresh cookies**: HTTP-only refresh tokens with automatic silent rotation.
- **Kubernetes-ready**: Deployments and Services with liveness/readiness probes and Secret references.

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 15
- Redis 7
- Docker & Docker Compose (optional)

### Backend

```bash
cd dine

# Create virtualenv and install dependencies
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Set required environment variables
export DJANGO_SECRET_KEY="your-secret-key"
export DJANGO_DEBUG=1
export POSTGRES_DB=cirrs
export POSTGRES_USER=cirrs_user
export POSTGRES_PASSWORD=your-password
export POSTGRES_HOST=localhost
export CORS_ALLOWED_ORIGINS=http://localhost:5173

# Run migrations and start
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

In another terminal, start the Celery worker:

```bash
cd dine
celery -A dine_project worker --loglevel=info
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:5173`.

### Docker Compose

```bash
docker compose up -d
```

Services:
- Backend: `http://localhost:8000`
- Frontend: `http://localhost:5173`

## Project Structure

```
C:\workspace\cirrs/
├── README.md
├── docker-compose.yml
├── k8s/
│   ├── backend-deployment.yaml
│   ├── frontend-deployment.yaml
│   ├── postgres-deployment.yaml
│   ├── redis-deployment.yaml
│   └── cirrs-secrets.yaml
├── dine/
│   ├── manage.py
│   ├── requirements.txt
│   ├── pytest.ini
│   ├── tests/
│   │   ├── test_parsers.py
│   │   ├── test_services.py
│   │   ├── test_views.py
│   │   └── test_sftp.py
│   ├── dine_project/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── celery.py
│   └── ingestion/
│       ├── models.py
│       ├── views.py
│       ├── views_extra.py
│       ├── serializers.py
│       ├── services.py
│       ├── tasks.py
│       ├── distribution.py
│       ├── wipocos_client.py
│       ├── parsers/
│       │   ├── spotify.py
│       │   ├── youtube.py
│       │   └── apple_music.py
│       └── management/
│           └── commands/
│               └── poll_sftp.py
└── frontend/
    ├── package.json
    ├── vite.config.ts
    └── src/
        ├── api.ts
        ├── App.tsx
        ├── pages/
        │   ├── Dashboard.tsx
        │   ├── PublicDashboard.tsx
        │   └── Login.tsx
        └── components/
            └── ProtectedRoute.tsx
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/auth/login/` | Obtain JWT access + refresh cookie |
| `POST` | `/api/auth/refresh/` | Refresh access token via cookie |
| `POST` | `/api/auth/logout/` | Clear refresh cookie |
| `POST` | `/api/ingestion/upload/csv/` | Upload CSV usage report |
| `POST` | `/api/ingestion/mra/ingest/` | Ingest MRA JSON payload |
| `GET` | `/api/ingestion/claims/` | List unmatched claims |
| `PATCH` | `/api/ingestion/claims/<id>/` | Update claim status |
| `POST` | `/api/ingestion/distribution/` | Prepare and submit distribution |
| `GET` | `/api/ingestion/transparency/` | Public transparency summary |

## Testing

```bash
cd dine
pytest tests/ -v
```

## License

MIT