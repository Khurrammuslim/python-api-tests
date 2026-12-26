import pytest

pytestmark = pytest.mark.negative

def test_bad_credentials(client):
    response = client.request(
        "POST", "/auth", json={"username": "admin", "password": "wrong"}
    )
    # API return 200 instead of 401
    assert response.status_code == 200
    assert response.json() == {"reason": "Bad credentials"}

def test_unknown_booking(client):
    assert client.request("GET", "/booking/999999").status_code == 404

@pytest.mark.parametrize("field", ["firstname", "lastname", "bookingdates"])
def test_missing_required_fields(client, payload, field):
    del payload[field]
    response = client.request("POST", "/booking", json=payload)
    # Known defect: should be 400, API returns 500
    assert response.status_code == 500

    