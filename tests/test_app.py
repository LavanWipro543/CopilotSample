import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from app import app

client = TestClient(app)


def test_unregister_participant_from_activity():
    response = client.delete("/activities/Chess Club/participants/michael@mergington.edu")

    assert response.status_code == 200
    assert "michael@mergington.edu" not in response.json()["participants"]

    # ensure the change is reflected in the activity listing
    activities_response = client.get("/activities")
    assert "michael@mergington.edu" not in activities_response.json()["Chess Club"]["participants"]


def test_unregister_unknown_participant_returns_not_found():
    response = client.delete("/activities/Chess Club/participants/ghost@example.com")

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found"
