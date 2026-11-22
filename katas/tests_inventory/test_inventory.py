import pytest

INVALID_QTY = [0, -1]
INVALID_QTY_IDS = ["zero", "negative"]

# tests for add function
class TestInventoryAdd:
    def test_add(self, inventory_with_items):
        inventory_with_items.add('pencil', 3)
        assert inventory_with_items.count('pencil') == 3

    def test_add_existing_item(self, inventory_with_items):
        inventory_with_items.add('pen', 2)
        assert inventory_with_items.count('pen') == 7

    @pytest.mark.parametrize("qty", INVALID_QTY, ids=INVALID_QTY_IDS)
    def test_add_invalid_quantity(self, inventory_with_items, qty):
        with pytest.raises(ValueError, match="больше нуля"):
            inventory_with_items.add('pen', qty)
        assert inventory_with_items.count('pen') == 5

    def test_add_new_item_zero_quantity(self, inventory_with_items):
        with pytest.raises(ValueError):
            inventory_with_items.add('pencil', 0)
        assert 'pencil' not in inventory_with_items.products


# tests for remove function
class TestInventoryRemove:
    def test_remove(self, inventory_with_items):
        inventory_with_items.remove('pen', 2)
        assert inventory_with_items.count('pen') == 3

    def test_remove_insufficient_quantity(self, inventory_with_items):
        with pytest.raises(ValueError, match="Недостаточное"):
            inventory_with_items.remove('pen', 6)
        assert inventory_with_items.count('pen') == 5

    def test_remove_nonexistent_item(self, inventory_with_items):
        with pytest.raises(ValueError, match="Недостаточное"):
            inventory_with_items.remove('calculator', 1)
        assert  'calculator' not in inventory_with_items.products

    def test_remove_exact_quantity(self, inventory_with_items):
        inventory_with_items.remove('pen', 5)
        assert inventory_with_items.count('pen') == 0
        assert 'pen' not in inventory_with_items.products

    @pytest.mark.parametrize("qty", INVALID_QTY, ids=INVALID_QTY_IDS)
    def test_remove_invalid_quantity(self, inventory_with_items, qty):
        with pytest.raises(ValueError, match="больше нуля"):
            inventory_with_items.remove('pen', qty)
        assert inventory_with_items.count('pen') == 5


# tests for count function
class TestInventoryCount:
    def test_count_existing_item(self, inventory_with_items):
        assert inventory_with_items.count('pen') == 5

    def test_count_nonexistent_item(self, inventory_with_items):
        assert inventory_with_items.count('pencil') == 0

    # also covered by TestInventoryAdd::test_add_existing_item
    # also covered by TestInventoryRemove::test_remove_exact_quantity
    # also covered by TestInventoryRemove::test_remove


# tests for total function
class TestInventoryTotal:
    def test_total(self, inventory_with_items):
        assert inventory_with_items.total() == 5

    def test_total_after_addition(self, inventory_with_items):
        inventory_with_items.add('pencil', 3)
        assert inventory_with_items.total() == 8

    def test_total_after_removal(self, inventory_with_items):
        inventory_with_items.remove('pen', 2)
        assert inventory_with_items.total() == 3

    # also covered by TestInventoryClear::test_after_clearing_inventory


# tests for clear function 
class TestInventoryClear:
    def test_after_clearing_inventory(self, inventory_with_items):
        inventory_with_items.clear()
        assert inventory_with_items.count('pen') == 0
        assert inventory_with_items.total() == 0