import os
import uuid

import pytest

from utils.api_client import BookingClient

@pytest.fixture(scope="session")
def client():
    return BookingClient()

@pytest.fixture(scope="session")
def token(client):
    # Public demo credentials published by restful-booker
    body = {
        "username": os.getenv("API_USER", "admin"),
        "password": os.getenv("API_PASSWORD", "password123"),
    }
    response = client.request("POST", "/auth", json=body)
    assert response.status_code == 200
    return response.json()["token"]


@pytest.fixture
def payload():
    return {
        "firstname": f"Test-{uuid.uuid4().hex[:8]}",
        "lastname": "User",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-02-01", "checkout": "2027-02-05"},
        "additionalneeds": "Breakfast",
    }

@pytest.fixture
def booking(client, token, payload):
    response = client.request("POST", "/booking", json=payload)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield booking_id, payload
    client.request("DELETE", f"/booking/{booking_id}", token=token)
    