import unittest
from decimal import Decimal

from inventory import (
    crown_angle,
    average_weight,
    depth_percent,
    estimated_value,
    length_width_ratio,
    pavilion_angle,
    pieces_for_weight,
    price_per_carat,
    table_percent,
    total_weight,
    weight_range,
)


class InventoryTests(unittest.TestCase):
    def test_total_weight(self):
        self.assertEqual(total_weight(["1.25", "0.35"]), Decimal("1.60"))

    def test_calculators(self):
        self.assertEqual(price_per_carat("900", "1.50"), Decimal("600"))
        self.assertEqual(length_width_ratio("9", "6"), Decimal("1.5"))
        self.assertEqual(depth_percent("4", "6"), Decimal("66.66666666666666666666666667"))
        self.assertEqual(table_percent("3.6", "6"), Decimal("60"))

    def test_angle_calculators(self):
        self.assertEqual(crown_angle("1", "1"), Decimal("45.00"))
        self.assertEqual(pavilion_angle("1", "1"), Decimal("45.00"))

    def test_empty_and_invalid_inputs(self):
        with self.assertRaises(ValueError):
            total_weight([])
        for call in (
            lambda: total_weight(["0"]),
            lambda: price_per_carat("-1", "1"),
            lambda: price_per_carat("100", "0"),
            lambda: length_width_ratio("9", "0"),
            lambda: depth_percent("4", "-6"),
            lambda: table_percent("3", "0"),
            lambda: crown_angle("1", "0"),
            lambda: pavilion_angle("NaN", "1"),
        ):
            with self.subTest(call=call), self.assertRaises(ValueError):
                call()

    def test_inventory_summary_tools(self):
        weights = ["1.25", "0.75", "1.00"]
        self.assertEqual(estimated_value("1.50", "600"), Decimal("900"))
        self.assertEqual(average_weight(weights), Decimal("1"))
        self.assertEqual(weight_range(weights), (Decimal("0.75"), Decimal("1.25")))
        self.assertEqual(pieces_for_weight("5.00", "0.25"), 20)
