import chromadb
import ollama

print("Connecting to ChromaDB...")

client = chromadb.PersistentClient(path="chroma_db")

print("Loading collection...")

collection = client.get_collection(name="operating_system")

print("Collection loaded successfully!")

print("\n========== RAG CHATBOT ==========")
print("Type 'exit' to stop the chatbot.\n")

while True:

    # Ask the user a question
    question = input("Ask your question: ")

    # Stop the chatbot
    if question.lower() == "exit":
        print("\nThank you for using the RAG Chatbot! 👋")
        break

    print("\nSearching...")

    # Search ChromaDB
    results = collection.query(
        query_texts=[question],
        n_results=2
    )

    # Get retrieved documents
    retrieved_documents = results["documents"][0]

    # Combine documents into one context
    context = "\n\n".join(retrieved_documents)

    print("Retrieved relevant information!")
    print("Generating answer with Gemma...\n")

    # Send context + question to Gemma
    response = ollama.chat(
        model="gemma3:1b",
        messages=[
            {
                "role": "user",
                "content": f"""
Answer the question using ONLY the information provided in the context below.

Context:
{context}

Question:
{question}

Give a clear and concise answer.
"""
            }
        ]
    )

    print("========== FINAL ANSWER ==========")
    print(response["message"]["content"])
    print()