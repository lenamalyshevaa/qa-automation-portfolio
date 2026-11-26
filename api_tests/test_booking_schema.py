import pytest
import requests
from config import TIMEOUT, NONEXISTENT_ID
from models import Booking

class TestPositive:
    def test_get_and_validate(self, base_url):
        response = requests.get(f"{base_url}/booking/1", timeout=TIMEOUT)
        assert response.status_code == 200
        Booking.model_validate(response.json())


class TestNegative:
    @pytest.mark.xfail(reason='цена была введена в строковом формате, валидация не должна проходить')
    def test_str_in_price_field(self, booking_with_str_price):
        Booking.model_validate(booking_with_str_price['booking'])