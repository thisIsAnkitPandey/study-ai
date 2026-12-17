# 06 — Pandas + Matplotlib

Analyse my own eval results (from `05-eval-harness`) with Pandas, and turn them into charts with Matplotlib. Five tiny files, one idea each.

## Run

```bash
pip install pandas matplotlib ollama pydantic
python 0_make_results.py   # runs 3 prompts × 10 cases → results.csv (needs Ollama + qwen2.5:3b)
python 1_load_and_look.py  # then 2_, 3_, 4_, 5_
```

| File | What it does |
|---|---|
| `0_make_results.py` | runs the extractor with 3 prompts on all 10 cases, saves `results.csv` (30 rows) |
| `1_load_and_look.py` | `read_csv`, `head`/`tail`, `shape`, one column, `describe` |
| `2_filter.py` | keep rows with a True/False mask: wrong answers, `&` for two conditions |
| `3_group.py` | `groupby("prompt").mean()`: one summary line per prompt |
| `4_bar_chart.py` | bar chart of accuracy per prompt → `accuracy.png` |
| `5_histogram.py` | histogram of response times + average line → `times.png` |

## Results

```
        accuracy  seconds  tokens_in  tokens_out
basic      50%      3.6       76.5        64.8
rules      60%      3.7      125.5        66.4
final     100%      3.7      176.5        63.8
```

## What I learned

- **NumPy = numbers and math** (embeddings, `@`, cosine). **Pandas = named tables** (filter, group, analyse results). **Matplotlib = charts.**
- Filtering uses a True/False mask instead of a loop: `table[table["correct"] == False]`.
- The mean of True/False is the accuracy (True = 1, False = 0). `max` on it means "was any case correct?", so the right calculation depends on the column.
- The best prompt uses 2.3× more input tokens but runs at the same speed: time is spent writing **output** tokens one by one, and output stayed ~65 tokens. A longer prompt costs more money, not more time.
- An average hides the slow runs; a histogram shows them (most runs were 3.3–3.8 s, one took 5.15 s). Real systems track **p95** latency, not just the average.
- Syntax can be looked up; what matters is knowing which tool fits the job.
