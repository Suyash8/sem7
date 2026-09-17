"""
Assignment 4:
Analyse the following paragraph and perform the following operations:
Paragraph:
"Nepal was hit by a devastating flood. Over 1000 person are assumed dead. Different countries are providing medical support."

1) Sentence Tokenization
2) Word Tokenization
3) Stop Word Removal
4) Calculate the Sentiment Score
"""

import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer

# Download required NLTK resources
nltk.download(['punkt', 'punkt_tab', 'stopwords', 'vader_lexicon'], quiet=True)

user_input = input("Enter paragraph (press Enter for default):\n").strip()
paragraph = user_input if user_input else "Nepal was hit by a devastating flood. Over 1000 person are assumed dead. Different countries are providing medical support."

print("\nOriginal Paragraph:")
print(paragraph)

# 1. Sentence Tokenization
sentences = sent_tokenize(paragraph)
print("\n1. Sentence Tokenization:")
print(sentences)

# 2. Word Tokenization
words = word_tokenize(paragraph)
print("\n2. Word Tokenization:")
print(words)

# 3. Stop Word Removal
stop_words = set(stopwords.words('english'))
filtered_words = [w for w in words if w.lower() not in stop_words and w.isalnum()]
print("\n3. Stop Word Removal:")
print(filtered_words)

# 4. Calculate Sentiment Score
sia = SentimentIntensityAnalyzer()
score = sia.polarity_scores(paragraph)
print("\n4. Sentiment Score:")
print(f"Scores: {score}")

if score['compound'] >= 0.05:
    sentiment = "Positive"
elif score['compound'] <= -0.05:
    sentiment = "Negative"
else:
    sentiment = "Neutral"
print(f"Overall Sentiment: {sentiment} (Compound: {score['compound']})")
