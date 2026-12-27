"""Demo 6: search the help articles by MEANING, with Chroma,
a vector database.

Run: python 06_semantic_search.py "How do I get my money back?"
"""
import sys
from pathlib import Path

import chromadb

COSINE = {"hnsw": {"space": "cosine"}}   # compare directions, like demo 5

client = chromadb.Client()   # in memory: gone when the program ends
collection = client.create_collection("help", configuration=COSINE)

for file in sorted(Path("docs").glob("*.md")):
    text = file.read_text(encoding="utf-8")
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    collection.add(
        ids=[f"{file.name}#{n}" for n in range(len(paragraphs))],
        documents=paragraphs,
        metadatas=[{"source": file.name}] * len(paragraphs),
    )   # Chroma turns each paragraph into numbers for us
print(f"{collection.count()} paragraphs stored\n")

question = "How do I get my money back?"
if len(sys.argv) > 1:
    question = sys.argv[1]
result = collection.query(query_texts=[question], n_results=3)
found = zip(result["documents"][0], result["metadatas"][0],
            result["distances"][0])
for text, meta, distance in found:
    print(f"{1 - distance:.2f}  {meta['source']}")
    print(f"      {text[:70]}\n")
