# AI & Technology FAQ Chatbot

**CodeAlpha Artificial Intelligence Internship — Task 2: Chatbot for FAQs**

## Description

A chatbot that answers frequently asked questions about AI and technology
topics. It matches a user's question against a curated FAQ dataset using
NLP preprocessing, TF-IDF vectorization, and cosine similarity, then
returns the best-matching answer — or a fallback response if nothing
matches confidently.

## Objective

Demonstrate a complete, lightweight NLP pipeline for FAQ matching:
preprocessing → vectorization → similarity scoring → response
selection, wrapped in both a CLI and a Streamlit web interface.

## Features

- 21 curated FAQ entries on AI/ML/technology topics
- Text preprocessing (lowercasing, punctuation removal, tokenization,
  stopword removal, whitespace normalization) via NLTK
- TF-IDF + cosine similarity matching (scikit-learn)
- Configurable confidence threshold with graceful fallback response
- Streamlit chat UI with conversation history and similarity score
- Command-line interface as a lightweight alternative
- Automated tests (pytest) covering preprocessing, loading, matching,
  fallback, and empty-input cases
- Clear, beginner-friendly error messages (missing file, empty dataset,
  malformed entries, empty input)

## Technologies Used

- Python 3.11
- NLTK (text preprocessing)
- scikit-learn (`TfidfVectorizer`, `cosine_similarity`)
- Streamlit (web UI)
- pytest (testing)

## Project Structure

```
CodeAlpha_Task2_FAQ_Chatbot/
├── data/
│   └── faqs.json          # FAQ question/answer dataset
├── src/
│   ├── __init__.py
│   ├── preprocessing.py   # Text cleaning (NLTK)
│   ├── chatbot.py         # TF-IDF + cosine similarity matching engine
│   ├── app.py              # Streamlit web UI
│   └── cli.py               # Command-line interface
├── tests/
│   ├── __init__.py
│   └── test_chatbot.py    # pytest test suite
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Create a virtual environment

Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### 2. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

NLTK resources (`punkt`, `punkt_tab`, `stopwords`) are downloaded
automatically the first time you run the chatbot. This requires an
internet connection on first run only.

## How to Run

### Streamlit web UI (recommended)

From the project root:
```powershell
streamlit run src/app.py
```
This opens a browser tab with a chat-style interface.

### Command-line version

From the project root:
```powershell
python -m src.cli
```
Type your question and press Enter. Type `exit` to quit.

## Example Usage

```
You: What is machine learning?
Bot: Machine Learning is a subset of AI where computer systems learn
     patterns from data and improve their performance on a task
     without being explicitly programmed for every rule.
     (similarity score: 0.71)

You: What's the weather like today?
Bot: I'm not confident I have a good answer for that. Could you
     rephrase your question, or ask something else related to AI
     and technology?
     (similarity score: 0.00)
```

## How the Matching Works

1. **Preprocessing**: Both the FAQ questions and the user's question
   are lowercased, stripped of punctuation, tokenized, and cleaned of
   common English stopwords ("what", "is", "the", ...), while
   meaningful content words are preserved.
2. **TF-IDF**: Term Frequency–Inverse Document Frequency converts each
   cleaned question into a numeric vector, where words that are
   distinctive to a question (rather than common across all FAQs) get
   higher weight.
3. **Cosine similarity**: The user's TF-IDF vector is compared to every
   FAQ question vector by measuring the cosine of the angle between
   them — a value from 0 (completely different) to 1 (identical
   wording direction).
4. **Best match selection**: The FAQ with the highest similarity score
   is chosen as the candidate answer.
5. **Confidence threshold**: If the best score is below
   `SIMILARITY_THRESHOLD = 0.25` (set in `src/chatbot.py`), the bot
   returns a fallback message instead of guessing. This threshold was
   chosen empirically for this dataset's size and question style — it
   is a practical default, not a scientifically optimized value. You
   can adjust it to make the bot stricter or more lenient.

## Limitations

- Matching is purely lexical (word-overlap based); it does not
  understand true semantic meaning, so very differently worded
  questions about the same topic may not match well.
- The FAQ dataset is small and single-topic (AI/technology); scaling to
  many topics would need more entries and possibly a higher/adaptive
  threshold.
- No spelling correction — significant typos can reduce match quality.

## Future Improvements

- Add sentence-embedding-based matching (e.g. `sentence-transformers`)
  for better semantic understanding.
- Support multi-turn context (remembering the previous question).
- Add more FAQ categories and an admin UI to add/edit FAQs.
- Log unmatched questions to identify gaps in the FAQ dataset.

## Testing

Run the automated test suite from the project root:
```powershell
python -m pytest tests/
```

Tests cover:
- Preprocessing (lowercasing, punctuation/stopword removal, empty input)
- FAQ file loading (success, missing file, empty dataset)
- Confident matching on a known question
- Confident matching on a reworded question
- Fallback on a clearly unrelated question
- Empty / whitespace-only input handling

### Manual Test Questions

Try these in the CLI or Streamlit UI:

1. "What is AI?"
2. "Explain artificial intelligence."
3. "What does machine learning mean?"
4. "How does deep learning work?"
5. "What is an LLM?"
6. "What's the difference between AI and ML?"
7. "Tell me about neural networks."
8. "What is cosine similarity?"
9. "What is overfitting?"
10. "What's your favorite movie?" *(expected: fallback response)*

## Screenshots

*(Add screenshots of the CLI and/or Streamlit UI here before submission.)*

## GitHub Usage

Suggested repository name: `CodeAlpha_FAQ_Chatbot`

```bash
git init
git add .
git commit -m "CodeAlpha Task 2: FAQ Chatbot"
git branch -M main
git remote add origin https://github.com/<your-username>/CodeAlpha_FAQ_Chatbot.git
git push -u origin main
```

Do not commit `.venv/`, `__pycache__/`, or `.pytest_cache/` — these are
already excluded via `.gitignore`.

## CodeAlpha Internship Note

This project was built as part of the CodeAlpha Artificial Intelligence
Internship, fulfilling Task 2: Chatbot for FAQs, using NLP preprocessing,
TF-IDF vectorization, and cosine similarity for FAQ matching.
