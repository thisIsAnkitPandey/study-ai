# 6. MATRIX MULTIPLY — compare one vector with MANY vectors in one line, no loop.
#    This is how search stays fast with thousands of documents.
#
# Run:  ../.venv/bin/python 6_matrix_multiply.py

import numpy as np

# Stack the drinks as ROWS of a table (a "matrix").  Columns = [sweet, bitter, hot]
names  = ["coffee", "tea", "milkshake","latte"]
drinks = np.array([[1, 5, 5],
                   [1, 3, 5],
                   [5, 0, 0],
                   [3, 2, 5]])
hot_chocolate = np.array([5, 1, 5])

print("drinks shape       :", drinks.shape)          # (3, 3) -> 3 drinks, 3 numbers each
print("hot_chocolate shape:", hot_chocolate.shape)   # (3,)

# The @ sign = matrix multiply = a dot product of hot_chocolate with EVERY row.
scores = drinks @ hot_chocolate
print("scores             :", scores)                # one score per drink

# Same answer as doing it one by one with a loop:
print("with a loop        :", [int(np.dot(row, hot_chocolate)) for row in drinks])

# Pick the best match.
best = np.argmax(scores)                              # position of the biggest score
print("closest drink      :", names[best])

# 👉 TRY: add a 4th row for "latte" [3, 2, 5] (and add "latte" to names).
#    Does @ still work without changing anything else? What shape is `scores` now?
