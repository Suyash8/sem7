"""
Lab Assignment 1:
Write a Python program to accept 5 sentences from the user to check whether
they are spam or not spam.
- Perform lowercase, tokenization, and stop word removal.
- Create a dictionary of words classified with weightages: Low, Medium, and High spam.
- Define rule: if (no. of High >= 2 and no. of Medium >= 1) then "Spam" else "Not a spam".
"""

import re

spam_weights = {
    "lottery": "High", "hurrah": "High", "hurray": "High",
    "grab": "High", "won": "High", "prize": "High",
    "claim": "Medium", "urgent": "Medium",
    "verify": "Medium", "alert": "Medium",
    "offer": "Low", "link": "Low", "click": "Low",
    "congratulations": "Low", "deal": "Low",
}

stop_words = {
    "i", "we", "you", "your", "he", "she", "they", "it", "this", "that",
    "is", "am", "are", "was", "were", "have", "has", "had", "do", "does",
    "a", "an", "the", "and", "or", "to", "in", "on", "for", "with", "of",
}

sentences = []
print("Enter 5 sentences for spam evaluation:\n")
for i in range(1, 6):
    sentences.append(input(f"Sentence {i}: "))

print("\n--- RESULTS ---")

for idx, s in enumerate(sentences, start=1):
    # Step 1: Tokenization
    tokens = re.findall(r"[a-zA-Z]+", s.lower())

    # Step 2: Stop word removal
    clean_words = [t for t in tokens if t not in stop_words]

    # Step 3: Count spam category occurrences
    counts = {"High": 0, "Medium": 0, "Low": 0}
    for word in clean_words:
        category = spam_weights.get(word)
        if category:
            counts[category] += 1

    # Step 4: Decision rule (High >= 2 and Medium >= 1)
    if counts["High"] >= 2 and counts["Medium"] >= 1:
        verdict = "SPAM"
    else:
        verdict = "NOT A SPAM"

    print(f"Sentence {idx}: {verdict} (High={counts['High']}, Medium={counts['Medium']}, Low={counts['Low']})")
