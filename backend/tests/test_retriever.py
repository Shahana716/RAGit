from app.rag.retriever import retrieve_chunks


query = "What does this document say about the main topic?"

results = retrieve_chunks(query)

print(f"Retrieved {len(results)} chunks.\n")

for chunk_id, content, similarity in results:
    print("=" * 60)
    print(f"Chunk ID: {chunk_id}")
    print(f"Similarity: {similarity:.4f}")
    print()
    print(content[:1000])
    print()