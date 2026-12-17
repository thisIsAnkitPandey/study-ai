# 5. FINAL PROMPT — my improved version after 4 rounds of the eval loop.
#    Score history:  1/10 basic → 5/10 phone+quantity rules → 8/10 product rule + phone cleaned in code → 10/10 name rule
#    (The phone cleanup lives in extractor.py, so every file gets it.)
#
# Run:  ../.venv/bin/python 5_final_prompt.py

from test_cases import TEST_CASES
from extractor import extract

def same(a, b):
    return str(a).strip().lower() == str(b).strip().lower()

# Each rule was added because the eval showed a real failure.
FINAL_PROMPT = (
    "Extract the order details from this message. Rules: "
    "name = the person's name as written in the message text, not taken from the email address. "    # fixed 'vik'
    "phone = exactly 10 digits, no spaces, dashes or country code (+91 or a leading 0). "              # fixed most phones
    "quantity = a number (e.g. 'a dozen' = 12). "                                                      # fixed 'a dozen'
    "product = only the product name in lowercase, without quantity or packaging (e.g. 'white tea', not '10 tins of white tea'). "  # fixed product
    "Capitalise names and cities."
)

correct_cases = 0
for number, case in enumerate(TEST_CASES, start=1):
    got, response = extract(case["input"], prompt=FINAL_PROMPT)
    wrong = [field for field in case["expected"] if not same(got[field], case["expected"][field])]

    if wrong:
        details = ", ".join(f"{f}: got {got[f]!r}" for f in wrong)
        print(f"❌ case {number}: {details}")
    else:
        print(f"✅ case {number}")
        correct_cases += 1

print(f"\nSCORE: {correct_cases}/{len(TEST_CASES)} correct")

# 👉 TRY: write ONE new messy email in test_cases.py (with its expected answer) and run again.
#    Does the "perfect" prompt still pass on an email it was never tuned for?
