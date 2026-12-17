# 2. FORMAT="json" — force the model to reply with valid JSON only.
#
# Run:  ../.venv/bin/python 2_format_json.py

import json
import ollama

EMAIL = "hi, this is Priya from Pune, call me on 98765 43210 or mail priya.k@gmail.com, need 3 boxes of green tea by friday"
PROMPT = f"Extract name, city, phone, email, product, quantity from this message as JSON.\n\n{EMAIL}"

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": PROMPT}],
    format="json",          # <- the model can ONLY write valid JSON now
)

data = json.loads(response.message.content)   # always works now
print("parsed:", data)
print("keys  :", list(data.keys()))           # ...but which keys did it choose?

# 👉 TRY: run it 3 times. Are the keys always exactly the 6 you asked for?
