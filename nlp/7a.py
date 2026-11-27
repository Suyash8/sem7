"""
Assignment 07A:
Form a parse tree for a given sentence with a CFG that covers determiners,
nouns, verbs, adjectives, adverbs, prepositions and pronouns (Top-Down Parsing).
"""

import nltk
from nltk import CFG
from nltk.tokenize import word_tokenize
from nltk.parse import RecursiveDescentParser

sentence = "The clever girl quickly wrote a long letter to her old friend"
print("SENTENCE:", sentence)

tokens = [w.lower() for w in word_tokenize(sentence) if w.isalnum()]
print("TOKENS:", tokens)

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

parser = RecursiveDescentParser(grammar)
trees = list(parser.parse(tokens))
print("No. of parse trees:", len(trees))

for i, tree in enumerate(trees, 1):
    print(f"\nTREE {i} (bracket form):")
    print(tree)
    print(f"\nTREE {i} (diagram):")
    tree.pretty_print()
