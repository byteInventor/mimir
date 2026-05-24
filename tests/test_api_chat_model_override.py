import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apps/api'))

from fastapi.testclient import TestClient
from app.main import app


def test_model_override_wins():
    c = TestClient(app)
    kb_id = c.post('/knowledge-bases', json={'name': 'kb'}).json()['id']
    r = c.post(f'/knowledge-bases/{kb_id}/chat', json={'message': 'hi', 'model': 'custom-model'})
    assert r.status_code == 200
    assert r.json()['model_used'] == 'custom-model'


def test_default_model_fallback():
    c = TestClient(app)
    kb_id = c.post('/knowledge-bases', json={'name': 'kb2'}).json()['id']
    r = c.post(f'/knowledge-bases/{kb_id}/chat', json={'message': 'hi'})
    assert r.status_code == 200
    assert r.json()['model_used']
