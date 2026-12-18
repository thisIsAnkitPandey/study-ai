# Learning Journal

> **Current position:** Week 2 · 01 chatbot ✅ · 02 parameters ✅ · 03 NumPy ✅ · 04 extractor ✅ · 05 eval harness ✅ · 06 Pandas + Matplotlib ✅ · 07 linear algebra ✅ 3/3. **Week 2 done.** Folders are numbered in the order I do them. Revision file: `REVISION.md`. Focus: AI only (no DSA).
> **Pending:** 07 not committed yet · 06 file 2 TRY ("final" rows) not written (optional).
> **Next:** Week 3 — P4 prompt lab (folder 08) · P5 cloud API · A2 calculus. Tiny files, one idea each. From Week 3, every project gets the "Design it" step.
> **Setup:** Python 3.12 venv at `.venv/` (all projects in Python). Log hours per session to compare with the ~3 h/day plan.
> **Last updated:** 2026-12-18

---

## How to use this journal
- One short entry per session (newest at the bottom).
- Each entry: **what I built · what I learned · problems I hit · questions I can now answer · next step**.
- Update the "Current position" box at the top every time.

---

## 2026-12-16 — Week 1, Day 1: P1 CLI chatbot

**Built:** `01-chatbot/chat.py` — streaming chatbot with memory; added `/clear`, `/tokens`, `/quit`, comedian personality, sliding window (system + last N).

**Learned:**
- The model is stateless; memory = the `messages` list resent every turn.
- Tokens read grow every turn (39 → 76 → 97 in 3 turns).
- Removing the assistant replies made the model act like the chat just started — it needs the full user/assistant back-and-forth, not just the facts.
- Sliding window caps cost but forgets old facts (fix later: summarisation P20, long-term memory AG5).

**Problems hit:**
- `/clear` reset to the wrong personality (prompt written in two places) → fixed with a `SYSTEM_PROMPT` constant.
- Spotted a bug in the tutor's code: `[messages[0]] + messages[-6:]` duplicates the system message when the chat is short → `messages[1:][-6:]`. Lesson: test edge cases.

**Questions I can now answer (quiz 5/5, done later the same day):** where memory lives (my `messages` list, since the model is stateless) · why tokens grow (history resent → cost, context limit, slower) · sliding-window trade-off (cheaper but forgets; better: summarise old messages) · system message (sets role; keep it when trimming) · streaming (feels faster, total time is the same). Full answers in `REVISION.md`.

**Next:** P2 parameters playground.

## 2026-12-16 — Week 1, Day 1 (cont.): P2 parameters playground

**Built:** `02-parameters/` — six tiny scripts, one setting each: `1_temperature`, `2_seed`, `3_top_p`, `4_num_predict`, `5_stop`, `6_tokens`. (Started as one big file; split up because one file with 5 experiments felt overwhelming. Tiny files work much better for me.)

**Learned:**
- The word-picking loop: scores → temperature → top_k/top_p filter → random number from the seed picks a word → repeat until end token / stop / num_predict.
- Temperature 1 = the model's natural odds; below 1 sharper, above 1 flatter. It only matters when the model is unsure. "Canberra" survived temperature 4 because default top_k=40 / top_p=0.9 had already removed every other word; with the filters off, temperature 4 = multilingual nonsense.
- top_k keeps a fixed number of words; top_p keeps as many as needed to reach p (adapts to how sure the model is).
- Seed = which page of the "random number book" you read; the same seed and settings give the same answer, even across runs. A different temperature with the same seed can give a different word (same number, different ruler).
- num_predict counts tokens, not words (40 tokens = 34 words). An answer at num_predict=40 looked finished, but done_reason said "length", so trust done_reason, not your eyes.
- Cloud APIs bill input and output tokens separately (output pricier). An 8-word prompt = 39 input tokens because of hidden role markers + Qwen's default system prompt.

**Problems hit:** none in the code. The hard part was understanding seed; it clicked with the "book of random numbers + ruler" picture.

**Questions I can now answer (quiz 4/4):**
1. Temperature for JSON extraction? → 0, so the output is consistent (but consistent ≠ correct).
2. How do you know an answer really finished? → `done_reason == "stop"`; `"length"` = cut off.
3. How do you reproduce a strange answer? → save the seed, settings, model and the whole message history.
4. Why do input tokens grow in a long chat? → the whole history is resent every turn; fix with a sliding window.

**Next:** A1 Python + NumPy (cosine similarity).

## 2026-12-16 — Week 1, Day 1 (cont.): A1 Python + NumPy → semantic search

**Built:** `03-numpy-search/` — six tiny scripts: Python refresh → NumPy arrays → dot product (drinks as [sweet, bitter, hot]) → cosine similarity → real sentence embeddings with `nomic-embed-text` → matrix multiply with `@`.

**Learned:**
- `"tea" in s` is case-sensitive, so text matching is fragile; embeddings match by meaning ("hot drink" found the tea sentences with no shared words).
- Arrays need matching shapes; broadcasting stretches a single number. Shape errors are the most common AI-code bug.
- The dot product rewards big numbers (an extra-sweet milkshake "beat" coffee); cosine only compares direction (tea vs strong_tea = 1.0, opposite = -1.0).
- Real embedding scores are relative (an unrelated sentence still scored 0.40): rank them, the highest wins.
- `(N, 768) @ (768,)` → N scores in one step; normalised vectors make dot = cosine; Ollama embeddings already have length 1.

**Problems hit:** none. My own TRY with "Tea and coffee are drinks" exposed the case-sensitivity issue.

**Questions I can now answer (quiz 3/3):** why cosine over dot · how to read similarity scores · the shapes of matrix @ question and why `@` beats a loop. Full Q&A + interview questions in `REVISION.md`.

**Next:** setup tasks, then Week 2 (P3, EH, Pandas/Matplotlib).

## 2026-12-17 — Week 2, Day 2: GitHub setup + P3 structured extractor

**Setup:** personal GitHub repo `study-ai`, pushed over a separate SSH key (`github-personal`) so the work login is never used. Folder renamed to `~/Desktop/11304`.

**Built:** `04-extractor/` — five tiny scripts: ask for JSON → `format="json"` → Pydantic schema → `@field_validator` → retry with the error.

**Learned:**
- The model wrapped the JSON in chatty text and ```` ``` ```` fences, so `json.loads` failed at char 0. A system message / "ONLY JSON" helped (3/3), but a prompt is a request, not a guarantee.
- `format="json"` = valid syntax but invented keys (`deadline`); `format=schema` = exact keys + types, via constrained decoding (a filter in the P2 sampling loop).
- Pydantic = Python's zod. `class Order(BaseModel)` means "inherits from", not "takes an input". Type hints are enforced by Pydantic.
- Schema = shape; validation = business rules ("98765 43210" is a valid string but not 10 digits).
- Required fields make the model invent values ("not specified"); `str | None = None` lets it return null.
- Retry works because we resend the bad reply + error (stateless model). Python bits: f-strings, decorators.

**Problems hit:** none. My exercise: added `print(messages)` before each call, which shows the list growing from 1 to 3 messages on the retry.

**Questions I can now answer (quiz 4/4):** why prompts aren't enough · schema vs validator · required fields and hallucination · how retry feedback works. Full Q&A + interview questions in `REVISION.md`.

**Next:** EH eval harness.

## 2026-12-17 — Week 2, Day 2 (cont.): job posts, AWS in the plan, 05 eval harness

**Also done:** saved 10 job posts plus AI-lab roles (Anthropic, xAI, OpenAI) in `job-posts.md`. The biggest gap was AWS, so I added P36 (AWS basics + Bedrock) and P37 (deploy on AWS) to the plan. Renamed project folders to `01-…05-` in the order I did them.

**Built:** `05-eval-harness/` — test cases (10 messy emails + expected answers), the extractor as a function, and 5 tiny files: one case → all cases → speed & tokens → compare prompts → my final prompt.

**Learned:**
- The extractor that "looked fine" scored **1/10**. Phone failed 8/10 (spaces, dashes, +91, leading 0).
- The eval loop: score → read the failures → fix the most common → rerun. 1/10 → 5/10 (rules) → 8/10 (product rule + phone cleaned in code) → 10/10 (name rule).
- A product rule broke a name in another case: a **regression**. Rerun everything after every change.
- Exact rules belong in code: cleaning digits fixed phones for every prompt (basic prompt 1/10 → 6/10).
- Test cases can be debatable ("Anita" vs "Anita Das"). 10/10 on tuned cases risks overfitting, so keep unseen cases.
- Latency varies (2.74 s vs 3.37 s for the same run); token counts don't.

**Questions I can now answer (quiz 4/4):** why one example isn't enough · regressions · code vs prompt fixes · overfitting. Full Q&A + interview questions in `REVISION.md`.

**Next:** A1 Pandas + Matplotlib.

## 2026-12-17 — Week 2, Day 2 (cont.): plan decision + 06 Pandas & Matplotlib

**Decided:** stay **AI only**. No separate DSA track. System design now lives inside every project through a new "Design it" step (from Week 3), and AWS basics (P36) moved from Week 20 to Week 8 so the PDF-chat app (P17) goes live in Month 2.

**Built:** `06-pandas-plots/`: ran my extractor with 3 prompts × 10 cases into `results.csv`, then 5 tiny files: load & look → filter → group → bar chart → histogram.

**Learned:**
- NumPy = numbers and math (embeddings) · Pandas = named tables (results, logs) · Matplotlib = charts.
- Filter with a True/False mask, no loop. Mean of True/False = accuracy; `max` on it just says "any correct?", so pick the calculation per column.
- Final prompt: 100% vs 50% for basic, but 2.3× the input tokens at the same speed. Output tokens (~65) set the time, so a longer prompt costs money, not time.
- An average hides slow runs; the histogram showed one 5.15 s run (cold start). Real systems use p95.
- I don't memorise syntax; I know which tool to reach for.

**Problems hit:** none. TRYs done: `tail()`, `.max()`, seconds bar chart, bins 3/30. File 2's TRY skipped.

**Questions I can now answer (quiz 3/3):** accuracy vs token cost trade-off · why the average hides latency · NumPy vs Pandas. Full Q&A + interview questions in `REVISION.md`.

**Next:** A2 linear algebra (folder 07).

## 2026-12-18 — Week 2: 06 revision + 07 linear algebra with pictures

**Revised 06:** what `results.csv` actually is (one row = one prompt × one email = one model run; 3 × 10 = 30 rows), how a histogram counts values into bins, how the bar chart goes from 30 rows → 3 numbers → 3 bars, why the mean of True/False is the accuracy, `accuracy[[...]]` for order, `.index` vs `.values`.

**Built:** `07-linear-algebra/`, 5 tiny files: vectors as arrows → add & scale → a matrix moves a square → matrix @ matrix (table of scores) → a 2D map of real embeddings (PCA).

**Learned:**
- Cosine = direction only: iced tea `[2,0]` and milkshake `[5,0]` score 1. The name doesn't matter, only the numbers.
- `v × -1` points the opposite way (cosine -1).
- A matrix is a machine that moves points; each row is a dot-product formula. `[[1,1],[0,1]]` shears the square (top slides right).
- Points can be columns or rows; AI code usually uses one row per item, hence `.T`.
- `(4, 768) @ (768, 4) → (4, 4)`: I predicted the shape before running it.
- The embeddings map put fruits, animals and vehicles in their own groups, and lemon/wolf/truck joined the right ones. Search = nearest points.

**Problems hit:** file 3 confused me at first (a whole square at once); one point worked by hand made it click. I also asked why x and y are separate rows: each column is one point.

**Questions I can now answer (quiz 3/3):** cosine vs dot product · applying a matrix to a point · shapes for many questions × many chunks. Full Q&A + interview questions in `REVISION.md`.

**Next:** Week 3: P4 prompt lab (folder 08).
