# Semester 7 College Coursework

Repository containing lab assignments, practical experiments, and projects for Semester 7.

## Directory Structure

```text
.
├── nlp/              # Natural Language Processing labs & experiments (see nlp/README.md)
│   ├── README.md     # NLP Lab Record Table of Contents (Assignments 01–08B)
│   ├── 1.py          # Assignment 01: Rule-based spam detection with weightages
│   ├── 2.py          # Assignment 02: Sentence sentiment analysis with negation & catalyst lookback
│   ├── 3.py          # Assignment 03: Paragraph-level sentiment analysis
│   ├── 4.py          # Assignment 04: Text preprocessing & VADER sentiment scoring with NLTK
│   ├── 5.py          # Assignment 05: Vocabulary creation, document vector & document-term matrix
│   ├── 6.py          # Assignment 06: Top-down parsing & parse tree generation using CFG
│   ├── 7a.py         # Assignment 07A: Extended CFG top-down parse tree (given sentence)
│   ├── 8a.py         # Assignment 08A: Extended CFG top-down parse trees (3 user sentences)
│   ├── 7b.py         # Assignment 07B: Extended CFG bottom-up parse tree (given sentence)
│   ├── 8b.py         # Assignment 08B: Extended CFG bottom-up parse trees (3 user sentences)
│   └── lab1.py–lab6.py  # Mirrors of Assignments 01–06
├── softengg/         # Software Engineering models & UML diagrams
│   ├── emp_uml.xmi   # Employee management system UML model (XMI)
│   └── lab1.xmi      # Software engineering lab practical 1 UML model
├── stats/            # Statistical computing & Data Science practicals
│   ├── 1/            # Practical 1: Exploratory data analysis & visualizations
│   │   ├── practical_1.pdf
│   │   ├── data_visualizations.py
│   │   ├── combined_chart.py
│   │   └── problem_*.py (Problems 1–5)
│   └── 5/            # Practical 5: Multiple Linear Regression analysis
│       ├── Housing.csv
│       ├── multiple_linear_regression.py
│       ├── problem_5.py
│       ├── main.py
│       ├── problem.md
│       └── report.md
├── requirements.txt  # Python package dependencies
└── .gitignore        # Git ignore rules for environments, caches, and archives
```

## Setup & Environment

### Prerequisites
- Python 3.10+ (tested on Python 3.14)

### Installation
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Download required NLTK corpora (if running NLP practicals):
   ```python
   import nltk
   nltk.download(['punkt', 'punkt_tab', 'stopwords', 'vader_lexicon'])
   ```
