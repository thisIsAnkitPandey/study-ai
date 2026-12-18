# 3. A MATRIX MOVES POINTS — a matrix is a machine: vector in, new vector out.
#    matrix @ point = a new point. Do it to every corner of a square and watch the square change.
#    Every layer of a neural network is (mostly) this: a matrix moving vectors around.
#
# Run:  ../.venv/bin/python 3_matrix_moves_points.py      (opens a window, also saves matrix.png)

import numpy as np
import matplotlib.pyplot as plt

# The 4 corners of a square, one point per COLUMN (x on top row, y on bottom row).
# The 5th column repeats the first corner so the drawing closes the shape.
square = np.array([
    [0, 1, 1, 0, 0],   # x of each corner
    [0, 0, 1, 1, 0],   # y of each corner
])

# A 2x2 matrix. This one stretches x by 2 and leaves y alone.
matrix = np.array([
    [2, 0],
    [0, 1],
])

moved = matrix @ square    # (2,2) @ (2,5) -> (2,5): every corner moved in one step

print("corners before:\n", square)
print("corners after:\n", moved)

plt.plot(square[0], square[1], "b-o", label="before")
plt.plot(moved[0], moved[1], "r-o", label="after matrix @")
plt.xlim(-1, 3)
plt.ylim(-1, 3)
plt.legend()
plt.grid(True)
plt.gca().set_aspect("equal")
plt.savefig("matrix.png")
plt.show()

# 👉 TRY: change the matrix to [[1, 1], [0, 1]]. What happens to the square?
