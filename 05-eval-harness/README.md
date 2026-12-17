# 05 — Eval Harness

A tiny, reusable eval harness: run an AI system on test cases, score it, and measure speed and tokens. Here it tests the structured extractor from `04-extractor` (local `qwen2.5:3b` via Ollama).

## Run

```bash
ollama pull qwen2.5:3b
pip install ollama pydantic
python 1_one_case.py    # then 2_, 3_, 4_, 5_
```

| File | What it does |
|---|---|
| `test_cases.py` | 10 messy order emails + the expected answer for each (this defines "correct") |
| `extractor.py` | the system under test: schema-based extraction + phone cleanup in code |
| `1_one_case.py` | one case, compared field by field (✅/❌) |
| `2_all_cases.py` | all cases → one score, with the wrong fields listed |
| `3_speed_and_tokens.py` | + average latency and input/output tokens |
| `4_compare_prompts.py` | prompt A vs prompt B on the same cases |
| `5_final_prompt.py` | my final prompt after 4 rounds of the eval loop |

## Results

```
1/10   basic prompt
5/10   + phone & quantity rules
8/10   + product rule, phone cleaned in code   (one regression: a name broke)
10/10  + name rule
~3 s per message · ~76 tokens in, ~65 out
```

## What I learned

- Testing one example by eye hid a 1/10 extractor. An eval turns "looks right" into a number you can compare.
- Read the failures, not just the score: group them by field and fix the most common first.
- Fixing one thing can break another (a **regression**), so rerun the whole set after every change.
- Exact, rule-based fixes (cleaning phone digits) belong in **code**: 100% reliable, and they help every prompt.
- Test cases can be debatable ("Anita" vs "Anita Das"); sometimes the test needs fixing, not the model.
- 10/10 on 10 tuned cases risks **overfitting**: keep new, unseen cases for testing.
- Latency varies between runs (cold starts, machine load); token counts don't.
