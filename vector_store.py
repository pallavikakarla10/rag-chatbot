import chromadb
from sentence_transformers import SentenceTransformer
from ingest import load_all_pdfs


print("Loading all PDFs...")

documents, metadatas = load_all_pdfs()


if len(documents) == 0:

    print("No PDF files found in the data folder.")
    exit()


print("\nLoading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")


print("\nConnecting to ChromaDB...")

client = chromadb.PersistentClient(
    path="chroma_db"
)


collection_name = "rag_documents"


# Delete old collection if it exists

try:

    client.delete_collection(
        name=collection_name
    )

    print("Old collection deleted.")

except Exception:

    print("Creating a new collection.")


print("\nCreating collection...")

collection = client.create_collection(
    name=collection_name
)


print(
    f"\nCreating embeddings for "
    f"{len(documents)} chunks..."
)


# Generate embeddings

embeddings = model.encode(
    documents,
    show_progress_bar=True
)


# Create unique IDs

ids = []

for index, metadata in enumerate(metadatas):

    source = metadata["source"]

    chunk_number = metadata["chunk"]

    document_id = (
        f"{source}_chunk_{chunk_number}"
    )

    ids.append(document_id)


print("\nStoring documents in ChromaDB...")


# Store in batches

batch_size = 100


for start in range(
    0,
    len(documents),
    batch_size
):

    end = min(
        start + batch_size,
        len(documents)
    )


    collection.add(

        ids=ids[start:end],

        documents=documents[start:end],

        embeddings=
            embeddings[start:end].tolist(),

        metadatas=
            metadatas[start:end]

    )


    print(
        f"Stored chunks "
        f"{start} to {end}"
    )


print("\n=================================")

print("DATABASE CREATED SUCCESSFULLY! ")

print(f"Total documents: {len(documents)}")

print("=================================")