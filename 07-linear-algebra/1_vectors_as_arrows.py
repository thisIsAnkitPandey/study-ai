# 1. VECTORS AS ARROWS — a vector is just a list of numbers, but you can DRAW it.
#    Two numbers = a point on a flat chart (x, y). The arrow goes from (0, 0) to that point.
#
# Run:  ../.venv/bin/python 1_vectors_as_arrows.py      (opens a window, also saves arrows.png)

import numpy as np
import matplotlib.pyplot as plt

# Same idea as folder 03, but only 2 numbers so we can draw them: [sweet, hot]
drinks = {
    "tea":          np.array([1, 4]),
    "hot chocolate": np.array([5, 4]),
    "milkshake":    np.array([5, 0]),
    "iced tea": np.array([2, 0])
}

for name, v in drinks.items():
    # plt.arrow(start_x, start_y, move_x, move_y): draw an arrow from (0,0) to the vector's point
    plt.arrow(0, 0, v[0], v[1], head_width=0.15, length_includes_head=True)
    plt.text(v[0], v[1], " " + name)   # write the name at the tip of the arrow

plt.xlim(-0.5, 6)     # a little space below 0, so arrows on the axis stay visible
plt.ylim(-0.5, 6)
plt.xlabel("sweet")
plt.ylabel("hot")
plt.title("Each drink is an arrow")
plt.gca().set_aspect("equal")          # same scale on both axes, so angles look true
plt.savefig("arrows.png")
plt.show()

# Arrows pointing in a SIMILAR DIRECTION = similar drinks. That's all cosine similarity measures.

# 👉 TRY: add "iced tea": np.array([2, 0]). Which arrow does it point closest to?
