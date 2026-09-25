# Semester 7 College Coursework

Repository containing lab assignments, practical experiments, and projects for Semester 7.

## Directory Structure

```text
.
├── nlp/              # Natural Language Processing labs & experiments
│   ├── lab1.py       # Rule-based spam detection with weightages
│   ├── lab2.py       # Sentiment analysis with negation and catalyst lookback
│   ├── lab3.py       # Paragraph-level sentiment analysis
│   ├── lab4.py       # Text preprocessing and sentiment scoring with NLTK
│   ├── lab5.py       # Vocabulary creation, document vector & sentence-term matrix
│   ├── lab6.py       # Top-down parsing and tree structure generation using CFG
│   ├── 1.py          # Rule-based product comment sentiment classification
│   ├── 4.py          # Paragraph preprocessing and lexicon-based analysis
│   ├── 5.py          # Vector space modeling CLI entrypoint (wrapper for lab5.py)
│   └── 6.py          # Top-down parsing CLI entrypoint (wrapper for lab6.py)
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
