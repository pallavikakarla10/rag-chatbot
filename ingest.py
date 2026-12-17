import os
from pypdf import PdfReader


DATA_FOLDER = "data"


def clean_text(text):
    """
    Clean extracted PDF text.
    """

    if not text:
        return ""

    # Replace new lines with spaces
    text = text.replace("\n", " ")

    # Remove extra spaces
    text = " ".join(text.split())

    return text


def create_chunks(text, chunk_size=500, overlap=100):
    """
    Split text into overlapping chunks.
    """

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start = start + chunk_size - overlap

    return chunks


def load_all_pdfs():
    """
    Read all PDFs from the data folder.
    Returns documents and metadata.
    """

    documents = []
    metadatas = []

    print("\nSearching for PDFs...")

    for filename in os.listdir(DATA_FOLDER):

        if filename.lower().endswith(".pdf"):

            pdf_path = os.path.join(
                DATA_FOLDER,
                filename
            )

            print(f"\nProcessing: {filename}")

            reader = PdfReader(pdf_path)

            full_text = ""

            for page in reader.pages:

                text = page.extract_text()

                if text:
                    full_text += text + "\n"


            # Clean the extracted text

            full_text = clean_text(full_text)


            # Create chunks

            chunks = create_chunks(
                full_text,
                chunk_size=500,
                overlap=100
            )

            print(
                f"Created {len(chunks)} chunks "
                f"from {filename}"
            )


            # Store chunks and metadata

            for index, chunk in enumerate(chunks):

                documents.append(chunk)

                metadatas.append({
                    "source": filename,
                    "chunk": index
                })


    return documents, metadatas


# This allows us to test ingest.py directly

if __name__ == "__main__":

    documents, metadatas = load_all_pdfs()

    print("\n========== INGESTION COMPLETE ==========")

    print(
        f"\nTotal chunks created: "
        f"{len(documents)}"
    )

    if len(documents) > 0:

        print("\nSample chunk:")

        print(documents[0])

        print("\nMetadata:")

        print(metadatas[0])