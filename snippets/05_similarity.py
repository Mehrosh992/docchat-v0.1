"""Demo 5: how close are two meanings? 1 = the same, 0 = unrelated.

Run: python 05_similarity.py
"""
import numpy as np
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

embed = DefaultEmbeddingFunction()


def similarity(a, b):
    """Cosine similarity: compares the directions of two lists of numbers."""
    va, vb = embed([a, b])
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))


question = "Can I send back a chair?"
for sentence in [
    "Returns are accepted within 30 days of delivery.",
    "You can bring an item back within a month.",
    "Furniture is delivered in 5 to 10 working days.",
    "Our shop in Leeds opens at 9 am.",
    "Can I send back a chair?",
]:
    print(f"{similarity(question, sentence):.2f}  {sentence}")
