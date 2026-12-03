import unittest

from app import calculate, format_decimal


class WebAppTests(unittest.TestCase):
    def test_format_decimal(self):
        self.assertEqual(format_decimal("1.500"), "1.5")
        self.assertEqual(format_decimal("1.500",), "1.5")

    def test_calculate_weight_tools(self):
        result = calculate("carats", {"carats": "2.5"})
        self.assertIn("500", result)
        self.assertIn("250", result)
        self.assertEqual(calculate("milligrams", {"milligrams": "500"}), "2.5 ct")
        self.assertEqual(calculate("total-weight", {"weights": "1.25,0.35"}), "1.6 ct")

    def test_calculate_inventory_tools(self):
        self.assertEqual(
            calculate("estimated-value", {"weight": "1.5", "price_per_carat": "600"}),
            "900.00",
        )
        self.assertEqual(
            calculate("summary", {"weights": "1.25 0.75 1"}),
            "Average: 1 ct; Range: 0.75 - 1.25 ct",
        )

    def test_calculate_rejects_invalid_data(self):
        with self.assertRaises(ValueError):
            calculate("ratio", {"length": "9", "width": "0"})
        with self.assertRaises(ValueError):
            calculate("unknown", {})


if __name__ == "__main__":
    unittest.main()
