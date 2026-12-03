"""Diamond inventory calculations using decimal arithmetic."""
import argparse
from decimal import Decimal, InvalidOperation
import math


def positive(value):
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise argparse.ArgumentTypeError("enter a decimal number") from None
    if not number.is_finite() or number <= 0:
        raise argparse.ArgumentTypeError("enter a finite number greater than zero")
    return number


def decimal_number(value, name="value"):
    """Validate and return a finite Decimal."""
    if isinstance(value, bool):
        raise ValueError(f"{name} must be numeric")
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(f"{name} must be a decimal number") from None
    if not number.is_finite():
        raise ValueError(f"{name} must be finite")
    return number


def total_weight(weights):
    """Return the sum of one or more stone weights in carats."""
    if not weights:
        raise ValueError("at least one weight is required")
    total = Decimal("0")
    for weight in weights:
        number = decimal_number(weight, "weight")
        if number <= 0:
            raise ValueError("weight must be greater than zero")
        total += number
    return total


def price_per_carat(price, carats):
    """Calculate price per carat."""
    total_price = decimal_number(price, "price")
    weight = decimal_number(carats, "carats")
    if total_price < 0:
        raise ValueError("price must be nonnegative")
    if weight <= 0:
        raise ValueError("carats must be greater than zero")
    return total_price / weight


def length_width_ratio(length, width):
    """Calculate length-to-width ratio."""
    length_value = decimal_number(length, "length")
    width_value = decimal_number(width, "width")
    if length_value <= 0:
        raise ValueError("length must be greater than zero")
    if width_value <= 0:
        raise ValueError("width must be greater than zero")
    return length_value / width_value


def depth_percent(depth, width):
    """Calculate depth as a percentage of width or diameter."""
    depth_value = decimal_number(depth, "depth")
    width_value = decimal_number(width, "width")
    if depth_value <= 0:
        raise ValueError("depth must be greater than zero")
    if width_value <= 0:
        raise ValueError("width must be greater than zero")
    return depth_value / width_value * Decimal("100")


def table_percent(table_width, diameter):
    """Calculate table width as a percentage of diamond diameter."""
    table_value = decimal_number(table_width, "table width")
    diameter_value = decimal_number(diameter, "diameter")
    if table_value <= 0:
        raise ValueError("table width must be greater than zero")
    if diameter_value <= 0:
        raise ValueError("diameter must be greater than zero")
    return table_value / diameter_value * Decimal("100")


def crown_angle(crown_height, half_diameter):
    """Calculate crown angle in degrees from crown height and half diameter."""
    height = decimal_number(crown_height, "crown height")
    half = decimal_number(half_diameter, "half diameter")
    if height <= 0:
        raise ValueError("crown height must be greater than zero")
    if half <= 0:
        raise ValueError("half diameter must be greater than zero")
    ratio = height / half
    return Decimal(str(round(math.degrees(math.atan(float(ratio))), 2)))


def pavilion_angle(pavilion_depth, half_diameter):
    """Calculate pavilion angle in degrees from depth and half diameter."""
    depth = decimal_number(pavilion_depth, "pavilion depth")
    half = decimal_number(half_diameter, "half diameter")
    if depth <= 0:
        raise ValueError("pavilion depth must be greater than zero")
    if half <= 0:
        raise ValueError("half diameter must be greater than zero")
    ratio = depth / half
    return Decimal(str(round(math.degrees(math.atan(float(ratio))), 2)))


def estimated_value(weight, price_per_ct):
    """Estimate the inventory value for a stone weight."""
    carats_value = decimal_number(weight, "weight")
    price = decimal_number(price_per_ct, "price per carat")
    if carats_value <= 0:
        raise ValueError("weight must be greater than zero")
    if price < 0:
        raise ValueError("price per carat must be nonnegative")
    return carats_value * price


def average_weight(weights):
    """Calculate the mean weight of a collection of stones."""
    values = [decimal_number(weight, "weight") for weight in weights]
    if not values:
        raise ValueError("at least one weight is required")
    if any(weight <= 0 for weight in values):
        raise ValueError("weights must be greater than zero")
    return sum(values, Decimal("0")) / Decimal(len(values))


def weight_range(weights):
    """Return the minimum and maximum weights."""
    values = [decimal_number(weight, "weight") for weight in weights]
    if not values:
        raise ValueError("at least one weight is required")
    if any(weight <= 0 for weight in values):
        raise ValueError("weights must be greater than zero")
    return min(values), max(values)


def pieces_for_weight(total_weight_value, target_weight):
    """Calculate the maximum whole pieces for a total and target weight."""
    total = decimal_number(total_weight_value, "total weight")
    target = decimal_number(target_weight, "target weight")
    if total <= 0:
        raise ValueError("total weight must be greater than zero")
    if target <= 0:
        raise ValueError("target weight must be greater than zero")
    return int(total // target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    total = commands.add_parser("total-weight", help="Sum individual stone weights")
    total.add_argument("weights", nargs="+", type=positive, metavar="CT")

    price = commands.add_parser("price-per-carat", help="Divide price by weight")
    price.add_argument("price", type=positive)
    price.add_argument("carats", type=positive)

    ratio = commands.add_parser("ratio", help="Calculate length-to-width ratio")
    ratio.add_argument("length", type=positive)
    ratio.add_argument("width", type=positive)

    depth = commands.add_parser("depth-percent", help="Calculate depth as a percentage of width")
    depth.add_argument("depth", type=positive)
    depth.add_argument("width", type=positive)

    table = commands.add_parser("table-percent", help="Calculate table percentage of diameter")
    table.add_argument("table_width", type=positive)
    table.add_argument("diameter", type=positive)

    crown = commands.add_parser("crown-angle", help="Calculate crown angle in degrees")
    crown.add_argument("crown_height", type=positive)
    crown.add_argument("half_diameter", type=positive)

    pavilion = commands.add_parser("pavilion-angle", help="Calculate pavilion angle in degrees")
    pavilion.add_argument("pavilion_depth", type=positive)
    pavilion.add_argument("half_diameter", type=positive)

    value = commands.add_parser("estimated-value", help="Estimate value from weight and price per carat")
    value.add_argument("weight", type=positive, metavar="CT")
    value.add_argument("price_per_carat", type=positive, metavar="PRICE")

    average = commands.add_parser("average-weight", help="Calculate average weight")
    average.add_argument("weights", nargs="+", type=positive, metavar="CT")

    spread = commands.add_parser("weight-range", help="Show minimum and maximum weights")
    spread.add_argument("weights", nargs="+", type=positive, metavar="CT")

    pieces = commands.add_parser("pieces-for-weight", help="Calculate whole pieces from a target weight")
    pieces.add_argument("total_weight", type=positive, metavar="CT")
    pieces.add_argument("target_weight", type=positive, metavar="CT")

    args = parser.parse_args()
    if args.command == "total-weight":
        print(f"{total_weight(args.weights):f} ct total")
    elif args.command == "price-per-carat":
        print(f"{price_per_carat(args.price, args.carats):.2f} per ct")
    elif args.command == "ratio":
        print(f"{length_width_ratio(args.length, args.width):.3f}")
    elif args.command == "depth-percent":
        print(f"{depth_percent(args.depth, args.width):.2f}%")
    elif args.command == "table-percent":
        print(f"{table_percent(args.table_width, args.diameter):.2f}%")
    elif args.command == "crown-angle":
        print(f"{crown_angle(args.crown_height, args.half_diameter):.2f} degrees")
    elif args.command == "pavilion-angle":
        print(f"{pavilion_angle(args.pavilion_depth, args.half_diameter):.2f} degrees")
    elif args.command == "estimated-value":
        print(f"{estimated_value(args.weight, args.price_per_carat):.2f}")
    elif args.command == "average-weight":
        print(f"{average_weight(args.weights):f} ct average")
    elif args.command == "weight-range":
        minimum, maximum = weight_range(args.weights)
        print(f"{minimum:f} - {maximum:f} ct")
    else:
        print(f"{pieces_for_weight(args.total_weight, args.target_weight)} pieces")


if __name__ == "__main__":
    main()
