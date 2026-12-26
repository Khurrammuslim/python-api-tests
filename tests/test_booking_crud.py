def test_create_booking(client, payload):
    response = client.request("POST", "/booking", json=payload)
    assert response.status_code == 200
    assert response.json()["booking"] == payload

def test_get_booking(client, booking):
    booking_id, payload = booking
    response = client.request("GET", f"/booking/{booking_id}")
    assert response.status_code == 200
    assert response.json() == payload

def test_filter_by_firstname(client, booking):
    booking_id, payload = booking
    response = client.request("GET", "/booking", params={"firstname": payload["firstname"]}
    )
    assert {"bookingid": booking_id} in response.json()

def test_full_update(client, token, booking):
    booking_id, payload = booking
    updated = {**payload, "totalprice": 200}
    response = client.request(
        "PUT", f"/booking/{booking_id}", token=token, json=updated
    )
    assert response.status_code == 200
    assert response.json() == updated

def test_partial_update(client, token, booking):
    booking_id, payload = booking
    response = client.request(
        "PATCH", f"/booking/{booking_id}", token=token, json={"lastname": "Changed"}
    )
    assert response.status_code == 200
    assert response.json() == {**payload, "lastname": "Changed"}

def test_delete_booking(client, token, booking):
    booking_id, payload = booking
    response = client.request("DELETE", f"/booking/{booking_id}", token=token)
    assert response.status_code == 201
    assert client.request("GET", f"/booking/{booking_id}").status_code == 404