from app.rag.loader import extract_text_from_pdf

pdf_path = "documents/sample.pdf"

print("Opening PDF...")

text = extract_text_from_pdf(pdf_path)

print("PDF processed!")
print("Characters extracted:", len(text))
print("\n--- FIRST 3000 CHARACTERS ---\n")
print(text[:3000])
print("\n--- END ---")