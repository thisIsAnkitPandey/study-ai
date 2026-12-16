# A1 — Python + NumPy → Semantic Search from Scratch

Six tiny scripts that build up to "which sentence means the same as my question?", the core of RAG.

## Run

```bash
ollama pull nomic-embed-text
pip install numpy ollama
python 1_python_refresh.py    # then 2_, 3_, ... 6_
```

| File | What it shows |
|---|---|
| `1_python_refresh.py` | functions, list comprehensions, dictionaries |
| `2_numpy_arrays.py` | arrays do math on every number at once; shapes must match |
| `3_dot_product.py` | one number for "how much do two vectors agree?" (drinks as [sweet, bitter, hot]) |
| `4_cosine_similarity.py` | dot product divided by lengths, so only direction matters (1 = same, 0 = unrelated, -1 = opposite) |
| `5_real_sentences.py` | `nomic-embed-text` turns sentences into 768 numbers; cosine finds the closest meaning |
| `6_matrix_multiply.py` | `matrix @ vector` = a dot product with every row at once, no loop |

## What I learned

- `"tea" in s` is case-sensitive, so plain text matching is fragile. Embeddings match by **meaning**.
- Shape errors (`(4,)` vs `(3,)`) are the most common bug in AI code. Different embedding models produce different vector lengths.
- The dot product rewards big numbers; cosine similarity only compares direction.
- Real embedding scores are relative: unrelated sentences still score ~0.4. Rank them; the highest wins.
- `(1000, 768) @ (768,)` → `(1000,)` scores in one fast step.
- If vectors are normalised (length 1), the dot product = cosine. Ollama's embeddings are already normalised.
