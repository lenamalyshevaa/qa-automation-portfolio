import pytest
import requests

TIMEOUT = 15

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
    data = response.json()
    booking_id = data.get('bookingid')
    if booking_id > 0:
        return booking_id