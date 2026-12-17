# 1. ASK FOR JSON — just ask nicely in the prompt... and watch it break.
#
# Run:  ../.venv/bin/python 1_ask_for_json.py

import json
import ollama

EMAIL = "hi, this is Priya from Pune, call me on 98765 43210 or mail priya.k@gmail.com, need 3 boxes of green tea by friday"
PROMPT = f"Extract name, city, phone, email, product, quantity from this message as JSON.\n\n{EMAIL}"

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": PROMPT}],
)
reply = response.message.content
print("MODEL SAID:\n" + reply + "\n")

# json.loads turns JSON text into a Python dictionary — IF the text is pure JSON.
try:
    data = json.loads(reply)
    print("✅ parsed:", data)
except json.JSONDecodeError as error:
    print("❌ json.loads failed:", error)

# 👉 TRY: add "Reply with ONLY the JSON, no other text." to the end of PROMPT.
#    Does it parse now? Run it 3 times — does it work every time?
