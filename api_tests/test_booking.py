import copy
import requests
from config import TIMEOUT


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
    response = requests.get(f"{base_url}/booking/{booking_id}", timeout=TIMEOUT)
    assert response.status_code == 200
    assert response.json() == payload


def test_delete_booking(base_url, create_booking, myheader):
    response = requests.delete(f"{base_url}/booking/{create_booking}", headers=myheader, timeout=TIMEOUT)
    assert response.status_code == 201 
    check = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
    assert check.status_code == 404 


def test_delete_without_token(base_url, create_booking, payload):
    response = requests.delete(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
    assert response.status_code == 403
    check = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
    assert check.status_code == 200
    assert check.json() == payload


def test_update_booking(base_url, payload, create_booking, myheader):
    corrected_payload = copy.deepcopy(payload)
    corrected_payload['totalprice'] = 50
    corrected_payload['depositpaid'] = True
    response = requests.put(f"{base_url}/booking/{create_booking}", json=corrected_payload, headers=myheader, timeout=TIMEOUT)
    assert response.status_code == 200 
    assert response.json() == corrected_payload
    get_booking = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
    assert get_booking.status_code == 200
    assert get_booking.json() == corrected_payload


def test_partial_update_booking(base_url, payload, create_booking, myheader): 
    changed = { "firstname" : "James"}
    response = requests.patch(f"{base_url}/booking/{create_booking}", json=changed, headers=myheader, timeout=TIMEOUT)
    assert response.status_code == 200
    expected = {**payload, **changed}
    assert response.json() == expected
    get_response = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
    assert get_response.json() == expected
