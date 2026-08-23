from app.rag.retriever import retrieve_chunks
from app.rag.generator import generate_answer


def answer_question(question: str, top_k: int = 3) -> str:
    """
    Retrieve relevant document chunks and generate
    an answer using the local LLM.
    """

    # 1. Retrieve relevant chunks
    results = retrieve_chunks(question, top_k)

    # 2. Combine retrieved chunks into context
    context_parts = []

    for chunk_id, content, similarity in results:
        context_parts.append(
            f"[Document Chunk {chunk_id}]\n{content}"
        )

    context = "\n\n".join(context_parts)

    # 3. Generate answer using the retrieved context
    answer = generate_answer(question, context)

    return answer