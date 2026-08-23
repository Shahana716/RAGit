from app.rag.loader import extract_text_from_pdf
from app.rag.chunker import chunk_text


pdf_path = "documents/sample.pdf"

text = extract_text_from_pdf(pdf_path)

chunks = chunk_text(text)

print("Total characters:", len(text))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks[:5]):
    print(f"\n--- CHUNK {i + 1} ---")
    print(chunk[:500])