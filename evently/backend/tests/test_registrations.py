import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_attendee(async_client: AsyncClient):
    registration_data = {
        "event_id": 1,
        "name": "Rahul Singh",
        "email": "rahul@example.com"
    }

    response = await async_client.post("/registrations/", json=registration_data)
    assert response.status_code in [200, 400]  # 200 if first time, 400 if duplicate


@pytest.mark.asyncio
async def test_list_registrations(async_client: AsyncClient):
    response = await async_client.get("/registrations/1")
    assert response.status_code == 200
    registrations = response.json()
    assert isinstance(registrations, list)
