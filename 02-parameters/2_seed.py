# 2. SEED — fixes the random numbers, so a "random" answer can be repeated.
#    Same seed + same settings = same answer.
#
# Run:  ../.venv/bin/python 2_seed.py

import ollama

PROMPT = "Suggest a name for a tea shop. Reply with only the name."

for seed in [42, 42, 7]:
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": PROMPT}],
        options={"temperature": 1.0, "seed": seed},
    )
    print(f"seed={seed}:", response.message.content)

# 👉 TRY: run this file twice. Are the answers the same both times?
