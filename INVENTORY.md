# Diamond inventory calculators

Run these commands with Python 3 from the repository directory. Use the same measurement unit for both dimensions.

| Command | Result |
|---|---|
| `python inventory.py total-weight 1.25 0.35` | 1.60 ct total |
| `python inventory.py price-per-carat 900 1.50` | 600.00 per ct in the input currency |
| `python inventory.py ratio 9 6` | 1.500 length-to-width ratio |
| `python inventory.py depth-percent 4 6` | 66.67% depth relative to width |
| `python inventory.py table-percent 3.6 6` | 60.00% table relative to diameter |
| `python inventory.py crown-angle 1 1` | 45.00 degrees |
| `python inventory.py pavilion-angle 1 1` | 45.00 degrees |
| `python inventory.py estimated-value 1.50 600` | 900.00 |
| `python inventory.py average-weight 1.25 0.75 1.00` | 1.000 ct average |
| `python inventory.py weight-range 1.25 0.75 1.00` | 0.750 - 1.250 ct |
| `python inventory.py pieces-for-weight 5.00 0.25` | 20 pieces |

For depth percentage, use the reference width or diameter appropriate to your reporting convention.
