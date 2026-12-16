# 4. COSINE SIMILARITY — the dot product, but fair.
#
# Problem: the dot product grows just because numbers are BIG.
# Fix: divide by the lengths. Then only the DIRECTION matters.
#   result  1 = pointing the same way (very similar)
#   result  0 = unrelated
#   result -1 = opposite
#
# Run:  ../.venv/bin/python 4_cosine_similarity.py

import numpy as np

def cosine_similarity(a, b):
    # np.linalg.norm(a) = the length of the vector
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

tea        = np.array([1, 3, 5])
strong_tea = np.array([2, 6, 10])   # same "taste", just twice as strong
milkshake  = np.array([5, 0, 0])
opposite   = np.array([-1, -3, -5])  # opposite of tea
print("dot    tea vs strong_tea:", np.dot(tea, strong_tea))                         # big, because numbers are big
print("cosine tea vs strong_tea:", round(cosine_similarity(tea, strong_tea), 3))    # 1.0 -> same direction
print("cosine tea vs milkshake :", round(cosine_similarity(tea, milkshake), 3))     # low -> different
print("cosine tea vs opposite  :", round(cosine_similarity(tea, opposite), 3))      # -1.0 -> opposite
print("cosine milkshake vs opposite:", round(cosine_similarity(milkshake, opposite), 3))  # low -> different
# 👉 TRY: make an "opposite" drink, e.g.  np.array([-1, -3, -5])
#    What cosine do you get against tea?
