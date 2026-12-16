# 5. STOP — the model stops as soon as it is about to write this text.
#
# Run:  ../.venv/bin/python 5_stop.py

import ollama

PROMPT = "List 5 types of tea, one per line, numbered 1. to 5."

for stop in [[], ["\n"]]:
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": PROMPT}],
        options={"temperature": 0, "stop": stop},
    )
    print(f"stop={stop}")
    print(response.message.content, "\n")

# 👉 TRY: change ["3."] to ["\n"]. How many lines do you get now?
