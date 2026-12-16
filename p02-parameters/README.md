# P2 — Parameters Playground

Six tiny scripts. Each one sends the same kind of prompt to a local model (`qwen2.5:3b` via Ollama) and changes **one setting**, so you can see exactly what it does.

## Run

```bash
ollama pull qwen2.5:3b
pip install ollama
python 1_temperature.py    # then 2_seed.py, 3_top_p.py, ...
```

| File | Setting | What it shows |
|---|---|---|
| `1_temperature.py` | temperature | 0 = same answer every time; higher = more random |
| `2_seed.py` | seed | same seed + same settings = same "random" answer |
| `3_top_p.py` | top_p | keeps only the top words whose chances add up to p |
| `4_num_predict.py` | num_predict | max output tokens; `done_reason="length"` means cut off |
| `5_stop.py` | stop | the model stops when it's about to write this text |
| `6_tokens.py` | — | input vs output token counts and a pretend cloud cost |

## What I learned

- **How a word is picked:** model scores every token → temperature turns scores into chances → top_k / top_p remove unlikely tokens → a random number (from the seed) picks one → repeat until an end token, a stop sequence, or num_predict.
- **Temperature** divides the scores: below 1 = sharper (top word wins more), 1 = the model's natural odds, above 1 = flatter. It only matters when the model is unsure. "Canberra" stayed the answer even at temperature 4, because Ollama's default top_k/top_p had already removed every other word. With the filters off, temperature 4 produced nonsense.
- **Seed** fixes the sequence of random numbers, so you can reproduce an answer. To reproduce a bug, save the seed, settings, model, and the whole message history.
- **done_reason** is the only reliable way to know whether an answer finished. A cut-off answer can look complete.
- **Tokens ≠ words** (~¾ word per token). Cloud APIs bill input and output tokens separately; output is pricier. Hidden template text (role markers, default system prompt) counts as input too.
- **Rule of thumb:** temperature 0 for JSON/extraction/tools, ~0.3–0.7 for chatbots, ~0.8–1.2 for brainstorming.
