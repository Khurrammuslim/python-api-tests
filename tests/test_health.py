import pytest


@pytest.mark.smoke
def test_ping(client):
    assert client.request("GET", "/ping").status_code == 201


@pytest.mark.smoke
def test_auth_returns_token(token):
    assert token