# 4. MATRIX @ MATRIX — score MANY questions against MANY sentences in one step.
#    Folder 03: (sentences, 768) @ (768,) -> one score per sentence, for ONE question.
#    Now:      (questions, 768) @ (768, sentences) -> a whole TABLE of scores.
#
# Run:  ../.venv/bin/python 4_matrix_times_matrix.py      (needs Ollama + nomic-embed-text)

import numpy as np
import ollama

questions = ["how do I make tea?", "which car is fastest?", "is it going to rain?","best temperature for green tea?"]
sentences = [
    "Boil water and add tea leaves.",
    "Sports cars can go over 300 km/h.",
    "The forecast says clouds and showers.",
    "Green tea needs water at 80 degrees.",
]

def embed(texts):
    # Ollama returns one 768-number vector per text (already length 1, so dot = cosine)
    return np.array(ollama.embed(model="nomic-embed-text", input=texts).embeddings)

Q = embed(questions)    # shape (3, 768): one ROW per question
S = embed(sentences)    # shape (4, 768): one ROW per sentence
print("Q:", Q.shape, " S:", S.shape)

# .T = "transpose": flip rows and columns, so S becomes (768, 4).
# Shape rule: (3, 768) @ (768, 4) -> (3, 4). The inner numbers (768) must match and disappear.
scores = Q @ S.T
print("scores:", scores.shape, "\n")

# Each cell [i, j] = how close question i is to sentence j
for i, q in enumerate(questions):
    best = scores[i].argmax()           # argmax = the POSITION of the biggest number in the row
    print(f"{q:25} -> {sentences[best]}   (row: {np.round(scores[i], 2)})")

# 👉 TRY: add a 4th question "best temperature for green tea?". What is the new shape of scores?
