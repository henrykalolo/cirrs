DINE (Data Ingestion & Normalization Engine) scaffold

Quick start (recommended):

1. Create a Python virtualenv and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Initialize Django project:

```bash
cd dine
django-admin startproject dine_project .
python manage.py startapp ingestion
```

3. Add `ingestion` to `INSTALLED_APPS` and configure database in `dine_project/settings.py`.

4. Configure Celery (see `celery.py` template) and run `redis` as broker.

This directory currently contains minimal scaffolding and a `requirements.txt`.
