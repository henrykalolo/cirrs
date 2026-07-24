Docker local development

Start services:

```bash
docker compose up --build
```

Then run migrations in the web container:

```bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

Start the poller manually (optional):

```bash
docker compose exec web python manage.py poll_sftp
```
