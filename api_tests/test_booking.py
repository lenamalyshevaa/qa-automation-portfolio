import requests
import pytest

TIMEOUT = 15

def test_ping(base_url):
    response = requests.get(f"{base_url}/ping", timeout=TIMEOUT)
    assert response.status_code == 201
