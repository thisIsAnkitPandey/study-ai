# 1. ONE CASE — run the extractor on one test case and compare field by field.
#
# Run:  ../.venv/bin/python 1_one_case.py

# Import from OUR OWN files in this folder (test_cases.py and extractor.py).
# "from test_cases import TEST_CASES" = open test_cases.py and take the TEST_CASES list.
from test_cases import TEST_CASES
from extractor import extract          # the function that sends a message to the model

# TEST_CASES is a list of dictionaries. [0] = the first one (Python counts from 0).
# Each case looks like: {"input": "hi, this is Priya...", "expected": {"name": "Priya", ...}}
case = TEST_CASES[1]

# Send the case's input (the messy email) to the model.
# extract() returns TWO things, so we catch them in two variables:
#   got      = the model's answer as a dictionary, e.g. {"name": "Priya", "phone": "98765 43210", ...}
#   response = the full reply from Ollama (has token counts etc. — we use it in file 3)
got, response = extract(case["input"])

print("INPUT:", case["input"], "\n")   # show the email we tested

# Go through every field in the expected answer.
# .items() gives each key AND its value together: ("name", "Priya"), ("city", "Pune"), ...
for field, expected in case["expected"].items():
    actual = got[field]                # what the model said for this same field

    # Is it right? str() turns everything into text (so 3 and "3" compare fine),
    # .strip() removes spaces at the ends, .lower() ignores capitals ("pune" == "Pune").
    correct = str(actual).strip().lower() == str(expected).strip().lower()

    mark = "✅" if correct else "❌"     # one-line if/else: pick ✅ when correct, else ❌

    # f-string printing. Two formatting tricks:
    #   {field:9}           = pad the field name to 9 characters, so the columns line up
    #   {expected!r:24}     = !r shows quotes around text ('Priya'), :24 pads to 24 characters
    print(f"{mark} {field:9} expected={expected!r:24} got={actual!r}")

# 👉 TRY: change TEST_CASES[0] to TEST_CASES[1]. Which fields go wrong now?
