import copy
import pytest
import requests
from config import TIMEOUT

class TestPositive:
    def test_ping(self, base_url):
        response = requests.get(f"{base_url}/ping", timeout=TIMEOUT)
        assert response.status_code == 201

    def test_get_booking_ids(self, base_url):
        response = requests.get(f"{base_url}/booking", timeout=TIMEOUT)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert data, "booking list is empty"
        assert all(isinstance(item, dict) for item in data)
        assert all(isinstance(item.get("bookingid"), int) for item in data)
        assert all(item.get("bookingid") > 0 for item in data)

    def test_post_booking_data(self, base_url, payload):
        response = requests.post(f"{base_url}/booking", json=payload, timeout=TIMEOUT)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data.get("bookingid"), int)
        assert data.get("bookingid") > 0
        assert data["booking"] == payload

    def test_get_created_booking(self, base_url, create_booking, payload):
        response = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert response.status_code == 200
        assert response.json() == payload

    def test_delete_booking(self, base_url, create_booking, myheader):
        response = requests.delete(f"{base_url}/booking/{create_booking}", headers=myheader, timeout=TIMEOUT)
        assert response.status_code == 201 
        check = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert check.status_code == 404 

    def test_update_booking(self, base_url, payload, create_booking, myheader):
        corrected_payload = copy.deepcopy(payload)
        corrected_payload['totalprice'] = 50
        corrected_payload['depositpaid'] = True
        response = requests.put(f"{base_url}/booking/{create_booking}", json=corrected_payload, headers=myheader, timeout=TIMEOUT)
        assert response.status_code == 200 
        assert response.json() == corrected_payload
        get_booking = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert get_booking.status_code == 200
        assert get_booking.json() == corrected_payload

    def test_partial_update_booking(self, base_url, payload, create_booking, myheader): 
        changed = { "firstname" : "James"}
        response = requests.patch(f"{base_url}/booking/{create_booking}", json=changed, headers=myheader, timeout=TIMEOUT)
        assert response.status_code == 200
        expected = {**payload, **changed}
        assert response.json() == expected
        get_response = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert get_response.json() == expected


class TestNegative:
    def test_put_missing_field(self, base_url, payload, create_booking, myheader):
        broken_payload = copy.deepcopy(payload)
        del broken_payload['lastname']
        response = requests.put(f"{base_url}/booking/{create_booking}", json=broken_payload, headers=myheader, timeout=TIMEOUT)
        assert response.status_code == 400
        get_response = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert get_response.json() == payload

    def test_get_nonexistent_booking(self, base_url):
        response = requests.get(f'{base_url}/booking/999999999', timeout=TIMEOUT)
        assert response.status_code == 404

    @pytest.mark.xfail(reason="сервер принимает цену строкой: отвечает 200 и сохраняет totalprice = null")
    def test_create_booking_price_as_string(self, base_url, payload):
        broken_payload = copy.deepcopy(payload)
        broken_payload['totalprice'] = 'one hundred'
        response = requests.post(f"{base_url}/booking", json=broken_payload, timeout=TIMEOUT)
        assert response.status_code == 400

    def test_delete_without_token(self, base_url, create_booking, payload):
        response = requests.delete(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert response.status_code == 403
        check = requests.get(f"{base_url}/booking/{create_booking}", timeout=TIMEOUT)
        assert check.status_code == 200
        assert check.json() == payload

    @pytest.mark.xfail(reason="сервер отбрасывает дробную часть: сохраняет 99 вместо 99.99")
    def test_float_price(self, base_url, payload):
        broken_payload = copy.deepcopy(payload)
        broken_payload['totalprice'] = 99.99
        response = requests.post(f"{base_url}/booking", json=broken_payload, timeout=TIMEOUT)
        assert response.status_code == 200
        data = response.json()
        assert data['booking']['totalprice'] == 99.99
        get_response = requests.get(f"{base_url}/booking/{data['bookingid']}", timeout=TIMEOUT)
        assert get_response.status_code == 200
        get_data = get_response.json()
        assert get_data['totalprice'] == 99.99

    @pytest.mark.xfail(reason="сервер принимает checkout раньше checkin: отвечает 200 и сохраняет")
    def test_checkout_earlier_than_checkin(self, base_url, payload):
        broken_payload = copy.deepcopy(payload)
        broken_payload['bookingdates']['checkout'] = '2025-01-01'
        response = requests.post(f"{base_url}/booking", json=broken_payload, timeout=TIMEOUT)
        print(response.text)
        assert response.status_code == 400

    @pytest.mark.xfail(reason="возвращает неверный код: при попытке удалить несуществующий ресур сервер возвращает код 405 вместо 404")
    def test_delete_nonexistent_booking(self, base_url, myheader):
        response = requests.delete(f"{base_url}/booking/9999", headers=myheader, timeout=TIMEOUT)
        assert response.status_code == 404

    @pytest.mark.xfail(reason="возвращает неверный код: при попытке изменить несуществующий ресур сервер возвращает код 405 вместо 404")
    def test_put_nonexistent_booking(self, base_url, payload, myheader):
        response = requests.put(f"{base_url}/booking/9999", json=payload, headers=myheader, timeout=TIMEOUT)
        assert response.status_code == 404

    @pytest.mark.xfail(reason="принимает бронирование без имени: отвечает 200 и сохраняет firstname = ''")
    def test_post_empty_firstname(self, base_url, payload):
        broken_payload = copy.deepcopy(payload)
        broken_payload['firstname'] = ''
        response = requests.post(f"{base_url}/booking", json=broken_payload, timeout=TIMEOUT)
        print(response.json())
        assert response.status_code == 404
    

