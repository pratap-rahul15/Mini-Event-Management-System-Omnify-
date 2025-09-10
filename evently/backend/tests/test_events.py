import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_create_event(async_client: AsyncClient):
    event_data = {
        "name": "Test Event",
        "location": "Delhi",
        "start_time": "2025-09-10T10:00:00",
        "end_time": "2025-09-10T12:00:00",
        "max_capacity": 50
    }

    response = await async_client.post("/events/", json=event_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Event"
    assert data["max_capacity"] == 50


@pytest.mark.asyncio
async def test_list_events(async_client: AsyncClient):
    response = await async_client.get("/events/")
    assert response.status_code == 200
    events = response.json()
    assert isinstance(events, list)
