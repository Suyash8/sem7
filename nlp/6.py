"""
Assignment 06:
Perform these operations:
(1) Take a sentence
(2) Use top-down parsing technique
(3) Generate individual tokens (tree structure)
"""

from nltk import CFG, word_tokenize
from nltk.parse import RecursiveDescentParser

sentence = "The boy ate the cake"
print("SENTENCE:", sentence)

tokens = [w.lower() for w in word_tokenize(sentence) if w.isalnum()]
print("\nTOKENS:\n", tokens)

grammar = CFG.fromstring("""
    S -> NP VP
    NP -> Det N
    VP -> V NP
    Det -> 'the' | 'a'
    N -> 'boy' | 'girl' | 'cake' | 'dog'
    V -> 'ate' | 'saw' | 'chased'
""")

parser = RecursiveDescentParser(grammar)
trees = list(parser.parse(tokens))
print(f"\nPARSE TREES FOUND: {len(trees)}")
for i, tree in enumerate(trees, 1):
    print(f"\nTREE {i}:")
    tree.pretty_print()
    print("Bracketed Format:")
    print(tree.pformat())
