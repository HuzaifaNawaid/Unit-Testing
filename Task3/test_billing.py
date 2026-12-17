import unittest
from billing import calculate_amount

class BillingTests(unittest.TestCase):
    def test_without_discount_and_tax(self):
        self.assertEqual(calculate_amount(1000, 2), 2000)
    def test_with_discount(self):
        self.assertEqual(calculate_amount(1000, 2, 10), 1800)
    def test_with_tax(self):
        self.assertEqual(calculate_amount(1000, 2, 0, 5), 2100)
    def test_with_discount_and_tax(self):
        self.assertEqual(calculate_amount(1000, 2, 10, 5), 1890)
    def test_zero_price(self):
        self.assertEqual(calculate_amount(0, 2), 0)
    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_amount(-100, 2)
    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            calculate_amount(1000, 0)
    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            calculate_amount(1000, 2, 110)

if __name__ == '__main__':
    unittest.main()
