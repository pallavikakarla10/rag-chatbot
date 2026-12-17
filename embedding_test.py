from sentence_transformers import SentenceTransformer

print("Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!")

chunk = [
    "Operating Systems Overview",
    "An operating system is an intermediary between users and computer hardware."
]

# Convert list to one string
chunk_text = " ".join(chunk)

print("\nChunk Text:")
print(chunk_text)

embedding = model.encode(chunk_text)

print("\nEmbedding Length:")
print(len(embedding))

print("\nFirst 10 numbers of the embedding:")
print(embedding[:10])

print("\nType of embedding:")
print(type(embedding))