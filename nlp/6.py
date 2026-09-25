import nltk
from nltk import CFG, word_tokenize
from nltk.parse import RecursiveDescentParser

# Chosen sentence
sentence = "The dog chased the cat"

print("Sentence:")
print(sentence)

# 1. Generate individual tokens
tokens = [w.lower() for w in word_tokenize(sentence) if w.isalnum()]
print("\nTokens:")
print(tokens)

# 2. Context-Free Grammar (non-left-recursive for top-down parsing)
grammar = CFG.fromstring("""
  S -> NP VP
  NP -> Det N | Det Adj N | Pronoun | N
  VP -> V NP | V PP | V
  PP -> P NP
  Det -> 'the' | 'a' | 'an'
  N -> 'dog' | 'cat' | 'boy' | 'girl' | 'telescope'
  V -> 'chased' | 'saw' | 'ate'
  P -> 'with' | 'in' | 'on'
  Adj -> 'big' | 'small'
  Pronoun -> 'he' | 'she' | 'it'
""")

# 3. Top-Down Parsing (Recursive Descent)
parser = RecursiveDescentParser(grammar)
trees = list(parser.parse(tokens))

# 4. Generate Tree Structure
print(f"\nParse Trees Found: {len(trees)}")
for i, tree in enumerate(trees, 1):
    print(f"\nTree {i} (Visual Structure):")
    tree.pretty_print()
    print("Tree (Bracketed Format):")
    print(tree.pformat())
