"""Demo 2: paste EVERY help article into the prompt. It works... for now.

Run: python 02_everything.py
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                base_url=os.environ["LLM_BASE_URL"])

files = sorted(Path("docs").glob("*.md"))
articles = "\n\n".join(file.read_text(encoding="utf-8") for file in files)
question = "I bought an office chair 6 weeks ago. Can I still return it?"

response = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[
        {"role": "system",
         "content": "Answer using only these help articles:\n\n" + articles},
        {"role": "user", "content": question},
    ],
)
print(response.choices[0].message.content)

tokens = response.usage.prompt_tokens
words = len(articles.split())
print(f"\nThe prompt had {tokens:,} tokens for {words:,} words of articles.")
print(f"With 2,000 articles instead of 10, that's about {tokens * 200:,} "
      "tokens, for EVERY question.")
