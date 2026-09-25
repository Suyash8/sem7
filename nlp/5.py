from collections import Counter
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
import pandas as pd
import numpy as np

# Chosen paragraph
paragraph = (
    "Natural language processing enables computers to understand human language. "
    "Machine learning models analyze text data and extract meaningful insights. "
    "These intelligent models process language and build smart conversational systems."
)

print("Paragraph:")
print(paragraph)

# a. Sentence Tokenization
sentences = sent_tokenize(paragraph)
print("\na. Sentence Tokenization:")
for i, s in enumerate(sentences, 1):
    print(f"Sentence {i}: {s}")

# b. Word Tokenization
tokenized_sentences = [word_tokenize(s) for s in sentences]
print("\nb. Word Tokenization:")
for i, tokens in enumerate(tokenized_sentences, 1):
    print(f"Sentence {i}: {tokens}")

# c. Stop Word Removal
stop_words = set(stopwords.words("english"))
cleaned_sentences = [
    [w.lower() for w in tokens if w.isalnum() and w.lower() not in stop_words]
    for tokens in tokenized_sentences
]
print("\nc. Stop Word Removal:")
for i, words in enumerate(cleaned_sentences, 1):
    print(f"Sentence {i}: {words}")

# d. Vocabulary Creation
all_words = [w for s in cleaned_sentences for w in s]
vocabulary = sorted(list(set(all_words)))
print(f"\nd. Vocabulary Creation:\nVocabulary ({len(vocabulary)} words): {vocabulary}")

# e. Counting number of words present in the sentences that matches the vocabulary
print("\ne. Counting Matching Words in Sentences:")
for i, words in enumerate(cleaned_sentences, 1):
    print(f"Sentence {i} (Total {len(words)}): {dict(Counter(words))}")

# f. Create Document Vector
doc_counts = Counter(all_words)
doc_vector = [doc_counts[w] for w in vocabulary]
print(f"\nf. Document Vector:\nVector: {doc_vector}\nWord mapping: {dict(zip(vocabulary, doc_vector))}")

# g. Create Matrix of each sentence
sentence_matrix = [[Counter(s)[w] for w in vocabulary] for s in cleaned_sentences]
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)
df = pd.DataFrame(sentence_matrix, index=[f"Sentence {i}" for i in range(1, len(sentences) + 1)], columns=vocabulary)

print(f"\ng. Sentence Matrix:\n2D Array:\n{np.array(sentence_matrix)}\n\nDocument-Term Matrix:\n{df}")
