from nltk import CFG, word_tokenize
from nltk.parse import RecursiveDescentParser

# Sentence
sentence = "The boy ate the cake"

print("SENTENCE:")
print(sentence)

# 1. Tokenization
tokens = [w.lower() for w in word_tokenize(sentence) if w.isalnum()]

print("\nTOKENS:")
print(tokens)

# 2. Context-Free Grammar
grammar = CFG.fromstring("""
    S  -> NP VP
    NP -> Det N
    VP -> V NP
    Det -> 'the' | 'a'
    N -> 'boy' | 'girl' | 'cake' | 'dog'
    V -> 'ate' | 'saw' | 'chased'
""")

# 3. Top-Down Parsing
parser = RecursiveDescentParser(grammar)
trees = list(parser.parse(tokens))

# 4. Display Parse Tree
print(f"\nPARSE TREES FOUND: {len(trees)}")

for i, tree in enumerate(trees, 1):
    print(f"\nTREE {i}:")
    tree.pretty_print()

    print("Bracketed Format:")
    print(tree.pformat())