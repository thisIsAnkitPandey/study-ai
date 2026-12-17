# 3. GROUP — one summary line per prompt. This is the table you'd show your team.
#
# Run:  ../.venv/bin/python 3_group.py

import pandas as pd

table = pd.read_csv("results.csv")

# groupby("prompt") = split the rows into one group per prompt,
# then .mean() = average every column inside each group.
# (The mean of True/False = the fraction that is True = the accuracy!)
summary = table.groupby("prompt")[["correct", "seconds", "tokens_in", "tokens_out"]].mean()
print(summary)

# Make it nicer: accuracy as a percentage, rounded.
summary["correct"] = summary["correct"] * 100
print("\nROUNDED (correct = %):")
print(summary.round(1))

# 👉 TRY: change .mean() to .max(). What does each number mean now?
