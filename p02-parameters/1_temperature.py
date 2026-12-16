# 1. TEMPERATURE — how random the choice of each word is.
#    0 = always the top word (same answer every time)
#    higher = more random (different answers)
#
# Run:  ../.venv/bin/python 1_temperature.py

import ollama

PROMPT = "What is the capital of Australia? One word."

for temp in [0, 2, 4]:
    print(f"temperature={temp}")
    for run in range(3):
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[{"role": "user", "content": PROMPT}],
            options={"temperature": temp},
        )
        print("  ", response.message.content)

# 👉 TRY: change PROMPT to "What is the capital of Australia? One word."
#    and the list to [0, 2, 4]. When does it start getting the fact wrong?
