from app.database import get_connection
from app.rag.embeddings import generate_embedding


DOCUMENT_LEVEL_KEYWORDS = [
    "main topic",
    "what is this document about",
    "what is the document about",
    "overview",
    "summarize the document",
    "summary of the document",
]


def retrieve_chunks(query: str, top_k: int = 3):
    """
    Retrieve relevant document chunks.

    For broad document-level questions, include the beginning
    of the document because it usually contains the title/introduction.
    """

    query_embedding = generate_embedding(query)

    connection = get_connection()

    with connection.cursor() as cursor:

        is_document_level = any(
            keyword in query.lower()
            for keyword in DOCUMENT_LEVEL_KEYWORDS
        )

        if is_document_level:
            cursor.execute(
                """
                SELECT id, content, 1.0 AS similarity
                FROM document_chunks
                WHERE id = 1

                UNION ALL

                SELECT
                    id,
                    content,
                    1 - (embedding <=> %s::vector) AS similarity
                FROM document_chunks
                WHERE id != 1
                ORDER BY similarity DESC
                LIMIT %s
                """,
                (query_embedding, top_k),
            )

        else:
            cursor.execute(
                """
                SELECT
                    id,
                    content,
                    1 - (embedding <=> %s::vector) AS similarity
                FROM document_chunks
                ORDER BY embedding <=> %s::vector
                LIMIT %s
                """,
                (query_embedding, query_embedding, top_k),
            )

        results = cursor.fetchall()

    connection.close()

    return results