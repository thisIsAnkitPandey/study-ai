# 3. DOT PRODUCT — one number that says "how much do two vectors agree?"
#
# Describe drinks with 3 numbers: [sweet, bitter, hot]   (0 = not at all, 5 = very)
#
# Run:  ../.venv/bin/python 3_dot_product.py

import numpy as np

coffee   = np.array([1, 5, 5])
tea      = np.array([1, 3, 5])
milkshake = np.array([5, 0, 0])
hot_chocolate = np.array([5, 1, 5])
# Dot product = multiply position by position, then add it all up.
#   coffee · tea = 1*1 + 5*3 + 5*5 = 1 + 15 + 25 = 41
print("by hand      :", 1*1 + 5*3 + 5*5)
print("numpy        :", np.dot(coffee, tea))

# Big number = they agree on the same things. Small = they don't.
print("coffee · tea      :", np.dot(coffee, tea))        # both bitter + hot
print("coffee · milkshake:", np.dot(coffee, milkshake))  # nothing in common
print("coffee · hot_chocolate:", np.dot(coffee, hot_chocolate))
print("milkshake · hot_chocolate:", np.dot(milkshake, hot_chocolate))
# 👉 TRY: add  hot_chocolate = np.array([5, 1, 5])  and compare it with
#    coffee and with milkshake. Which is it closer to? Does that match your gut?
