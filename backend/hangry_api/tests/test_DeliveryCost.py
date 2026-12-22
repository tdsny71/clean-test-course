from types import SimpleNamespace
from unittest import TestCase

from api.controllers import Delivery


class DeliveryTests(TestCase):
    def check_fee(self, quantities, distance, expected):
        order = [SimpleNamespace(quantity=q) for q in quantities]
        self.assertEqual(Delivery.calculate(order, distance), expected)

    def test_four_items_at_three_distance_units(self):
        self.check_fee([2, 2], 3, 3.50)

    def test_small_order(self):
        self.check_fee([1], 1, 3.50)

    def test_five_items_at_long_distance(self):
        self.check_fee([2, 3], 6, 3.50)

    def test_large_order_at_three_distance_units(self):
        self.check_fee([6, 6], 3, 3.50)

    def test_medium_order(self):
        self.check_fee([2, 2, 2], 4, 5.00)

    def test_ten_items_at_long_distance(self):
        self.check_fee([5, 5], 6, 5.00)

    def test_large_order_at_five_distance_units(self):
        self.check_fee([6, 6], 5, 5.00)

    def test_large_order_at_long_distance(self):
        self.check_fee([5, 5, 5], 6, 7.50)
