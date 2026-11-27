# Natural Language Processing (CSE447) — Lab Record Table of Contents

This directory contains the Python implementations corresponding to the handwritten NLP Lab Record (`nlp lab file.pdf`).

## Table of Contents

| Expt. No. | Date | Page No. | Assignment / Aim | Script | Key Concepts & Libraries |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **01** | 14-08-2026 | 01–02 | Accept 5 sentences from the user and classify whether they are **Spam** or **Not a Spam** using weighted keyword rules (`High >= 2` and `Medium >= 1`). | [1.py](1.py) | Regex tokenization (`re`), stop word removal, weighted rule-based spam classification |
| **02** | 21-08-2026 | 03–04 | Perform sentence-level **Sentiment Analysis** (Positive, Negative, or Neutral) on 5 user-entered sentences using inverse and catalyst lookback windows. | [2.py](2.py) | Lexicon-based sentiment analysis, 2-word lookback window for negation (`inverse_words`) & intensifiers (`catalyst_words`) |
| **03** | 28-08-2026 | 05–06 | Perform **Paragraph Sentiment Analysis** (Positive, Negative, or Neutral) by splitting into sentences, scoring each sentence, and computing the average paragraph score. | [3.py](3.py) | Sentence splitting (`re.split`), per-sentence & aggregate paragraph sentiment scoring |
| **04** | 04-09-2026 | 07–08 | Analyze a news paragraph (*Nepal flood*) to perform: (1) Sentence Tokenization, (2) Word Tokenization, (3) Stop Word Removal, and (4) Sentiment Score calculation. | [4.py](4.py) | `nltk` (`sent_tokenize`, `word_tokenize`, `stopwords`, VADER `SentimentIntensityAnalyzer`) |
| **05** | 18-09-2026 | 09–11 | Choose a paragraph and perform: (a) Sentence Tokenization, (b) Word Tokenization, (c) Stop Word Removal, (d) Vocabulary Creation, (e) Word Counts per sentence, (f) Document Vector, and (g) Sentence / Document-Term Matrix. | [5.py](5.py) | `nltk`, `collections.Counter`, `numpy`, `pandas` DataFrame (Bag-of-Words / DTM) |
| **06** | 25-09-2026 | 12 | Take a sentence (*"The boy ate the cake"*), tokenize it, and apply **Top-Down Parsing** using a Context-Free Grammar (CFG) to generate its parse tree structure. | [6.py](6.py) | `nltk.CFG`, `word_tokenize`, `RecursiveDescentParser`, `tree.pretty_print()`, `tree.pformat()` |
| **07A** | Oct 2026 | 13–14 | Form a parse tree for a given sentence (*"The clever girl quickly wrote a long letter to her old friend"*) with a CFG covering determiners, nouns, verbs, adjectives, adverbs, prepositions, and pronouns using **Top-Down Parsing**. | [7a.py](7a.py) | Extended `nltk.CFG` (`Det`, `Adj`, `N`, `PRP`, `V`, `Adv`, `P`, `PP`), `RecursiveDescentParser` |
| **08A** | 06-11-2026 | 15–16 | Form and display parse trees for **three sentences entered by the user** using CFG and **Top-Down Parsing**. | [8a.py](8a.py) | Interactive 3-sentence input, extended `nltk.CFG`, `RecursiveDescentParser` |
| **07B** | 13-11-2026 | 17 | Form a parse tree for a given sentence (*"The clever girl quickly wrote a long letter to her old friend"*) using CFG and **Bottom-Up Parsing**. | [7b.py](7b.py) | Extended `nltk.CFG`, `BottomUpChartParser`, `tree.pretty_print()` |
| **08B** | 13-11-2026 | 18–19 | Form parse trees for **three sentences entered by the user** using CFG and **Bottom-Up Parsing**. | [8b.py](8b.py) | Interactive 3-sentence input, extended `nltk.CFG`, `BottomUpChartParser` |

## Notes
- Assignments **01–06** are also mirrored in `lab1.py`–`lab6.py` for backwards compatibility.
- Make sure the NLTK resources (`punkt`, `punkt_tab`, `stopwords`, `vader_lexicon`) are downloaded before running Assignments 04–08B.
