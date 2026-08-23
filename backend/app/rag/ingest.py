from app.database import get_connection
from app.rag.loader import extract_text_from_pdf
from app.rag.chunker import chunk_text
from app.rag.embeddings import generate_embedding


def ingest_pdf(pdf_path: str):
    print("Loading PDF...")

    text = extract_text_from_pdf(pdf_path)

    print(f"Extracted {len(text)} characters.")

    print("Creating chunks...")

    chunks = chunk_text(text)

    print(f"Created {len(chunks)} chunks.")

    print("Generating embeddings...")

    connection = get_connection()

    with connection.cursor() as cursor:
        for i, chunk in enumerate(chunks):
            embedding = generate_embedding(chunk)

            cursor.execute(
                """
                INSERT INTO document_chunks (content, embedding)
                VALUES (%s, %s)
                """,
                (chunk, embedding),
            )

            print(f"Stored chunk {i + 1}/{len(chunks)}")

    connection.commit()
    connection.close()

    print("Ingestion completed successfully!")