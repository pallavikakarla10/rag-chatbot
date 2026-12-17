import ollama

print("Sending request to local Gemma model...")

response = ollama.chat(
    model="gemma3:1b",
    messages=[
        {
            "role": "user",
            "content": "What is an operating system? Answer in one sentence."
        }
    ]
)

print("\nLLM Response:")
print(response["message"]["content"])