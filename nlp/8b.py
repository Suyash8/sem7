"""
Assignment 08B:
Form parse trees for three sentences entered by the user using CFG and
bottom-up parsing.
"""

import nltk
from nltk import CFG
from nltk.tokenize import word_tokenize
from nltk.parse import BottomUpChartParser

grammar = CFG.fromstring("""
    S -> NP VP
    NP -> Det Adj N | PRP Adj N | PRP
    VP -> Adv V NP PP | V NP PP
    PP -> P NP
    Det -> 'the' | 'a'
    Adj -> 'clever' | 'long' | 'old' | 'small' | 'short' | 'new'
    N -> 'girl' | 'letter' | 'friend' | 'book' | 'window' | 'message' | 'student'
    PRP -> 'she' | 'he' | 'her' | 'his'
    V -> 'wrote' | 'read' | 'sent'
    Adv -> 'quickly' | 'slowly'
    P -> 'to' | 'near'
""")

parser = BottomUpChartParser(grammar)
print("Enter 3 sentences:")

for i in range(3):
    sentence = input(f"Sentence {i + 1}: ")
    tokens = [w.lower() for w in word_tokenize(sentence, preserve_line=True) if w.isalpha()]
    trees = list(parser.parse(tokens))
    print(trees[0])
