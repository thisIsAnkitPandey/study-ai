# 4. BAR CHART — show the accuracy of each prompt as a picture.
#    Matplotlib draws charts; Pandas gives it the numbers.
#
# Run:  ../.venv/bin/python 4_bar_chart.py      (opens a window, also saves accuracy.png)

import pandas as pd
import matplotlib.pyplot as plt      # "plt" is the standard short name

table = pd.read_csv("results.csv")
accuracy = table.groupby("prompt")["correct"].mean() * 100     # one number per prompt
accuracy = accuracy[["basic", "rules", "final"]]               # put them in the order we built them

plt.bar(accuracy.index, accuracy.values)      # x = prompt names, y = accuracy
plt.title("Extractor accuracy by prompt")
plt.xlabel("prompt")
plt.ylabel("accuracy (%)")
plt.ylim(0, 100)                              # y axis from 0 to 100, so bars are honest

plt.savefig("accuracy.png")                   # save the chart as an image file
plt.show()                                    # open a window with the chart

# 👉 TRY: change "correct" to "seconds" (and the labels + remove ylim). Which prompt is slowest?
