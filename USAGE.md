# Using the converter

From the repository directory, run `python carats.py 2.50` with Python 3. The result is `500.00 mg`. One metric carat equals 200 milligrams.

Run `python -m unittest` to verify the examples and invalid-input handling.

The converter also supports these optional unit displays:

- `python carats.py 2.50 --grams` — display grams
- `python carats.py 2.50 --points` — display diamond points
- `python carats.py 2.50 --all` — display every supported weight unit
