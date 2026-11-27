"""
Assignment 05:
Choose a paragraph of your choice and perform the following operations:
(a) Sentence Tokenize
(b) Word tokenize
(c) Stop word removal
(d) Vocabulary creation
(e) Counting no. of words present in the sentence that matches the vocabulary
(f) Create document vector
(g) Create matrix of each sentence
"""

from collections import Counter
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
import pandas as pd
import numpy as np

paragraph = (
    "Quantitative developers build financial software. "
    "They analyze market data and execute trades. "
    "Fast systems help traders make decisions."
)
print("PARAGRAPH:\n", paragraph)

sentences = sent_tokenize(paragraph)
print("\nA. SENTENCE TOKENIZATION")
for i, sentence in enumerate(sentences, 1):
    print(f"{i}. {sentence}")

tokenized = [word_tokenize(s) for s in sentences]
print("\nB. WORD TOKENIZATION")
for i, words in enumerate(tokenized, 1):
    print(f"{i}. {words}")

stop_words = set(stopwords.words("english"))
cleaned = [
    [w.lower() for w in words if w.isalnum() and w.lower() not in stop_words]
    for words in tokenized
]
print("\nC. STOP WORD REMOVAL")
for i, words in enumerate(cleaned, 1):
    print(f"{i}. {words}")

all_words = [w for sentence in cleaned for w in sentence]
vocabulary = sorted(set(all_words))
print(f"\nD. VOCABULARY ({len(vocabulary)} WORDS)")
print(vocabulary)

print("\nE. WORD COUNTS")
for i, words in enumerate(cleaned, 1):
    print(f"Sentence {i}: {dict(Counter(words))}")

doc_counts = Counter(all_words)
doc_vector = [doc_counts[word] for word in vocabulary]
print("\nF. DOCUMENT VECTOR")
print("Vector :", doc_vector)
print("Mapping:", dict(zip(vocabulary, doc_vector)))

matrix = [
    [Counter(sentence)[word] for word in vocabulary]
    for sentence in cleaned
]
df = pd.DataFrame(
    matrix,
    index=[f"Sentence {i}" for i in range(1, len(sentences) + 1)],
    columns=vocabulary,
)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

print("\nG. SENTENCE MATRIX")
print("2D Array:")
print(np.array(matrix))
print("\nDocument-Term Matrix:")
print(df)
