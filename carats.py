"""Convert diamond weights between common units.

Run `python carats.py 2.50` to convert carats to milligrams.
"""
import argparse
from decimal import Decimal, InvalidOperation


MILLIGRAMS_PER_CARAT = Decimal("200")
GRAMS_PER_CARAT = Decimal("0.2")
POINTS_PER_CARAT = Decimal("100")
GRAIN_PER_CARAT = Decimal("3.0864716705883")
PENNYWEIGHT_PER_CARAT = Decimal("0.128602")
TROY_OUNCE_PER_CARAT = Decimal("0.006430151")


def _to_decimal(value, name="weight"):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be numeric")
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(f"{name} must be a decimal number") from None
    if not number.is_finite() or number < 0:
        raise ValueError(f"{name} must be finite and nonnegative")
    return number


def milligrams(carats):
    """Convert metric carats to milligrams."""
    weight = _to_decimal(carats)
    return weight * MILLIGRAMS_PER_CARAT


def grams(carats):
    """Convert metric carats to grams."""
    weight = _to_decimal(carats)
    return weight * GRAMS_PER_CARAT


def points(carats):
    """Convert metric carats to diamond points."""
    weight = _to_decimal(carats)
    return weight * POINTS_PER_CARAT


def carats_from_milligrams(milligrams_value):
    """Convert milligrams to metric carats."""
    weight = _to_decimal(milligrams_value, "weight")
    return weight / MILLIGRAMS_PER_CARAT


def carats_from_grams(grams_value):
    """Convert grams to metric carats."""
    weight = _to_decimal(grams_value, "weight")
    return weight / GRAMS_PER_CARAT


def carats_from_points(points_value):
    """Convert diamond points to metric carats."""
    weight = _to_decimal(points_value, "weight")
    return weight / POINTS_PER_CARAT


def grains(carats):
    """Convert metric carats to grains."""
    weight = _to_decimal(carats)
    return weight * GRAIN_PER_CARAT


def pennyweights(carats):
    """Convert metric carats to pennyweights."""
    weight = _to_decimal(carats)
    return weight * PENNYWEIGHT_PER_CARAT


def troy_ounces(carats):
    """Convert metric carats to troy ounces."""
    weight = _to_decimal(carats)
    return weight * TROY_OUNCE_PER_CARAT


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("carats")
    parser.add_argument("--grams", action="store_true", help="also display grams")
    parser.add_argument("--points", action="store_true", help="also display diamond points")
    parser.add_argument("--grains", action="store_true", help="also display grains")
    parser.add_argument("--pennyweights", action="store_true", help="also display pennyweights")
    parser.add_argument("--troy-ounces", action="store_true", help="also display troy ounces")
    parser.add_argument("--all", action="store_true", help="display every supported unit")
    args = parser.parse_args()
    try:
        print(f"{milligrams(args.carats):f} mg")
        if args.grams or args.all:
            print(f"{grams(args.carats):f} g")
        if args.points or args.all:
            print(f"{points(args.carats):f} pt")
        if args.grains or args.all:
            print(f"{grains(args.carats):f} gr")
        if args.pennyweights or args.all:
            print(f"{pennyweights(args.carats):f} dwt")
        if args.troy_ounces or args.all:
            print(f"{troy_ounces(args.carats):f} t oz")
    except (InvalidOperation, ValueError) as error:
        parser.error(str(error))
