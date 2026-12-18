# 07 — Linear Algebra (with pictures)

Vectors and matrices as pictures: arrows, moving shapes, a table of scores, and a 2D map of real embeddings. Builds on `03-numpy-search` (dot product, cosine, `@`).

## Run

```bash
pip install numpy matplotlib ollama
ollama pull nomic-embed-text            # for files 4 and 5
python 1_vectors_as_arrows.py           # then 2_, 3_, 4_, 5_
```

| File | What it shows |
|---|---|
| `1_vectors_as_arrows.py` | a vector is an arrow; similar direction = similar meaning (drinks as `[sweet, hot]`) |
| `2_add_and_scale.py` | add = tip to tail (tea + sugar = sweet tea); scale = same direction, longer/shorter; × -1 = opposite |
| `3_matrix_moves_points.py` | a matrix is a machine that moves points: stretch, shear |
| `4_matrix_times_matrix.py` | `(questions, 768) @ (768, sentences)` = a whole table of scores in one step |
| `5_embeddings_map.py` | 768 numbers squashed to 2 with PCA: fruits, animals and vehicles form their own groups |

## Results

```
scores (4, 4): every question found its matching sentence (0.71–0.79)
map: lemon → fruits, wolf → animals, truck → vehicles
```

## What I learned

- **Cosine = direction only** (iced tea `[2,0]` and milkshake `[5,0]` score 1). The dot product also grows with length. A name doesn't matter, only the numbers: iced tea is far from hot tea.
- Cosine 1 = same direction, 0 = unrelated (90°), -1 = opposite (`v × -1`).
- Adding vectors mixes meanings; averaging many sentence vectors gives one vector for a document.
- A matrix moves points: each **row** is a dot-product formula for one new coordinate. `[[2,0],[0,1]]` doubles x; `[[1,1],[0,1]]` shears. Neural network layers are matrices; training = finding the right numbers.
- Points can be stored as columns (`matrix @ points`) or rows (`points @ matrix.T`). AI code usually uses one row per item.
- Shape rule: `(a, n) @ (n, b) → (a, b)`. The inner numbers must match and disappear. `.T` flips rows and columns.
- Embeddings aren't perfect ("is it going to rain?" scored 0.51 on "water at 80 degrees"), so RAG takes the top few results, not just the best one.
- `(1000, 50000)` scores is ~400 MB; at scale, vector databases search only near the query instead of everything.
- Similar meanings land close together in embedding space. Search = find the nearest points.
