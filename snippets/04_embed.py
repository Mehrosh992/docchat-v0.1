"""Demo 4: turn a sentence into numbers (an embedding).
No AI key: the model runs on your laptop.

Run: python 04_embed.py
"""
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

embed = DefaultEmbeddingFunction()   # a small model (80 MB), downloaded once

vector = embed(["Can I send back a chair?"])[0]
print(f"{len(vector)} numbers")
print([round(float(number), 3) for number in vector[:8]], "...")
