"""
Lab Assignment 3:
Paragraph sentiment analysis - Positive, Negative, or Neutral.
- Accept a paragraph from the user and perform sentence tokenization.
- For each sentence, perform sentiment analysis with inverse and catalyst lookback.
- Calculate an overall average score for the entire paragraph.
- Classify the paragraph as Positive, Negative, or Neutral.
"""

import re

# Word categories for sentiment analysis
positive_words = {"good", "great", "excellent", "happy", "love", "best", "nice", "awesome", "easy", "worth"}
negative_words = {"bad", "worst", "poor", "hate", "terrible", "horrible", "difficult", "broken", "waste", "useless"}
inverse_words = {"not", "no", "never", "dont", "can't", "cant", "isnt", "wont", "neither", "nor"}
catalyst_words = {"very", "too", "extremely", "really", "so", "highly", "quite", "super"}
stop_words = {"a", "an", "the", "is", "am", "are", "was", "were", "and", "or", "to", "in", "on", "for", "with", "it"}

paragraph = input("Enter a paragraph:\n")
sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

print("\n--- SENTENCE ANALYSIS ---")
total_pos = total_neg = 0

for i, sentence in enumerate(sentences, start=1):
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

    total_pos += pos
    total_neg += neg
    res = "Positive" if pos > neg else ("Negative" if neg > pos else "Neutral")
    print(f"Sentence {i}: {res} (Pos={pos}, Neg={neg}) -> \"{sentence}\"")

# Paragraph overall classification
avg_score = (total_pos - total_neg) / len(sentences) if sentences else 0
para_res = "Positive" if avg_score > 0 else ("Negative" if avg_score < 0 else "Neutral")

print("\n--- PARAGRAPH SUMMARY ---")
print(f"Total Sentences : {len(sentences)}")
print(f"Total Counts    : Positive={total_pos}, Negative={total_neg}")
print(f"Average Score   : {avg_score:.2f}")
print(f"Classification  : {para_res}")
