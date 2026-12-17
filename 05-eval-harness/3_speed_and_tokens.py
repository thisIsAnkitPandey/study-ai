# 3. SPEED & TOKENS — accuracy isn't everything. How fast? How much would it cost?
#
# Run:  ../.venv/bin/python 3_speed_and_tokens.py

import time
from test_cases import TEST_CASES
from extractor import extract

def same(a, b):
    return str(a).strip().lower() == str(b).strip().lower()

correct_cases = 0
total_seconds = 0
total_input_tokens = 0
total_output_tokens = 0

for case in TEST_CASES:
    start = time.perf_counter()                    # a stopwatch: read the time before...
    got, response = extract(case["input"])
    total_seconds += time.perf_counter() - start   # ...and after. The difference = how long it took.

    total_input_tokens += response.prompt_eval_count   # tokens read  (P2!)
    total_output_tokens += response.eval_count         # tokens written

    if all(same(got[f], case["expected"][f]) for f in case["expected"]):
        correct_cases += 1

n = len(TEST_CASES)
print(f"accuracy      : {correct_cases}/{n}")
print(f"avg time      : {total_seconds / n:.2f} s per message")
print(f"avg tokens    : {total_input_tokens / n:.0f} in, {total_output_tokens / n:.0f} out")

# 👉 TRY: in extractor.py change "qwen2.5:3b" to "qwen2.5:0.5b" (run `ollama pull qwen2.5:0.5b` first).
#    Faster? More or less accurate? That's the size vs quality trade-off.
