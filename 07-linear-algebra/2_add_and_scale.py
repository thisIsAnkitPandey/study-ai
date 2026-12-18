# 2. ADD & SCALE — the two basic things you can do with vectors.
#    Add   = put arrows tip to tail ("tea" + "sugar" = "sweet tea").
#    Scale = multiply by a number: same direction, longer or shorter arrow.
#
# Run:  ../.venv/bin/python 2_add_and_scale.py      (opens a window, also saves add_scale.png)

import numpy as np
import matplotlib.pyplot as plt

tea   = np.array([1, 4])   # [sweet, hot]
sugar = np.array([3, 0])   # pure sweetness, no heat

sweet_tea = tea + sugar    # add number by number: [1+3, 4+0] = [4, 4]
big_tea   = tea * 1.5      # scale every number:   [1.5, 6.0]

print("tea + sugar =", sweet_tea)
print("tea * 1.5   =", big_tea)

def draw(start, v, color, label):
    plt.arrow(start[0], start[1], v[0], v[1], head_width=0.15,
              length_includes_head=True, color=color, label=label)

draw([0, 0], big_tea, "lightgray", "tea * 1.5 (same direction, longer)")   # drawn first so tea shows on top
draw([0, 0], tea, "blue", "tea")
draw(tea, sugar, "orange", "+ sugar (starts at tea's tip)")
draw([0, 0], sweet_tea, "green", "= sweet tea")

plt.xlim(-5, 7)       # room on the negative side too (for the TRY below)
plt.ylim(-5, 7)
plt.axhline(0, color="black", linewidth=0.5)   # draw the x and y axes through (0, 0)
plt.axvline(0, color="black", linewidth=0.5)
plt.xlabel("sweet")
plt.ylabel("hot")
plt.legend()
plt.gca().set_aspect("equal")
plt.savefig("add_scale.png")
plt.show()

# Why it matters: in embeddings, adding vectors mixes meanings, and an average of
# many sentence vectors is a vector for the whole document.

# 👉 TRY: change 1.5 to -1. Where does the gray arrow point now?
