"""
Lab Assignment 2:
Sentiment analysis of a sentence - Positive, Negative, or Neutral.
- Accept 5 sentences from the user.
- Scan for positive or negative words. Once found, inspect inverse words
  (e.g., not, no) and catalyst words (e.g., very, really) in the last
  and/or second-last word position.
- Inverse words flip the polarity; catalyst words intensify the score.
- Classify each sentence based on word scores.
"""

import re

# Word categories for sentiment analysis
positive_words = {"good", "great", "excellent", "happy", "love", "best", "nice", "awesome", "easy", "worth"}
negative_words = {"bad", "worst", "poor", "hate", "terrible", "horrible", "difficult", "broken", "waste", "useless"}
inverse_words = {"not", "no", "never", "dont", "can't", "cant", "isnt", "wont", "neither", "nor"}
catalyst_words = {"very", "too", "extremely", "really", "so", "highly", "quite", "super"}

stop_words = {
    "a", "an", "the", "is", "am", "are", "was", "were", "be",
    "and", "or", "in", "on", "at", "to", "for", "with", "by",
    "you", "your", "we", "they", "it", "this", "that", "have", "had",
}

print("Sentiment Analyzer - Enter 5 sentences:\n")

for i in range(1, 6):
    sentence = input(f"Sentence {i}: ")

    # Tokenization and stop word removal
    tokens = re.findall(r"[a-z']+", sentence.lower())
    filtered_words = [w for w in tokens if w not in stop_words]

    # Count sentiment with inverse and catalyst lookback
    pos = neg = 0
    for j, word in enumerate(filtered_words):
        # Look at last and second last word before current word
        window = filtered_words[max(0, j - 2):j]
        has_inverse = any(w in inverse_words for w in window)
        has_catalyst = any(w in catalyst_words for w in window)

        if word in positive_words:
            if has_inverse:
                neg += 1
            elif has_catalyst:
                pos += 2
            else:
                pos += 1
        elif word in negative_words:
            if has_inverse:
                pos += 1
            elif has_catalyst:
                neg += 2
            else:
                neg += 1

    # Classification rule
    if pos > neg:
        result = "Positive"
    elif neg > pos:
        result = "Negative"
    else:
        result = "Neutral"

    print(f"Processed Words : {filtered_words}")
    print(f"Counts          : Positive={pos}, Negative={neg}")
    print(f"Classification  : {result}\n")
