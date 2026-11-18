from inventory import Inventory
import pytest

@pytest.fixture
def inventory_with_items():
    inv = Inventory()
    inv.add('pen', 5)
    return inv

