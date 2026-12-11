import copy
import os
import pytest
import requests
from config import TIMEOUT


@pytest.fixture
def payload():
    payload = {
            'firstname': 'Ivan', 'lastname': 'Popov', 
            'totalprice': 67, 'depositpaid': False, 
            'bookingdates': {"checkin" : "2026-01-01", "checkout" : "2027-01-01"}, 
            'additionalneeds': 'Breakfast'
        }
    return payload


@pytest.fixture
def base_url():
    return os.environ.get("BASE_URL", "https://restful-booker.herokuapp.com")


@pytest.fixture
def booking_id(base_url, payload):
    response = requests.post(f"{base_url}/booking", json=payload, timeout=TIMEOUT)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    return booking_id


@pytest.fixture
def myheader(base_url):
    response = requests.post(f'{base_url}/auth', json={"username" : "admin", "password" : "password123"}, timeout=TIMEOUT)
    assert response.status_code == 200
    token = response.json()['token']
    headers={"Cookie": f"token={token}"}
    return headers


@pytest.fixture
def booking_with_str_price(base_url, payload):
    new_payload = copy.deepcopy(payload)
    new_payload['totalprice'] = 'one hundred'
    response = requests.post(f"{base_url}/booking", json=new_payload, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    return data