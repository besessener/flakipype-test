import unittest

from sandbox.discount import discounted_cents


class DiscountTest(unittest.TestCase):
    def test_ten_percent_off(self) -> None:
        self.assertEqual(discounted_cents(2000, 10), 1800)

    def test_no_discount_keeps_the_price(self) -> None:
        self.assertEqual(discounted_cents(2000, 0), 2000)


if __name__ == "__main__":
    unittest.main()
