# 4. COMPARE — the real reason evals exist: is version B actually better than A?
#    Same test cases, two prompts, two scores. No guessing.
#
# Run:  ../.venv/bin/python 4_compare_prompts.py

from test_cases import TEST_CASES
from extractor import extract

def same(a, b):
    return str(a).strip().lower() == str(b).strip().lower()

def score(prompt):
    """Run every test case with this prompt. Return how many were fully correct."""
    correct = 0
    for case in TEST_CASES:
        got, response = extract(case["input"], prompt)
        if all(same(got[f], case["expected"][f]) for f in case["expected"]):
            correct += 1
    return correct

PROMPT_A = "Extract the order details from this message."

PROMPT_B = (
    "Extract the order details from this message. Rules: "
    "phone = exactly 10 digits, no spaces, dashes or country code (+91 or a leading 0). "
    "quantity = a number (e.g. 'a dozen' = 12). "
    "Capitalise names and cities."
)

print("A:", score(PROMPT_A), "/", len(TEST_CASES))
print("B:", score(PROMPT_B), "/", len(TEST_CASES))

# 👉 TRY: the product field often comes back as "10 tins of white tea".
#    Add one rule to PROMPT_B to fix that. Does B's score go up?
