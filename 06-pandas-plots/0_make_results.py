# 0. MAKE THE DATA — run the eval from folder 05 with 3 prompts and save every result
#    to results.csv (a table file you can also open in Excel / Google Sheets).
#    Takes ~2 minutes. You only need to run this once.
#
# Run:  ../.venv/bin/python 0_make_results.py

import sys
import time
import pandas as pd

sys.path.append("../05-eval-harness")      # let Python find the files in folder 05
from test_cases import TEST_CASES
from extractor import extract

PROMPTS = {
    "basic": "Extract the order details from this message.",
    "rules": (
        "Extract the order details from this message. Rules: "
        "phone = exactly 10 digits, no spaces, dashes or country code (+91 or a leading 0). "
        "quantity = a number (e.g. 'a dozen' = 12). Capitalise names and cities."
    ),
    "final": (
        "Extract the order details from this message. Rules: "
        "name = the person's name as written in the message text, not taken from the email address. "
        "phone = exactly 10 digits, no spaces, dashes or country code (+91 or a leading 0). "
        "quantity = a number (e.g. 'a dozen' = 12). "
        "product = only the product name in lowercase, without quantity or packaging (e.g. 'white tea', not '10 tins of white tea'). "
        "Capitalise names and cities."
    ),
}

def same(a, b):
    return str(a).strip().lower() == str(b).strip().lower()

rows = []                                   # one row per (prompt, test case)
for prompt_name, prompt in PROMPTS.items():
    for number, case in enumerate(TEST_CASES, start=1):
        start = time.perf_counter()
        got, response = extract(case["input"], prompt)
        seconds = time.perf_counter() - start

        rows.append({
            "prompt": prompt_name,
            "case": number,
            "correct": all(same(got[f], case["expected"][f]) for f in case["expected"]),
            "seconds": round(seconds, 2),
            "tokens_in": response.prompt_eval_count,
            "tokens_out": response.eval_count,
        })
    print("done:", prompt_name)

table = pd.DataFrame(rows)                  # list of dicts -> a table (a "DataFrame")
table.to_csv("results.csv", index=False)    # save it. index=False = don't add a row-number column
print("saved results.csv with", len(table), "rows")
