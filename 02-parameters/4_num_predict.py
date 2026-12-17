# 4. NUM_PREDICT — the maximum number of tokens the model may write.
#    If it hits the limit, the answer is cut off and done_reason = "length".
#
# Run:  ../.venv/bin/python 4_num_predict.py

import ollama

PROMPT = "Explain what tea is in 3 sentences."

for limit in [40, 200]:
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": PROMPT}],
        options={"num_predict": limit},
    )
    print(f"num_predict={limit}  done_reason={response.done_reason}")
    print("  ", response.message.content, "\n")

# 👉 TRY: change 10 to 40. Is the answer still cut off?
