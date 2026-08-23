from app.rag.pipeline import answer_question


question = "Who invented the Python programming language?"

print("\nQuestion:")
print(question)

print("\nGenerating answer...\n")

answer = answer_question(question)

print("Answer:")
print(answer)