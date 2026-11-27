"""
Assignment 01:
Write a Python program to accept 5 sentences from the user to check whether
they are spam or not spam.
"""

import re

spam_weights = {
    "lottery": "High", "won": "High", "hurray": "High", "hurrah": "High",
    "grab": "High", "prize": "High", "claim": "Medium", "urgent": "Medium",
    "verify": "Medium", "alert": "Medium", "offer": "Low", "link": "Low",
    "click": "Low", "congratulations": "Low", "deal": "Low",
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
print("RESULTS:")

for idx, s in enumerate(sentences, start=1):
    tokens = re.findall(r"[a-zA-Z]+", s.lower())
    clean_words = [t for t in tokens if t not in stop_words]

    counts = {"High": 0, "Medium": 0, "Low": 0}
    for word in clean_words:
        category = spam_weights.get(word)
        if category:
            counts[category] += 1

    if counts["High"] >= 2 and counts["Medium"] >= 1:
        verdict = "SPAM"
    else:
        verdict = "NOT A SPAM"
    print(f"Sentence {idx}: {verdict} (High={counts['High']}, Medium={counts['Medium']}, Low={counts['Low']})")
