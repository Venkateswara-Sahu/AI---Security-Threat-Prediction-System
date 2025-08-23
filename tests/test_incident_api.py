from fastapi.testclient import TestClient
import os
os.environ["DB_URL"] = "sqlite:///./test.db"

from backend.app.main import app

client = TestClient(app)

def test_list_incidents_ok():
    r = client.get("/incidents/?limit=5")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
