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
    return "https://restful-booker.herokuapp.com"


@pytest.fixture
def create_booking(base_url, payload):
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