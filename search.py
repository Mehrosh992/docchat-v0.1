"""DocChat v0.1: search Northwind's help articles by meaning.

Run: python search.py   (press Enter on an empty line to stop)
"""
from pathlib import Path

import chromadb

COSINE = {"hnsw": {"space": "cosine"}}   # compare meanings by direction


def load_paragraphs(folder="docs"):
    """Every paragraph of every .md file, with the file it came from."""
    ids, paragraphs, sources = [], [], []
    for file in sorted(Path(folder).glob("*.md")):
        text = file.read_text(encoding="utf-8")
        parts = [part.strip() for part in text.split("\n\n") if part.strip()]
        for number, part in enumerate(parts):
            ids.append(f"{file.name}#{number}")
            paragraphs.append(part)
            sources.append({"source": file.name})
    return ids, paragraphs, sources


def main():
    client = chromadb.Client()   # in memory: rebuilt every time the program starts
    collection = client.create_collection("help", configuration=COSINE)
    ids, paragraphs, sources = load_paragraphs()
    collection.add(ids=ids, documents=paragraphs, metadatas=sources)
    articles = len({source["source"] for source in sources})
    print(f"DocChat v0.1 · {collection.count()} paragraphs from {articles} articles")

    while True:
        question = input("\nYour question (Enter to stop): ").strip()
        if not question:
            break
        result = collection.query(query_texts=[question], n_results=3)
        found = zip(result["documents"][0], result["metadatas"][0],
                    result["distances"][0])
        for text, meta, distance in found:
            print(f"\n{1 - distance:.2f}  {meta['source']}")
            print(f"      {text[:200]}")


if __name__ == "__main__":
    main()
