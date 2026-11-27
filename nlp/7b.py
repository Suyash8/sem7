"""
Assignment 07B:
Form a parse tree for a given sentence using CFG and bottom-up parsing.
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

sentence = "The clever girl quickly wrote a long letter to her old friend"
tokens = [w.lower() for w in word_tokenize(sentence, preserve_line=True) if w.isalpha()]
parser = BottomUpChartParser(grammar)
trees = list(parser.parse(tokens))
print("SENTENCE:", sentence)
trees[0].pretty_print()
