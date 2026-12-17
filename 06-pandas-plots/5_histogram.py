# 5. HISTOGRAM — how are the response times spread out?
#    An average hides things. A histogram shows ALL the values: are most fast? any very slow?
#
# Run:  ../.venv/bin/python 5_histogram.py      (opens a window, also saves times.png)

import pandas as pd
import matplotlib.pyplot as plt

table = pd.read_csv("results.csv")

# hist() puts the values into "bins" (ranges like 2.5–3.0 s) and draws how many fall in each.
plt.hist(table["seconds"], bins=10)
plt.axvline(table["seconds"].mean(), color="red", label="average")   # a red line at the average
plt.title("How long each extraction took (30 runs)")
plt.xlabel("seconds")
plt.ylabel("number of runs")
plt.legend()

plt.savefig("times.png")
plt.show()

# 👉 TRY: change bins=10 to bins=3, then bins=30. Which one tells the story best?
