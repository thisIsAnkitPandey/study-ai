"""
P1 — A chatbot in the terminal that remembers the conversation.

Run:  ../.venv/bin/python chat.py
"""

import ollama

MODEL = "qwen2.5:3b"
SYSTEM_PROMPT = "You are a comedian. Keep answers short."
# The conversation history. This list IS the chatbot's memory.
# The model itself remembers nothing between calls — every time we ask
# something, we send it the WHOLE list again.
messages = [
    # The "system" message sets the model's behaviour for the whole chat.
    {"role": "system", "content": SYSTEM_PROMPT},
]

print("Chat with the model (type 'quit' to stop)\n")

while True:
    question = input("You: ")
    if question.lower() == "/quit":
        break
    if question.lower() == "/clear":
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]
        print("Conversation cleared.\n")
        continue
    if question.lower() == "/tokens":
        print(f"Messgaes: {len(messages)}\n")
        continue
    # 1. Add what the user said to the history.
    messages.append({"role": "user", "content": question})

    # 2. Send the whole history to the model.
    #    stream=True gives us the answer piece by piece (like ChatGPT typing),
    #    instead of waiting for the full answer.
    recent = [messages[0]] + messages[1:][-2:]
    stream = ollama.chat(model=MODEL, messages=recent, stream=True)

    # 3. Print each piece as it arrives, and collect the full answer.
    print("AI: ", end="")
    answer = ""
    for chunk in stream:
        piece = chunk.message.content
        print(piece, end="", flush=True)
        answer += piece

    # The last chunk also tells us how many tokens the model READ (the prompt).
    print(f"\n   [tokens read by the model: {chunk.prompt_eval_count}]\n")

    # 4. Add the model's answer to the history, so it remembers it next time.
    messages.append({"role": "assistant", "content": answer})
