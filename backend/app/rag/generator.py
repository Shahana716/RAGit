import ollama


MODEL_NAME = "qwen3:4b"


def generate_answer(question: str, context: str) -> str:

    prompt = f"""Answer the question using ONLY the document context below.

If the answer is not present in the context, say:
"I couldn't find the answer in the provided document."

DOCUMENT CONTEXT:
{context}

QUESTION:
{question}

Give ONLY the final answer.
Do not explain your reasoning.
Do not mention document chunks.
Keep the answer under 3 sentences.
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        think=False,
        options={
            "num_predict": 500,
        },
    )

    content = response["message"]["content"]

    # Remove Qwen3's thinking section if it appears in the response
    if "</think>" in content:
        content = content.split("</think>", 1)[1]

    return content.strip()