import requests
import pytest

TIMEOUT = 15

def test_ping(base_url):
    response = requests.get(f"{base_url}/ping", timeout=TIMEOUT)
    assert response.status_code == 201


def test_get_booking_ids(base_url):
    response = requests.get(f"{base_url}/booking", timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert data, "booking list is empty"
    assert all(isinstance(item, dict) for item in data)
    assert all(isinstance(item.get("bookingid"), int) for item in data)
    assert all(item.get("bookingid") > 0 for item in data)


def test_post_booking_data(base_url, payload):
    response = requests.post(f"{base_url}/booking", json=payload, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data.get("bookingid"), int)
    assert data.get("bookingid") > 0
    assert data["booking"] == payload


def test_get_created_booking(base_url, create_booking, payload):
    booking_id = create_booking
    payload = payload
    response = requests.get(f"{base_url}/booking/{booking_id}", timeout=TIMEOUT)
    assert response.status_code == 200
    assert response.json() == payload



 

