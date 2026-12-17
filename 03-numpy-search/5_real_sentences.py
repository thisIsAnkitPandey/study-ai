# 5. REAL SENTENCES — let an AI model turn sentences into vectors (embeddings),
#    then use OUR cosine similarity to find which ones mean the same thing.
#
# Run:  ../.venv/bin/python 5_real_sentences.py

import numpy as np
import ollama

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

sentences = [
    "I love drinking tea in the morning",
    "Green tea is my favourite drink",
    "The football match was exciting",
    "My car needs new tyres",
]
question = "what do i love?"

# Ask the embedding model for one vector per sentence.
response = ollama.embed(model="nomic-embed-text", input=sentences + [question])
vectors = [np.array(v) for v in response.embeddings]
print("each sentence became", len(vectors[0]), "numbers\n")

question_vector = vectors[-1]      # the last one is the question
for sentence, vector in zip(sentences, vectors):
    score = cosine_similarity(question_vector, vector)
    print(f"{score:.3f}  {sentence}")

# 👉 TRY: change `question` to "Who won the game?". Which sentence wins now?
#    (This is the core idea behind RAG: find the text closest to the question.)
