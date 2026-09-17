"""
Product rating from user comments using a rule based sentiment algorithm.

Word categories:
    Pw -> positive word counter
    Nw -> negative word counter
    Iw -> inverse word counter   (not, don't, no ...)
    Cw -> catalyst word counter  (but, however ...)
    Sw -> stop words (ignored)

Algorithm (per sentence):
    Cw = 0, Iw = 0
    for each word in sentence:
        if word is stop word      -> skip
        if word is inverse word   -> Iw++
        if word is catalyst word  -> Cw++
        if word is positive:
            Iw == 0 and Cw == 0 -> Pw += 1
            Iw >  0 and Cw == 0 -> Nw += 1      (negation flips it)
            Iw >  0 and Cw >  0 -> Pw += 1
            Iw == 0 and Cw >  0 -> Pw += 2      (catalyst intensifies)
            reset Cw = 0, Iw = 0
        if word is negative:
            Iw == 0 and Cw == 0 -> Nw += 1
            Iw >  0 and Cw == 0 -> Pw += 1      (negation flips it)
            Iw >  0 and Cw >  0 -> Nw += 1
            Iw == 0 and Cw >  0 -> Nw += 2      (catalyst intensifies)
            reset Cw = 0, Iw = 0
"""

import re

# ---------------------------------------------------------------- dictionaries

POSITIVE_WORDS = {
    "good", "great", "excellent", "durable", "easy", "effective", "value",
    "worth", "nice", "best", "love", "happy", "cheap", "recommend", "buy",
}

NEGATIVE_WORDS = {
    "bad", "worst", "poor", "waste", "costly", "expensive", "broken",
    "defective", "hate", "useless", "difficult", "hard",
}

INVERSE_WORDS = {
    "not", "no", "never", "don't", "dont", "doesn't", "doesnt", "won't",
    "wont", "cannot", "can't", "cant", "isn't", "isnt", "aren't", "arent",
    "neither", "nor",
}

CATALYST_WORDS = {
    "but", "however", "although", "though", "yet", "very", "too", "only",
}

STOP_WORDS = {
    "a", "an", "the", "is", "am", "are", "was", "were", "be", "been", "and",
    "or", "of", "for", "to", "in", "on", "at", "it", "its", "it's", "this",
    "that", "these", "those", "i", "we", "you", "he", "she", "they", "my",
    "our", "your", "with", "as", "one", "time", "money", "cost", "use",
    "product", "s",
}

# ------------------------------------------------------------------- tokenizer


def tokenize(sentence):
    """Lowercase the sentence and pull out words (apostrophes kept)."""
    return re.findall(r"[a-z']+", sentence.lower())


# -------------------------------------------------------------------- analysis


def analyze_sentence(sentence):
    """Return (Pw, Nw) for a single sentence using the algorithm above."""
    Pw = Nw = 0
    Iw = Cw = 0

    for word in tokenize(sentence):
        if word in STOP_WORDS and word not in POSITIVE_WORDS \
                and word not in NEGATIVE_WORDS:
            continue

        if word in INVERSE_WORDS:
            Iw += 1
            continue

        if word in CATALYST_WORDS:
            Cw += 1
            continue

        if word in POSITIVE_WORDS:
            if Iw == 0 and Cw == 0:
                Pw += 1
            elif Iw > 0 and Cw == 0:
                Nw += 1
            elif Iw > 0 and Cw > 0:
                Pw += 1
            else:                      # Iw == 0 and Cw > 0
                Pw += 2
            Iw = Cw = 0

        elif word in NEGATIVE_WORDS:
            if Iw == 0 and Cw == 0:
                Nw += 1
            elif Iw > 0 and Cw == 0:
                Pw += 1
            elif Iw > 0 and Cw > 0:
                Nw += 1
            else:                      # Iw == 0 and Cw > 0
                Nw += 2
            Iw = Cw = 0

    return Pw, Nw


def sentence_polarity(Pw, Nw):
    if Pw > Nw:
        return "Positive"
    if Nw > Pw:
        return "Negative"
    return "Neutral"


def rate_product(comments):
    """Analyze all comments and return the full report."""
    total_Pw = total_Nw = 0
    details = []

    for comment in comments:
        Pw, Nw = analyze_sentence(comment)
        total_Pw += Pw
        total_Nw += Nw
        details.append((comment, Pw, Nw, sentence_polarity(Pw, Nw)))

    total = total_Pw + total_Nw
    score = total_Pw / total if total else 0.0     # 0.0 .. 1.0
    rating = round(score * 5, 2)                   # out of 5 stars

    if rating >= 4:
        verdict = "Positive review - product is recommended"
    elif rating >= 2.5:
        verdict = "Mixed review - product is average"
    else:
        verdict = "Negative review - product is not recommended"

    return details, total_Pw, total_Nw, score, rating, verdict


# ------------------------------------------------------------------------ main

COMMENTS = [
    "Don't buy! Bad product.",
    "Good product and cost effective.",
    "Durable and easy to use.",
    "Not value for money.",
    "It's a good buy but one time.",
]


def main():
    details, Pw, Nw, score, rating, verdict = rate_product(COMMENTS)

    print("Sentence level analysis")
    print("-" * 66)
    print(f"{'#':<3}{'Comment':<38}{'Pw':>4}{'Nw':>4}  {'Polarity'}")
    print("-" * 66)
    for i, (comment, p, n, pol) in enumerate(details, start=1):
        print(f"{i:<3}{comment:<38}{p:>4}{n:>4}  {pol}")
    print("-" * 66)

    print("\nReview report")
    print(f"  Number of sentences (n) : {len(COMMENTS)}")
    print(f"  Total positive words Pw : {Pw}")
    print(f"  Total negative words Nw : {Nw}")
    print(f"  Sentiment score         : {score:.2f}  (0 = worst, 1 = best)")
    print(f"  Product rating          : {rating} / 5")
    print(f"  Verdict                 : {verdict}")


if __name__ == "__main__":
    main()
