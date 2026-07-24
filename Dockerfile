FROM python:3.11-slim
WORKDIR /app
COPY dine/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY dine /app
ENV PYTHONUNBUFFERED=1
CMD ["gunicorn", "dine_project.wsgi:application", "-b", "0.0.0.0:8000"]
