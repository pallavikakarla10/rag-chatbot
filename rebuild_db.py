import subprocess
import sys

print("\n========== RAG DATABASE REBUILD ==========\n")

print("Step 1: Reading and chunking all PDFs...\n")

result = subprocess.run(
    [sys.executable, "ingest.py"]
)

if result.returncode != 0:
    print("\n❌ Error while processing PDFs.")
    sys.exit(1)


print("\nStep 2: Creating embeddings and updating ChromaDB...\n")

result = subprocess.run(
    [sys.executable, "vector_store.py"]
)

if result.returncode != 0:
    print("\n❌ Error while updating ChromaDB.")
    sys.exit(1)


print("\n========================================")
print("DATABASE UPDATED SUCCESSFULLY! 🎉")
print("Your chatbot is ready to use.")
print("========================================\n")