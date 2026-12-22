from types import SimpleNamespace
from unittest import TestCase

from api.controllers import Subtotal


def line_item(quantity, price):
    return SimpleNamespace(quantity=quantity, item=SimpleNamespace(price=price))


class SubtotalTests(TestCase):
    def test_simple_cost(self):
        order = [line_item(5, 1.00) for _ in range(3)]
        self.assertEqual(Subtotal.calculate(order), 15.00)

    def test_complex_cost(self):
        order = [line_item(2, 3.50), line_item(1, 4.50)]
        self.assertEqual(Subtotal.calculate(order), 11.50)
