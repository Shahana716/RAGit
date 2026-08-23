print("TEST STARTED")

from app.rag.embeddings import generate_embedding

print("IMPORT SUCCESSFUL")

text = "TCP provides reliable communication between devices."

print("GENERATING EMBEDDING...")

embedding = generate_embedding(text)

print("EMBEDDING GENERATED")

print("Embedding type:", type(embedding))
print("Embedding dimensions:", len(embedding))
print("First 10 values:", embedding[:10])