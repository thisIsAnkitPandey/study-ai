# 1. PYTHON REFRESH — the few Python tools we'll use all the time in AI code.
#
# Run:  ../.venv/bin/python 1_python_refresh.py

sentences = ["I love tea", "Coffee is great", "I enjoy green tea", "Tea and coffee are drinks"]

# A FUNCTION: a named, reusable piece of code.
def count_words(text):
    return len(text.split())          # split() breaks text into a list of words

# A LIST COMPREHENSION: build a new list from an old one in one line.
#   Read it as: "count_words(s) for every s in sentences"
word_counts = [count_words(s) for s in sentences]
print("word counts:", word_counts)

# The same thing with a filter: keep only sentences that mention tea.
tea_sentences = [s for s in sentences if "tea" in s]
print("about tea  :", tea_sentences)

# A DICTIONARY: look up a value by a key (like the "options" we sent to Ollama).
lengths = {s: count_words(s) for s in sentences}
print("dictionary :", lengths)
print("lookup     :", lengths["I love tea"])

# 👉 TRY: add a 4th sentence to the list, e.g. "Tea and coffee are drinks".
#    Which lines of output change?
