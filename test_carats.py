import unittest
from decimal import Decimal, InvalidOperation
from carats import (
    carats_from_grams,
    carats_from_milligrams,
    carats_from_points,
    grams,
    milligrams,
    grains,
    pennyweights,
    points,
    troy_ounces,
)


class WeightTests(unittest.TestCase):
    def test_known_weights(self):
        for weight, expected in [("0", "0"), ("1", "200"), ("0.005", "1")]:
            with self.subTest(weight=weight):
                self.assertEqual(milligrams(weight), Decimal(expected))

    def test_invalid_weights(self):
        for weight in ["-1", "NaN", "Infinity", "abc"]:
            with self.subTest(weight=weight), self.assertRaises((ValueError, InvalidOperation)):
                milligrams(weight)

    def test_reverse_and_additional_units(self):
        self.assertEqual(grams("2.5"), Decimal("0.5"))
        self.assertEqual(points("2.5"), Decimal("250"))
        self.assertEqual(carats_from_milligrams("500"), Decimal("2.5"))
        self.assertEqual(carats_from_grams("0.5"), Decimal("2.5"))
        self.assertEqual(carats_from_points("250"), Decimal("2.5"))

    def test_boolean_and_invalid_reverse_inputs(self):
        with self.assertRaises(ValueError):
            milligrams(True)
        for conversion in (carats_from_milligrams, carats_from_grams, carats_from_points):
            with self.subTest(conversion=conversion), self.assertRaises(ValueError):
                conversion("-1")

    def test_more_weight_units(self):
        self.assertAlmostEqual(float(grains("1")), 3.0864716705883)
        self.assertAlmostEqual(float(pennyweights("1")), 0.128602)
        self.assertAlmostEqual(float(troy_ounces("1")), 0.006430151)
