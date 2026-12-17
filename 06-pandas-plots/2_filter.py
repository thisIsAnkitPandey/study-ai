# 2. FILTER — keep only the rows you care about. No loops needed.
#
# Run:  ../.venv/bin/python 2_filter.py

import pandas as pd

table = pd.read_csv("results.csv")

# A condition on a column gives True/False for EVERY row (like NumPy: math on all at once).
print(table["correct"] == False)

# Put that inside table[...] to keep only the True rows.
wrong = table[table["correct"] == False]
print("\nWRONG ANSWERS:")
print(wrong)

# Two conditions: & means AND. Each condition needs its own ( ).
slow_basic = table[(table["prompt"] == "basic") & (table["seconds"] > 3.5)]
print("\nBASIC PROMPT, SLOWER THAN 3.5 s:")
print(slow_basic)

# Keep only some columns: pass a list of column names.
print("\nJUST TWO COLUMNS:")
print(wrong[["prompt", "case"]])

# 👉 TRY: show only the rows for the "final" prompt.
