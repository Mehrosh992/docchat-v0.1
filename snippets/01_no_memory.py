"""Demo 1: ask the AI about a company it has never seen.

Run: python 01_no_memory.py
"""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                base_url=os.environ["LLM_BASE_URL"])

question = ("I bought an office chair from Northwind Supplies 6 weeks ago. "
            "Can I still return it?")
response = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[{"role": "user", "content": question}],
)
print(response.choices[0].message.content)
