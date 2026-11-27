"""
Assignment 04:
Analyze the following paragraph and perform the following operations:
"Nepal was hit by a devastating flood. Over 1000 person are assumed dead.
Different countries are providing medical support."
1) Sentence Tokenization
2) Word Tokenization
3) Stop Word Removal
4) Calculate the Sentiment Score
"""

import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download(['punkt', 'punkt_tab', 'stopwords', 'vader_lexicon'], quiet=True)

paragraph = (
    "Nepal was hit by a devastating flood. "
    "Over 1000 person are assumed dead. "
    "Different countries are providing medical support."
)

print("Original Paragraph:\n", paragraph)

sentences = sent_tokenize(paragraph)
print("\n1. Sentence Tokenization:\n", sentences)

words = word_tokenize(paragraph)
print("\n2. Word Tokenization:\n", words)

stop_words = set(stopwords.words('english'))
filtered_words = [w for w in words if w.lower() not in stop_words and w.isalnum()]
print("\n3. Stop Word Removal:\n", filtered_words)

sia = SentimentIntensityAnalyzer()
score = sia.polarity_scores(paragraph)
print("\n4. Sentiment Score:\n", f"Scores: {score}")

if score['compound'] >= 0.05:
    sentiment = "Positive"
elif score['compound'] <= -0.05:
    sentiment = "Negative"
else:
    sentiment = "Neutral"
print(f"Overall Sentiment: {sentiment} (Compound: {score['compound']})")
