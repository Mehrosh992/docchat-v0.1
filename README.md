# DocChat

Search a company's help articles by **meaning**, not by matching words.
Ask "How do I get my money back?" and it finds the article about refunds,
even though the word "money" isn't in it.

This is **v0.1**: search only. The documents are the help centre of Northwind Supplies,
a made-up office-supplies company (in `docs/`).

## Setup

```bash
git clone https://github.com/YOUR-USERNAME/docchat.git
cd docchat
python3 -m venv venv
source venv/bin/activate        # Windows (Git Bash): source venv/Scripts/activate
pip install -r requirements.txt
```

## Run

```bash
python search.py
```

The first run downloads a small embedding model (about 80 MB). It runs on your laptop: no API key.

## Example

```
Your question (Enter to stop): How do I get my money back?

0.45  returns-and-refunds.md
      You can return most items within 30 days of delivery for a full refund. ...
```

## How it works

1. Every article is split into paragraphs.
2. Chroma turns each paragraph into 384 numbers (an **embedding**) and keeps them in memory.
3. Your question becomes 384 numbers too. The paragraphs with the closest numbers are the closest in meaning.

## What's next

v0.2 saves the memory to disk and measures how often search finds the right article.
v1 uses the found paragraphs to answer in full sentences.
