# 5. EMBEDDINGS MAP — see 768-number vectors on a flat chart.
#    We can't draw 768 dimensions, so we SQUASH them to 2 while keeping the biggest
#    differences (this is called PCA). Words with similar meaning should land close together.
#
# Run:  ../.venv/bin/python 5_embeddings_map.py      (needs Ollama; opens a window, saves map.png)

import numpy as np
import ollama
import matplotlib.pyplot as plt

words = [
    "apple", "banana", "mango", "orange",       # fruits
    "dog", "cat", "tiger", "horse",             # animals
    "car", "bus", "train", "bicycle",           # vehicles
    "lemon", "wolf", "truck",                   # my TRY: one more of each
]

vectors = np.array(ollama.embed(model="nomic-embed-text", input=words).embeddings)
print("before:", vectors.shape)     # (number of words, 768)

# PCA in 3 lines. You don't need the math inside yet: it finds the 2 directions
# in which the words differ the MOST, and measures each word along them.
centered = vectors - vectors.mean(axis=0)     # move the middle of all points to 0
_, _, directions = np.linalg.svd(centered)    # rows of "directions" = best directions, best first
points = centered @ directions[:2].T          # (words, 768) @ (768, 2) -> (words, 2)
print("after: ", points.shape)      # (words, 2): now we can draw it

plt.scatter(points[:, 0], points[:, 1])       # [:, 0] = column 0 = all x values
for word, (x, y) in zip(words, points):
    plt.text(x, y, " " + word)
plt.title(f"{len(words)} words, squashed from 768 numbers to 2")
plt.savefig("map.png")
plt.show()

# 👉 TRY: add "lemon", "wolf" and "truck" to the list. Do they land next to their group?
