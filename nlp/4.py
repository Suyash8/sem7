"""
NLP Practical 4: Text Preprocessing and Sentiment Analysis

Problem:
Analyze the following paragraph and perform the following operations:
1. Sentence tokenization
2. Word tokenization
3. Stop word removal
4. Calculate the sentiment score
"""

import re

# =====================================================================
# DATA & LEXICONS
# =====================================================================

PARAGRAPH = (
    "Nepal was hit by a devastating flood. "
    "Over 1000 person are assumed dead. "
    "Different countries are providing the medical support."
)

# Standard English stop words (compatible with NLTK's stop words list)
STOP_WORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and",
    "any", "are", "as", "at", "be", "because", "been", "before", "being", "below",
    "between", "both", "but", "by", "could", "did", "do", "does", "doing", "down",
    "during", "each", "few", "for", "from", "further", "had", "has", "have",
    "having", "he", "her", "here", "hers", "herself", "him", "himself", "his",
    "how", "i", "if", "in", "into", "is", "it", "its", "itself", "just", "me",
    "more", "most", "my", "myself", "no", "nor", "not", "now", "of", "off",
    "on", "once", "only", "or", "other", "our", "ours", "ourselves", "out",
    "over", "own", "s", "same", "she", "should", "so", "some", "such", "t",
    "than", "that", "the", "their", "theirs", "them", "themselves", "then",
    "there", "these", "they", "this", "those", "through", "to", "too", "under",
    "until", "up", "very", "was", "we", "were", "what", "when", "where",
    "which", "while", "who", "whom", "why", "will", "with", "you", "your",
    "yours", "yourself", "yourselves",
}

# Domain-aware sentiment lexicons with intensity weights
# (+1 to +3 for positive, -1 to -3 for negative)
SENTIMENT_LEXICON = {
    # Positive words (relief, assistance, life preservation)
    "support": 2.0,
    "providing": 1.0,
    "medical": 1.0,
    "help": 2.0,
    "relief": 2.0,
    "rescue": 2.0,
    "safe": 2.0,
    "survive": 2.0,
    "aid": 2.0,
    "assist": 1.5,
    "good": 1.5,
    "great": 2.0,
    "hope": 2.0,

    # Negative words (disaster, casualty, destruction)
    "devastating": -3.0,
    "dead": -3.0,
    "flood": -2.0,
    "hit": -1.5,
    "damage": -2.0,
    "casualty": -2.5,
    "crisis": -2.0,
    "loss": -2.0,
    "tragedy": -3.0,
    "fatal": -3.0,
    "injure": -2.0,
    "ruin": -2.5,
}


# =====================================================================
# OPERATION 1: SENTENCE TOKENIZATION
# =====================================================================

def sentence_tokenize(text):
    """
    Split a paragraph into individual sentences using sentence boundary detection.
    Splits on punctuation (.!?) followed by whitespace or end-of-string.
    """
    # Regex matches text up to punctuation boundary (.!?), preserving valid content
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]


# =====================================================================
# OPERATION 2: WORD TOKENIZATION
# =====================================================================

def word_tokenize(text, keep_punctuation=False):
    """
    Tokenize input text into individual words / alphanumeric tokens.
    """
    if keep_punctuation:
        # Matches words or standalone punctuation marks
        return re.findall(r"\w+|[^\w\s]", text)
    # Standard alphanumeric word extraction
    return re.findall(r"[A-Za-z0-9']+", text)


# =====================================================================
# OPERATION 3: STOP WORD REMOVAL
# =====================================================================

def remove_stopwords(tokens):
    """
    Remove stop words from a list of tokens.
    Returns:
        filtered_tokens: List of meaningful words
        removed_words: List of removed stop words
    """
    filtered_tokens = []
    removed_words = []

    for token in tokens:
        if token.lower() in STOP_WORDS:
            removed_words.append(token)
        else:
            filtered_tokens.append(token)

    return filtered_tokens, removed_words


# =====================================================================
# OPERATION 4: SENTIMENT SCORE CALCULATION
# =====================================================================

def calculate_sentence_sentiment(tokens):
    """
    Calculate sentiment metrics for a list of tokens based on the sentiment lexicon.
    Returns:
        pos_words: List of positive words matched
        neg_words: List of negative words matched
        raw_score: Weighted sum of sentiment values
        polarity: 'Positive', 'Negative', or 'Neutral'
    """
    pos_words = []
    neg_words = []
    raw_score = 0.0

    for token in tokens:
        word = token.lower()
        if word in SENTIMENT_LEXICON:
            weight = SENTIMENT_LEXICON[word]
            raw_score += weight
            if weight > 0:
                pos_words.append((token, weight))
            elif weight < 0:
                neg_words.append((token, weight))

    if raw_score > 0:
        polarity = "Positive"
    elif raw_score < 0:
        polarity = "Negative"
    else:
        polarity = "Neutral"

    return pos_words, neg_words, raw_score, polarity


def calculate_overall_sentiment(sentence_results):
    """
    Aggregate sentiment across all sentences in the text.
    Calculates:
      - Total positive words and negative words
      - Net polarity score in range [-1.0, +1.0]
      - Positivity ratio score in range [0.0, 1.0]
      - Overall verdict
    """
    total_pos_words = []
    total_neg_words = []
    total_raw_score = 0.0

    for res in sentence_results:
        total_pos_words.extend(res["pos_words"])
        total_neg_words.extend(res["neg_words"])
        total_raw_score += res["raw_score"]

    p_count = len(total_pos_words)
    n_count = len(total_neg_words)
    total_sentiment_words = p_count + n_count

    # 1. Net Polarity Score: [-1.0 (most negative) to +1.0 (most positive)]
    if total_sentiment_words > 0:
        polarity_score = (p_count - n_count) / total_sentiment_words
    else:
        polarity_score = 0.0

    # 2. Positivity Ratio Score: [0.0 to 1.0] (matching 1.py convention)
    if total_sentiment_words > 0:
        positivity_ratio = p_count / total_sentiment_words
    else:
        positivity_ratio = 0.5

    # Overall classification
    if polarity_score > 0.1:
        verdict = "Overall Positive"
    elif polarity_score < -0.1:
        verdict = "Overall Negative (Disaster context with humanitarian aid)"
    else:
        verdict = "Neutral / Balanced"

    return {
        "pos_words": total_pos_words,
        "neg_words": total_neg_words,
        "raw_weighted_score": total_raw_score,
        "polarity_score": polarity_score,
        "positivity_ratio": positivity_ratio,
        "verdict": verdict,
    }


# =====================================================================
# MAIN PIPELINE
# =====================================================================

def analyze_paragraph(text):
    print("=" * 75)
    print("NATURAL LANGUAGE PROCESSING - PARAGRAPH ANALYSIS")
    print("=" * 75)
    print(f"\n[INPUT PARAGRAPH]:\n\"{text}\"\n")

    # -------------------------------------------------------------
    # 1. Sentence Tokenization
    # -------------------------------------------------------------
    sentences = sentence_tokenize(text)
    print("-" * 75)
    print("1. SENTENCE TOKENIZATION")
    print("-" * 75)
    print(f"Total Sentences Found: {len(sentences)}\n")
    for i, sent in enumerate(sentences, start=1):
        print(f"  [{i}] {sent}")

    # -------------------------------------------------------------
    # 2. Word Tokenization & 3. Stop Word Removal
    # -------------------------------------------------------------
    print("\n" + "-" * 75)
    print("2. WORD TOKENIZATION & 3. STOP WORD REMOVAL (Per Sentence)")
    print("-" * 75)

    all_tokens = []
    all_filtered = []
    all_removed = []
    sentence_analysis = []

    for i, sent in enumerate(sentences, start=1):
        tokens = word_tokenize(sent)
        filtered, removed = remove_stopwords(tokens)
        pos_words, neg_words, raw_score, polarity = calculate_sentence_sentiment(tokens)

        all_tokens.extend(tokens)
        all_filtered.extend(filtered)
        all_removed.extend(removed)

        sentence_analysis.append({
            "index": i,
            "sentence": sent,
            "tokens": tokens,
            "filtered": filtered,
            "removed": removed,
            "pos_words": pos_words,
            "neg_words": neg_words,
            "raw_score": raw_score,
            "polarity": polarity,
        })

        print(f"\n--- Sentence {i} ---")
        print(f"  Raw Text        : \"{sent}\"")
        print(f"  Word Tokens ({len(tokens)}) : {tokens}")
        print(f"  Stop Words ({len(removed)})  : {removed}")
        print(f"  Filtered Tokens ({len(filtered)}): {filtered}")
        print(f"  Detected Sentiment : Polarity = {polarity} | Raw Score = {raw_score:+.1f}")
        if pos_words:
            print(f"    - Positive Words : {pos_words}")
        if neg_words:
            print(f"    - Negative Words : {neg_words}")

    # Entire paragraph token summary
    print("\n" + "-" * 75)
    print("PARAGRAPH-LEVEL SUMMARY OF TOKENIZATION & STOP WORD REMOVAL")
    print("-" * 75)
    print(f"  Total Words Extracted   : {len(all_tokens)}")
    print(f"  All Tokens              : {all_tokens}")
    print(f"\n  Total Stop Words Removed: {len(all_removed)}")
    print(f"  Removed Stop Words      : {all_removed}")
    print(f"\n  Total Filtered Tokens   : {len(all_filtered)}")
    print(f"  Filtered Vocabulary     : {all_filtered}")

    # -------------------------------------------------------------
    # 4. Sentiment Score Calculation
    # -------------------------------------------------------------
    overall = calculate_overall_sentiment(sentence_analysis)

    print("\n" + "=" * 75)
    print("4. SENTIMENT SCORE CALCULATION & REPORT")
    print("=" * 75)

    print("\nSentence-Level Breakdown Table:")
    print(f"{'#':<3}{'Sentence Preview':<36}{'Pos':>4}{'Neg':>4}{'Score':>8}  {'Polarity'}")
    print("-" * 65)
    for s in sentence_analysis:
        preview = (s['sentence'][:33] + "...") if len(s['sentence']) > 33 else s['sentence']
        p_c = len(s['pos_words'])
        n_c = len(s['neg_words'])
        print(f"{s['index']:<3}{preview:<36}{p_c:>4}{n_c:>4}{s['raw_score']:>+8.1f}  {s['polarity']}")
    print("-" * 65)

    print("\nOverall Sentiment Metrics:")
    print(f"  - Positive Words Identified ({len(overall['pos_words'])}): {overall['pos_words']}")
    print(f"  - Negative Words Identified ({len(overall['neg_words'])}): {overall['neg_words']}")
    print(f"  - Weighted Sentiment Score     : {overall['raw_weighted_score']:+.1f}")
    print(f"  - Polarity Score [-1.0 to +1.0]: {overall['polarity_score']:+.2f}")
    print(f"  - Positivity Ratio [0.0 to 1.0]: {overall['positivity_ratio']:.2f}")
    print(f"  - Final Verdict                : {overall['verdict']}")
    print("=" * 75)

    # Check for optional NLTK VADER comparison
    try:
        from nltk.sentiment.vader import SentimentIntensityAnalyzer
        sia = SentimentIntensityAnalyzer()
        vader_scores = sia.polarity_scores(text)
        print("\n[Optional NLTK VADER Scores]:")
        print(f"  Negative : {vader_scores['neg']}")
        print(f"  Neutral  : {vader_scores['neu']}")
        print(f"  Positive : {vader_scores['pos']}")
        print(f"  Compound : {vader_scores['compound']:.4f}")
        print("=" * 75)
    except Exception:
        # NLTK or VADER lexicon not installed; built-in analysis used
        pass


if __name__ == "__main__":
    analyze_paragraph(PARAGRAPH)
