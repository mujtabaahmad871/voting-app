import json
import pytest
from app.main import app, tally

@pytest.fixture
def client():
    # Reset tally per test session for determinism
    tally["cats"] = 0
    tally["dogs"] = 0
    with app.test_client() as client:
        yield client

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_data(as_text=True) == "ok"

def test_root_initial_tally(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.get_json() == {"tally": {"cats": 0, "dogs": 0}}

def test_vote_cats(client):
    r = client.post("/vote", json={"choice": "cats"})
    assert r.status_code == 201
    assert r.get_json()["tally"]["cats"] == 1

def test_vote_invalid_choice(client):
    r = client.post("/vote", json={"choice": "birds"})
    assert r.status_code == 400
    assert "error" in r.get_json()