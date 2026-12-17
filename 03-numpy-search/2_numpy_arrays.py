# 2. NUMPY ARRAYS — lists of numbers that you can do math on directly.
#    AI turns text into long lists of numbers (vectors), so this is everywhere.
#
# Run:  ../.venv/bin/python 2_numpy_arrays.py

import numpy as np

# A normal Python list does NOT do math:
my_list = [1, 2, 3]
print("list * 2  :", my_list * 2)          # repeats the list!

# A NumPy array does math on every number at once:
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30])
print("array * 2 :", a * 2)                # doubles each number
print("a + b     :", a + b)                # adds position by position
print("a * b     :", a * b)                # multiplies position by position

# SHAPE = how many numbers, in which layout.
print("shape of a:", a.shape)              # (3,) -> 3 numbers in a row

table = np.array([[1, 2, 3],
                  [4, 5, 6]])
print("shape of table:", table.shape)      # (2, 3) -> 2 rows, 3 columns

# 👉 TRY: make `a` have 4 numbers but keep `b` with 3. Run it.
#    Read the error — what is NumPy complaining about?
