"""
Assignment 02:
Sentiment analysis of a sentence - Positive, Negative, or Neutral.
"""

import re

positive_words = {
    "good", "great", "excellent", "happy", "love", "best", "nice",
    "awesome", "easy", "worth",
}
negative_words = {
    "bad", "worst", "poor", "hate", "terrible", "horrible",
    "difficult", "broken", "waste", "useless",
}
inverse_words = {
    "not", "no", "never", "dont", "can't", "cant", "isnt",
    "wont", "neither", "nor",
}
catalyst_words = {
    "very", "too", "extremely", "really", "so", "highly", "quite", "super",
}

stop_words = {
    "a", "an", "the", "is", "am", "are", "was", "were", "be", "and", "or",
    "in", "on", "at", "to", "for", "with", "by", "you", "your", "we",
    "they", "it", "this", "that", "have", "had",
}

print("Enter 5 sentences for sentiment analysis:")
for i in range(1, 6):
    sentence = input(f"Sentence {i}: ")
    tokens = re.findall(r"[a-z']+", sentence.lower())
    filtered_words = [w for w in tokens if w not in stop_words]

    pos = neg = 0
    for j, word in enumerate(filtered_words):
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

    if pos > neg:
        result = "Positive"
    elif neg > pos:
        result = "Negative"
    else:
        result = "Neutral"

    print(f"Processed Words : {filtered_words}")
    print(f"Counts          : Positive={pos}, Negative={neg}")
    print(f"Classification  : {result}\n")
