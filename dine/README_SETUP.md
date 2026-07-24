DINE setup notes

1) Create virtualenv and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

2) Create Django project in this folder or adjust imports to use the app in an existing project.

3) Configure Celery (example in `celery_example.py`) and set `BROKER_URL` to Redis.
