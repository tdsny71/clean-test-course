from unittest import TestCase

from api.controllers import Tax


class TaxTests(TestCase):
    def test_tax_with_default_delivery_fee(self):
        self.assertEqual(Tax.calculate(15, 3.50), 1.53)

    def test_tax_with_custom_delivery_fee(self):
        self.assertEqual(Tax.calculate(15, 2.50), 1.44)
