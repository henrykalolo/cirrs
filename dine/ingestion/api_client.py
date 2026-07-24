import os
import requests
from urllib.parse import urljoin

API_BASE = os.getenv('DINE_API_BASE', 'http://localhost:8000/api/ingestion/')


def get_jwt_token(username: str, password: str):
    resp = requests.post(urljoin(API_BASE, '../auth/login/'), json={'username': username, 'password': password})
    resp.raise_for_status()
    return resp.json()


def upload_csv(token: str, source_id: str, file_path: str, reporting_period: str):
    headers = {'Authorization': f'Bearer {token}'}
    with open(file_path, 'rb') as f:
        files = {'file': f}
        data = {'ingestion_source': source_id, 'reporting_period': reporting_period}
        resp = requests.post(urljoin(API_BASE, 'upload/csv/'), headers=headers, files=files, data=data)
    resp.raise_for_status()
    return resp.json()
