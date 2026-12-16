# P1 — CLI chatbot with memory

A terminal chatbot (local model via Ollama) that remembers the conversation.

## Run
```bash
../.venv/bin/python chat.py
```
Commands: `/clear` (wipe memory, keep personality) · `/tokens` (message count) · `/quit`

## What I learned
- The model is **stateless**: "memory" is just the `messages` list we resend every turn.
- Tokens read grow every turn → slower and more expensive as the chat gets long.
- A sliding window (system message + last N messages) caps the cost, but the model forgets older facts.
- Edge case I caught: `[messages[0]] + messages[-6:]` duplicates the system message in short chats — fixed with `messages[1:][-6:]`.
