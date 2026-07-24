# DINE — Data Ingestion & Normalization Engine

Backend service for the CIRRS platform. Handles CSV/MRA ingestion, normalization, matching, distribution, and audit logging.

## Tech Stack

- **Django 4.2** + Django REST Framework
- **Celery 5.3** + Redis 7
- **PostgreSQL 15**
- **SimpleJWT** for authentication
- **Paramiko** for SFTP polling
- **FuzzyWuzzy** for fallback matching

## Quick Start

```bash
# 1. Create virtualenv
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
export DJANGO_SECRET_KEY="your-secret-key"
export DJANGO_DEBUG=1
export POSTGRES_DB=cirrs
export POSTGRES_USER=cirrs_user
export POSTGRES_PASSWORD=your-password
export POSTGRES_HOST=localhost
export CORS_ALLOWED_ORIGINS=http://localhost:5173

# 4. Run migrations and start
python manage.py migrate
python manage.py runserver
```

## Celery Worker

In a separate terminal:

```bash
cd dine
celery -A dine_project worker --loglevel=info
```

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DJANGO_SECRET_KEY` | Yes | `changeme` (error in prod) | Django secret key |
| `DJANGO_DEBUG` | No | `1` | Enable debug mode |
| `DJANGO_ALLOWED_HOSTS` | No | `localhost,127.0.0.1` in debug | Comma-separated allowed hosts |
| `POSTGRES_DB` | No | `cirrs` | Database name |
| `POSTGRES_USER` | No | `cirrs_user` | Database user |
| `POSTGRES_PASSWORD` | No | `password` | Database password |
| `POSTGRES_HOST` | No | `localhost` | Database host |
| `POSTGRES_PORT` | No | `5432` | Database port |
| `CELERY_BROKER_URL` | No | `redis://localhost:6379/0` | Celery broker URL |
| `WIPOCOS_API_URL` | No | `None` | External lookup API URL |
| `WIPOCOS_API_KEY` | No | `None` | External lookup API key |
| `CORS_ALLOWED_ORIGINS` | No | `http://localhost:5173` | Comma-separated CORS origins |

## Running Tests

```bash
cd dine
pytest tests/ -v
```

## SFTP Poller

```bash
python manage.py poll_sftp
```

This command iterates configured DSP `IngestionSource` records, downloads new CSV files via SFTP, stores them as `IngestionJob`/`RawUsageFile`/`RawUsageRow`, and enqueues a Celery task for normalization and matching.

## Models

| Model | Purpose |
|-------|---------|
| `IngestionSource` | Configured DSP / broadcaster / MRA source with connection details and `config` for per-source rates and thresholds |
| `IngestionJob` | Atomic ingestion run tracking status and metadata |
| `RawUsageFile` | Stored raw file with SHA-256 checksum |
| `RawUsageRow` | Individual row from a raw file |
| `NormalizedPlay` | Canonical play record after parsing |
| `UnmatchedClaim` | Automatically generated when a play cannot be matched |
| `AuditLog` | Append-only audit trail |

## Key Design Decisions

- **Configurable matching**: Each `IngestionSource` can define its own `match_threshold` (fuzzy score cutoff) in the `config` JSONField.
- **Configurable rates**: Distribution `rate` is read from `source.config.distribution_rate`, allowing per-DSP royalty rates.
- **Resilient external calls**: The WIPOCOS lookup client uses `urllib3` retries with backoff for transient failures.
- **Idempotent SFTP polling**: Downloaded filenames are tracked in `IngestionSource.meta['sftp_downloaded_files']` to avoid re-ingestion.
- **Security**: `SECRET_KEY` is required at startup; `ALLOWED_HOSTS` and `CORS` are restricted by default in production; password validators are enabled.
