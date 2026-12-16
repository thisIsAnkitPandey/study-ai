# 6. TOKENS — how many tokens went IN and came OUT (what cloud APIs bill you for).
#
# Run:  ../.venv/bin/python 6_tokens.py

import ollama

PROMPT = "Explain what tea is in 3 sentences."

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": PROMPT}],
)

input_tokens = response.prompt_eval_count   # tokens the model READ
output_tokens = response.eval_count         # tokens the model WROTE

print(response.message.content, "\n")
print("input tokens :", input_tokens)
print("output tokens:", output_tokens)

# Pretend cloud prices (made-up round numbers): $1 per million input, $5 per million output.
cost = input_tokens * 1 / 1_000_000 + output_tokens * 5 / 1_000_000
print(f"cost if this were a cloud API: ${cost:.6f}")

# 👉 TRY: change PROMPT to a much longer question. Which number grows?
