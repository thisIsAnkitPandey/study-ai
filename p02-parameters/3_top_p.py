# 3. TOP_P — keep only the top words whose chances add up to p.
#    0.1 = only the very top word (repetitive)
#    1.0 = every word allowed (varied)
#
# Run:  ../.venv/bin/python 3_top_p.py

import ollama

PROMPT = "Suggest a name for a tea shop. Reply with only the name."

for p in [0.1, 1.0]:
    print(f"top_p={p}")
    for run in range(3):
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[{"role": "user", "content": PROMPT}],
            options={"temperature": 1.0, "top_p": p},
        )
        print("  ", response.message.content)

# 👉 TRY: change "temperature": 1.0 to 1.5. Guess first: will top_p=0.1
#    still give the same answer 3 times?
