import ollama

response = ollama.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Answer in one sentence: What is 2 + 2?"
        }
    ],
    think=False,
)

print("\nFULL RESPONSE:")
print(response)

print("\nCONTENT:")
print(repr(response.message.content))

print("\nTHINKING:")
print(repr(response.message.thinking))