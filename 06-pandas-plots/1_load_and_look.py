# 1. LOAD & LOOK — read a table file into Pandas and get to know it.
#    A Pandas table is called a DataFrame: rows + named columns, like a spreadsheet.
#
# Run:  ../.venv/bin/python 1_load_and_look.py

import pandas as pd                 # "pd" is the standard short name everyone uses

table = pd.read_csv("results.csv")  # read the file into a DataFrame

print("FIRST 5 ROWS:")
print(table.head())                 # head() = the first 5 rows. Always look at your data first!

print("\nSHAPE:", table.shape)      # (rows, columns) — like NumPy's shape in folder 03
print("COLUMNS:", list(table.columns))

print("\nONE COLUMN:")
print(table["seconds"].head())      # a single column, picked by name (like a dict key)

print("\nQUICK STATS of the number columns:")
print(table.describe())             # count, mean, min, max... for every number column

# 👉 TRY: change head() to tail(). What does it show?
