"""Demo 3: find the right article by matching words. No AI.

Run: python 03_keywords.py "How do I get my money back?"
"""
import sys
from pathlib import Path

question = "How do I get my money back?"
if len(sys.argv) > 1:
    question = sys.argv[1]
words = {word.strip("?.,!").lower() for word in question.split()}

for file in sorted(Path("docs").glob("*.md")):
    text = file.read_text(encoding="utf-8").lower()
    found = sorted(word for word in words if word in text.split())
    print(f"{len(found)} matching words  {file.name:30} {found}")
