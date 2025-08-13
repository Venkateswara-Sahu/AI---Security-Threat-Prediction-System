from fastapi.testclient import TestClient
import os
os.environ["DB_URL"] = "sqlite:///./test.db"  # lightweight

from backend.app.main import app  # import after env set

client = TestClient(app)

def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
