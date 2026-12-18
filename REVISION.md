# Revision — Quizzes & Interview Questions

How to revise: read the question, **answer out loud first**, then click to reveal the answer.
(The ▶ arrows open on GitHub and in VS Code's Markdown preview: `Ctrl+Shift+V`.)

---

## P1 — CLI chatbot

### My quiz — ✅ 5/5

<details><summary>1. Where was the chat's "memory" stored, and why there?</summary>

In **my program's `messages` list**, not in the model, because the model is stateless. The list is resent every turn.
</details>

<details><summary>2. Why do the tokens grow every turn? Name two problems.</summary>

The whole history is resent every turn. Problems: **cost goes up**, and **the context limit fills up**. (A third: it gets **slower**, because there's more to read before answering.)
</details>

<details><summary>3. Trade-off of keeping only the last 6 messages? Better approach?</summary>

Cheaper, but older facts are lost (e.g. the user's name from message 1). Better: **summarise the old messages** and keep the summary. (Built in P20; long-term memory in AG5.)
</details>

<details><summary>4. What does the system message do, and why keep it when trimming?</summary>

It sets the personality and rules. If it's trimmed, the model forgets its role (the comedian becomes a plain assistant). Keep it as `messages[0]`, and don't duplicate it (my bug catch: `messages[1:][-6:]`).
</details>

<details><summary>5. What does stream=True change? Is the full answer faster?</summary>

It shows words as they are generated, so it **feels** faster (lower time to first token). The full answer is **not** faster overall.
</details>

### Interview questions

<details><summary>What does it mean that an LLM is "stateless"?</summary>

It remembers nothing between calls. Every request must include everything the model should know: the system prompt plus the whole conversation so far. "Memory" in a chatbot is just your app resending the history.
</details>

<details><summary>What are the message roles (system / user / assistant)?</summary>

- **system**: instructions and personality ("You are a helpful support agent…"). Usually first.
- **user**: what the person typed.
- **assistant**: what the model replied earlier. Sending these back lets the model see its own previous answers.
</details>

<details><summary>What is a context window?</summary>

The maximum number of tokens the model can read in one request (input + output). If the conversation is longer, you must trim, summarise, or retrieve only the relevant parts.
</details>

<details><summary>How do you handle a conversation that grows too long?</summary>

1. **Sliding window**: keep the system prompt + the last N messages (simple, but forgets old facts).
2. **Summarisation**: replace old messages with a short summary.
3. **Retrieval / long-term memory**: store facts and fetch only the relevant ones when needed.
</details>

<details><summary>Why use streaming? Does it make the model faster?</summary>

It doesn't make the full answer faster. It shows tokens as they are generated, so the user sees the first words almost immediately (lower **time to first token**). The app feels much faster even though the total time is the same.
</details>

---

## 07 — Linear algebra with pictures (A2)

### Quiz (3/3)

**1. Iced tea `[2, 0]` and milkshake `[5, 0]` have cosine 1, though milkshake is 2.5× sweeter. Why? How would you measure "how much more"?**
Cosine only looks at direction, not length. The dot product grows with length (iced·milk = 10, milk·milk = 25), and distance (here 3 units) also captures it.

**2. Apply `[[2, 0], [0, 1]]` to the point (3, 5).**
(6, 5). Each row is a formula: new x = 2×3 + 0×5 = 6, new y = 0×3 + 1×5 = 5. x doubles, y stays.

**3. 1000 questions and 50,000 chunks (768 numbers each): shape of `Q @ S.T`? Best chunk for one question?**
(1000, 50000). Take `argmax` of that question's row (in RAG, the top few). At this size it's ~400 MB, so real systems use a vector database.

### Interview questions

<details><summary>What is an embedding, in linear-algebra terms?</summary>

A vector (e.g. 768 numbers) that represents the meaning of a text. Texts with similar meanings point in similar directions, so they land close together in that space. Search = find the vectors nearest to the query's vector.
</details>

<details><summary>What does a matrix do to a vector?</summary>

It moves it to a new vector (a linear transformation: stretch, rotate, shear, project). Each row of the matrix is a dot product with the vector, giving one coordinate of the result. A neural network layer is a matrix multiply (plus a bias and a non-linearity).
</details>

<details><summary>What is the shape rule for matrix multiplication?</summary>

`(a, n) @ (n, b) → (a, b)`. The inner dimensions must match and disappear. Shape mismatches are the most common bug in AI code; `.T` (transpose) flips rows and columns to make them line up.
</details>

<details><summary>Why can't you score a query against millions of vectors with a plain matrix multiply?</summary>

It compares against every vector: memory and time grow with the number of documents (1000 × 50,000 scores ≈ 400 MB). Vector databases use approximate nearest-neighbour indexes (e.g. HNSW) to search only the region near the query.
</details>

<details><summary>What is PCA used for with embeddings?</summary>

Reducing many dimensions (768) to a few (2–3) while keeping the biggest differences, mainly to visualise clusters. It loses information, so search still uses the full vectors.
</details>

---

## 06 — Pandas + Matplotlib (A1)

### Quiz (3/3)

**1. The final prompt is 100% accurate vs 50% for basic, but uses 176 input tokens instead of 76 at the same speed. Which do you pick for 1 lakh emails a day?**
The final prompt. Speed is the same because output tokens are the same (~65). Trade-off: input tokens cost money, so the input bill is ~2.3× higher. But 50% wrong orders cost far more. Next step: try to shorten the prompt while the eval stays at 100%.

**2. "The average is 3.7 s, so every user gets an answer in ~3.7 s." Why is that wrong?**
The average hides the slow runs: some took up to 5 s (cold start). A histogram shows the full spread. Real systems track p95 latency.

**3. Embeddings + cosine vs grouping eval results: NumPy or Pandas?**
Embeddings → NumPy (just numbers, math with `@`). Grouping results → Pandas (named table with mixed types).

### Interview questions

<details><summary>NumPy vs Pandas: what's the difference?</summary>

NumPy is a fast grid of numbers of one type, used for math (vectors, matrices, embeddings). Pandas is a table (DataFrame) with named columns of different types (text, bools, numbers), used for loading, filtering, grouping and cleaning data. Pandas is built on top of NumPy.
</details>

<details><summary>How would you find which prompt version performs best from a CSV of eval results?</summary>

`pd.read_csv` → `groupby("prompt")[["correct", "seconds", "tokens_in"]].mean()`. The mean of a True/False column is the accuracy. Then compare accuracy against cost (tokens) and latency.
</details>

<details><summary>What is p95 latency and why use it instead of the average?</summary>

The time within which 95% of requests finish. The average hides slow outliers (cold starts, long inputs); p95 shows what the slowest real users experience. In Pandas: `df["seconds"].quantile(0.95)`.
</details>

<details><summary>Why doesn't a longer prompt make an LLM much slower?</summary>

Input tokens are processed in parallel in one pass (prefill). Output tokens are generated one at a time (decode), so latency mostly depends on output length. A longer prompt mainly raises cost (and slightly the time to first token).
</details>

<details><summary>Which charts would you use to show eval results?</summary>

A bar chart to compare one number across versions (accuracy per prompt), a histogram to show a distribution (latency spread), and a line chart for values over time (score per run, training loss). Start the y-axis at 0 for bar charts so differences aren't exaggerated.
</details>

---

## 05 — Eval harness (EH)

### My quiz — ✅ 4/4

<details><summary>1. The extractor looked fine by eye but scored 1/10. Why did eyeballing miss it?</summary>

I only tested one email. An eval runs many cases and gives a score you can compare after every change.
</details>

<details><summary>2. The product rule raised the score but broke case 7's name. What's that called, how do you catch it?</summary>

A **regression**. Catch it by rerunning **all** cases after every change, because the break is often where you weren't looking. (Later: run evals automatically on every push, P32.)
</details>

<details><summary>3. When do you fix something in code instead of the prompt?</summary>

When it's exact and rule-based (digits, formats): code is 100% reliable, free and instant, and it helps every prompt (file 2 went 1/10 → 6/10 with no prompt change). Use the model for the fuzzy part.
</details>

<details><summary>4. 10/10 after tuning on these 10 cases. Why isn't it ready?</summary>

**Overfitting**: the prompt was tuned to these exact cases. Test on new emails it was never tuned on (a held-out set), and use more cases (50–200).
</details>

### Interview questions

<details><summary>What is an eval and why do you need one?</summary>

An automated test set (inputs + expected outputs) plus a scoring method. It turns "looks right" into a number, so you can compare prompts/models/settings and catch regressions before shipping.
</details>

<details><summary>What do you measure in an LLM eval?</summary>

Quality (accuracy, per-field or per-task), latency (avg, plus time to first token), cost (input/output tokens), reliability (failure/invalid-format rate), and safety. Look at quality, speed and cost together.
</details>

<details><summary>How do you score LLM outputs?</summary>

Cheapest that works: exact match → code rules (format, properties) → LLM-as-judge (a stronger model, for open-ended answers) → human review (final truth on small samples).
</details>

<details><summary>How do you build a good test set?</summary>

Real, messy, varied inputs, including hard edge cases; expected answers written carefully (they define "correct"); enough cases (50–200 for decisions); a held-out part you never tune on; add every real bug you find as a new case.
</details>

<details><summary>What is overfitting to an eval?</summary>

Tuning the prompt until your specific test cases pass, so the score no longer reflects real-world performance. Prevent it with a held-out set and fresh cases.
</details>

<details><summary>Your eval score dropped after a change. What do you do?</summary>

Compare the failures before and after (which cases/fields changed), check whether it's a real regression or noise/a debatable test case, then fix or revert. Never judge by the total alone.
</details>

<details><summary>Why can latency differ between two identical runs?</summary>

Machine load, cold starts (loading the model into memory), network/server load for APIs. Report averages over many cases and compare versions under the same conditions. Token counts stay the same.
</details>

---

## 04 — Structured extractor (P3)

### My quiz — ✅ 4/4

<details><summary>1. "Reply with ONLY the JSON" worked 3/3. Why isn't that enough, and what do you use instead?</summary>

A prompt is a request; it can fail sometimes, and at scale that means daily crashes. Use `format=` with a schema: Ollama blocks any token that would break it (constrained decoding). The model isn't changed; its choices are filtered.
</details>

<details><summary>2. The schema allowed "98765 43210" as the phone. Why, and what caught it?</summary>

The schema only checks the type (string), and that is a valid string. My Pydantic `@field_validator` (10 digits, no spaces) caught it, after the model replied.
</details>

<details><summary>3. `deadline: str` is required and the email has no deadline. What happens? Fix?</summary>

The model invents a value ("not specified"), which is a hallucination caused by the schema. Make it optional: `deadline: str | None = None`, so it can return null; then check `if order.deadline is None`.
</details>

<details><summary>4. In the retry loop, how does the model know what it did wrong?</summary>

We append its bad reply (assistant) and the Pydantic error (user) to `messages`. The model is stateless, so it only knows because we resend them.
</details>

### Interview questions

<details><summary>How do you get reliable JSON out of an LLM?</summary>

1. Structured outputs / JSON schema (`format=` in Ollama, "structured outputs" in cloud APIs) so the shape is enforced.
2. Validate with Pydantic (types + business rules).
3. Retry with the error message on failure.
4. temperature 0, and check the finish reason (cut-off JSON is broken JSON).
</details>

<details><summary>JSON mode vs structured outputs (JSON schema)?</summary>

JSON mode guarantees valid JSON syntax but not which keys or types. Structured outputs enforce an exact schema: required keys, types, enums.
</details>

<details><summary>What is constrained decoding?</summary>

At each generation step, tokens that would violate the format/grammar get probability 0, so the model can only produce valid output. It's an extra filter in the sampling loop.
</details>

<details><summary>What is Pydantic and why use it with LLMs?</summary>

A Python library for defining data shapes with type hints. It generates JSON schemas (to send to the model), parses and validates responses, and gives precise error messages (useful for retries). It's Python's equivalent of zod.
</details>

<details><summary>Schema validation vs business-rule validation?</summary>

Schema: structure and types (is `quantity` an integer?). Business rules: meaning (is the phone 10 digits? quantity > 0? valid email?). The schema can be enforced during generation; business rules are checked afterwards in code.
</details>

<details><summary>How do you stop an extractor from hallucinating missing fields?</summary>

Make fields optional (nullable) where data may be missing, tell the model to use null for anything not mentioned, and validate. Required fields force the model to invent something.
</details>

<details><summary>What can go wrong with retries?</summary>

Extra cost and latency (each retry resends everything), and the model may repeat the same mistake. Cap the attempts (e.g. 3), log failures, and have a fallback (flag for human review).
</details>

---

## A1 — Python + NumPy (semantic search from scratch)

### My quiz — ✅ 3/3

<details><summary>1. Why cosine similarity instead of the plain dot product for embeddings?</summary>

The dot product grows with bigger numbers; cosine divides by the lengths, so it only checks **direction** (meaning). tea vs strong_tea: dot 70, cosine 1.0.
</details>

<details><summary>2. "My car needs new tyres" scored 0.40 against a drinks question. How do you read the scores?</summary>

Compare the scores with each other; the highest wins. Each model has its own range, so test any cut-off on your own data first.
</details>

<details><summary>3. 1,000 vectors × 768 numbers, one question. Shapes? Why @?</summary>

`(1000, 768) @ (768,)` → `(1000,)`, one score per document. `@` is much faster than a Python loop. It gives **dot products**; normalise the vectors to length 1 first and they equal cosine (Ollama embeddings are already normalised).
</details>

### Interview questions

<details><summary>What is an embedding?</summary>

A list of numbers (a vector) that represents the meaning of a text. Texts with similar meaning get vectors pointing in similar directions. Example: nomic-embed-text produces 768 numbers per text.
</details>

<details><summary>Why not just use keyword search?</summary>

Keywords break on synonyms, spelling, and capitals ("hot drink" never matched "tea"). Embeddings match by meaning. In practice, many systems combine both ("hybrid search", P18).
</details>

<details><summary>What is cosine similarity? What range does it have?</summary>

dot(a, b) / (|a| × |b|). From -1 (opposite) through 0 (unrelated) to 1 (same direction). It ignores vector length and compares only direction.
</details>

<details><summary>How do dot product, cosine and @ relate? Can dot and cosine rank things differently?</summary>

Cosine = dot ÷ (length × length). Normalise the vectors (length 1) and dot = cosine. `@` = a dot product with every row at once, so **normalise + @ = cosine with every document at once**. Yes, the rankings can differ: vs hot_chocolate, dot ranked coffee (35) above milkshake (25), but cosine ranked milkshake (0.700) above coffee (0.686), because coffee's numbers were simply bigger.
</details>

<details><summary>What does normalising a vector mean, and why do it?</summary>

Dividing it by its length so its length becomes 1. Then dot product = cosine, so you can compare against millions of vectors with one fast matrix multiply. Vector databases usually do this.
</details>

<details><summary>Can you compare embeddings from two different models?</summary>

No. They have different lengths (shape error), and even with the same length, each model's numbers mean different things. Always embed the documents and the question with the **same** model.
</details>

<details><summary>How does semantic search work, step by step?</summary>

1. Embed every document (once) and store the vectors.
2. Embed the question with the same model.
3. Compute similarity (cosine / dot on normalised vectors) with every document.
4. Return the top-scoring ones. (RAG then passes them to an LLM to answer.)
</details>

<details><summary>What is broadcasting in NumPy?</summary>

NumPy stretches a smaller array (or a single number) to match a bigger one, e.g. `[1,2,3] * 2` → `[2,4,6]`. If the shapes can't be matched (e.g. (4,) and (3,)), you get a "could not be broadcast" error.
</details>

---

## P2 — Parameters playground

### My quiz — ✅ 4/4

<details><summary>1. Temperature for extracting name/email/phone into JSON?</summary>

**0.** The model always picks its most likely token, so the output is consistent and there are no random extra words to break the JSON. Note: consistent ≠ correct. If the top guess is wrong, it's wrong every time.
</details>

<details><summary>2. num_predict=50 and the answer looks complete. How do you know for sure?</summary>

Check `done_reason`: `"stop"` = finished on its own, `"length"` = hit the limit and was cut off (even if it looks complete).
</details>

<details><summary>3. A user reports a strange answer (temperature 0.8). What do you need to reproduce it?</summary>

The **seed**, the settings (temperature, top_p, …), the **model name/version**, and the **whole message history** (not just the last prompt, because the model is stateless).
</details>

<details><summary>4. Input tokens keep growing in a long chat even though the questions are short. Why, and one fix?</summary>

The whole history is resent every turn, so you pay for it again each time. Fix: sliding window (or summarise old messages).
</details>

### Interview questions

<details><summary>What is temperature? What do 0, 1 and 2 do?</summary>

Scores are divided by the temperature before being turned into chances.
- **0**: no randomness, always the top token (greedy).
- **1**: the model's natural chances, unchanged.
- **Below 1**: sharper (the top token wins more). **Above 1**: flatter (unlikely tokens get more chance).
</details>

<details><summary>Temperature vs top_p — what's the difference? Which would you tune?</summary>

- **Temperature** reshapes the chances (makes the gaps bigger or smaller).
- **top_p** removes tokens: it keeps the top ones until their chances add up to p.

Usually tune **one** (normally temperature) and leave the other at its default.
</details>

<details><summary>What's the difference between top_k and top_p?</summary>

- **top_k** keeps a fixed number of tokens (e.g. the top 40).
- **top_p** keeps as many as needed to reach probability p, so it adapts: few tokens when the model is sure, many when it's unsure.
</details>

<details><summary>What is greedy decoding vs sampling?</summary>

- **Greedy**: always pick the single most likely token (temperature 0). Repeatable, but can be dull or repetitive.
- **Sampling**: pick randomly according to the chances. More varied and creative.
</details>

<details><summary>Which temperature for: JSON extraction / support bot / brainstorming?</summary>

- Extraction, classification, tool calls, code: **0–0.2**
- Chatbot / customer support: **~0.3–0.7**
- Brainstorming / creative writing: **~0.8–1.2**
</details>

<details><summary>Does temperature 0 prevent hallucinations?</summary>

No. It only makes the answer **consistent**. If the model's most likely answer is wrong, you get the same wrong answer every time. Fix hallucinations with better context (RAG), better prompts, or validation.
</details>

<details><summary>Is temperature 0 always 100% deterministic?</summary>

Usually, but not guaranteed. Different hardware, batching on the server, or model updates can cause small differences. For tests, pin the model version and also set a seed where supported.
</details>

<details><summary>What is a seed and when would you use one?</summary>

The starting point of the random number generator. The same seed + same model + same settings + same input gives the same "random" output. Use it for tests/evals (so only your change affects results), debugging, and repeatable demos.
</details>

<details><summary>What is a token? Why does it matter?</summary>

A piece of text: a word, part of a word, or punctuation (~¾ of an English word on average). Context limits, speed, and **cost** are all measured in tokens, not words.
</details>

<details><summary>How do LLM APIs charge? Why is output more expensive?</summary>

Per token, with separate prices for **input** and **output**. Output is pricier because it's generated one token at a time (a full model step per token), while input is read all at once. Reasoning models' hidden "thinking" is billed as output too.
</details>

<details><summary>How would you estimate the monthly cost of a chatbot?</summary>

(avg input tokens × input price + avg output tokens × output price) × messages per user per day × users × 30. Remember that input includes the resent history and system prompt, so it grows during a conversation.
</details>

<details><summary>How do you reduce LLM cost?</summary>

Trim or summarise history, shorter system prompts, cap output with max tokens, prompt caching (repeated prefixes are cheaper), use a smaller/cheaper model for easy tasks, and cache answers to repeated questions.
</details>

<details><summary>What do max tokens (num_predict) and stop sequences do?</summary>

- **Max tokens** limits output length. If it's hit, the answer is cut off (`done_reason`/`finish_reason` = "length").
- **Stop sequences** end the output as soon as the model is about to write a given text (e.g. `"\n"` for one line).
</details>

<details><summary>Your JSON output is sometimes broken. What could be wrong?</summary>

It may be **cut off** by max tokens (check the finish reason and raise the limit), temperature may be too high (set 0), or the model just isn't following the format. Use structured output / JSON mode, validate with Pydantic, and retry on failure (→ P3).
</details>

<details><summary>Why did an 8-word prompt use 39 input tokens?</summary>

The chat template adds hidden text: role markers (like `<|im_start|>user`) and, for some models, a default system prompt. All of it counts as input tokens.
</details>
