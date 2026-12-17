import pytest
from fastapi.testclient import TestClient

from main import app, reset_store

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_store():
    reset_store()
    yield
    reset_store()


def test_health_ok():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}
    assert "X-Request-Id" in res.headers


def test_list_events_ok():
    res = client.get("/v1/events")
    assert res.status_code == 200
    data = res.json()
    assert "items" in data
    assert len(data["items"]) == 2
    assert data["items"][0]["id"] == "evt-1"


def test_list_events_filter_status():
    res = client.get("/v1/events?status=OPEN")
    assert res.status_code == 200
    items = res.json()["items"]
    assert len(items) == 2
    assert all(item["status"] == "OPEN" for item in items)


def test_list_events_invalid_status_returns_400():
    res = client.get("/v1/events?status=INVALID")
    assert res.status_code == 400
    err = res.json()
    assert err["code"] == "INVALID_QUERY"
    assert "requestId" in err


def test_create_event_201_and_location():
    payload = {
        "name": "Workshop OpenAPI E1",
        "capacity": 50,
        "startTime": "2026-12-20T08:30:00+07:00",
        "location": "Hội trường GD1",
    }
    res = client.post("/v1/events", json=payload)
    assert res.status_code == 201
    assert res.headers.get("Location") == "/v1/events/evt-3"
    created = res.json()
    assert created["id"] == "evt-3"
    assert created["name"] == "Workshop OpenAPI E1"
    assert created["capacity"] == 50
    assert created["remainingSeats"] == 50
    assert created["status"] == "OPEN"


def test_create_event_missing_name_returns_400():
    res = client.post("/v1/events", json={"capacity": 50})
    assert res.status_code == 400
    err = res.json()
    assert err["code"] == "INVALID_NAME"
    assert "requestId" in err


def test_get_event_by_id_200_and_404():
    ok_res = client.get("/v1/events/evt-1")
    assert ok_res.status_code == 200
    assert ok_res.json()["id"] == "evt-1"

    nf_res = client.get("/v1/events/khong-ton-tai")
    assert nf_res.status_code == 404
    err = nf_res.json()
    assert err["code"] == "EVENT_NOT_FOUND"
    assert "requestId" in err
