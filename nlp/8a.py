"""
Assignment 08A:
Form parse trees for three sentences entered by the user using CFG and
display the trees (Top-Down Parsing).
"""

import nltk
from nltk import CFG
from nltk.tokenize import word_tokenize
from nltk.parse import RecursiveDescentParser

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

print("Enter 3 sentences:")
sentences = []
for i in range(3):
    s = input(f"Enter sentence {i + 1}: ")
    sentences.append(s)

parser = RecursiveDescentParser(grammar)

print("\nRESULTS:")
for i, s in enumerate(sentences, 1):
    tokens = [w.lower() for w in word_tokenize(s) if w.isalnum()]
    print(f"\nSENTENCE {i}: {s}")
    print("TOKENS:", tokens)
    trees = list(parser.parse(tokens))
    print("No. of parse trees:", len(trees))
    for j, tree in enumerate(trees, 1):
        print(f"\nTREE {j} (bracket form):")
        print(tree)
        print(f"\nTREE {j} (diagram):")
        tree.pretty_print()
