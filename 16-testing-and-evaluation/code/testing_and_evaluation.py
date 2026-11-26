import unittest

def discount(price, percent):
    if not 0 <= percent <= 100 or price < 0:
        raise ValueError('invalid price or percent')
    return round(price * (100-percent)/100, 2)

class DiscountTest(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discount(100, 20), 80)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            discount(100, 110)
if __name__ == '__main__':
    unittest.main()
