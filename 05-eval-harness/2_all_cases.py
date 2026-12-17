# 2. ALL CASES — run every test case and get ONE score.
#    A case counts as correct only if EVERY field is right.
#
# Run:  ../.venv/bin/python 2_all_cases.py

from test_cases import TEST_CASES
from extractor import extract

def same(a, b):
    return str(a).strip().lower() == str(b).strip().lower()

correct_cases = 0
for number, case in enumerate(TEST_CASES, start=1):    # enumerate gives 1, 2, 3... alongside each case
    got, response = extract(case["input"])
    wrong = [field for field in case["expected"] if not same(got[field], case["expected"][field])]

    if wrong:
        details = ", ".join(f"{f}: got {got[f]!r}" for f in wrong)
        print(f"❌ case {number}: {details}")
    else:
        print(f"✅ case {number}")
        correct_cases += 1

print(f"\nSCORE: {correct_cases}/{len(TEST_CASES)} correct")

# 👉 TRY: look at the ❌ lines. Which FIELD fails most often?
#    (That tells you what to fix first.)
