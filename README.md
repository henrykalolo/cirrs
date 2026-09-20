# CIRRS — COSOMA Integrated Rights & Royalty System

CIRRS is a rights and royalty management platform for ingesting music-usage reports, normalizing usage data, matching plays to rights-holder works, and preparing transparent royalty distributions.

## Capabilities

- Import CSV and MRA usage reports
- Normalize data from multiple DSP formats
- Match works using ISRC, ISWC, and fallback fuzzy matching
- Automate SFTP ingestion with idempotency tracking
- Prepare configurable royalty distribution lines
- Review unmatched claims and audit state changes
- Provide member and public transparency dashboards
- Deploy with Docker Compose or Kubernetes

## Architecture

The platform consists of a Django REST API, a React/Vite frontend, PostgreSQL, Redis, and Celery workers. The backend is located in `dine/`; the frontend is located in `frontend/`.

## Requirements

- Python 3.11+
- Node.js 20+
- PostgreSQL 15+
- Redis 7+
- Docker and Docker Compose (optional)

## Quick start with Docker

```bash
git clone https://github.com/henrykalolo/cirrs.git
cd cirrs
docker compose up -d
```

The default services are available at:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`

## Manual setup

### Backend

```bash
cd dine
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Start a worker in a separate terminal:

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

Configure secrets and service endpoints through environment variables. Never commit production credentials; use a local `.env` file or your deployment secret manager.

## Testing

```bash
cd dine
pytest tests/ -v

cd ../frontend
npm run build
```

## Documentation

- [Backend documentation](dine/README.md)
- [Frontend documentation](frontend/README.md)
- [Deployment manifests](k8s/)

## Contributing

Please open an issue before substantial changes, add tests for behavior changes, and describe migrations or operational impact in pull requests.

## License

MIT License. See [LICENSE](LICENSE) if present.
