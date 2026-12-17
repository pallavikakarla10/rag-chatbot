import os
import sys
import subprocess

from flask import Flask, render_template, request, jsonify
import chromadb
import ollama


# ==========================================
# FLASK APP SETUP
# ==========================================

app = Flask(__name__)


# ==========================================
# FOLDERS
# ==========================================

DATA_FOLDER = "data"
CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "rag_documents"

os.makedirs(DATA_FOLDER, exist_ok=True)


# ==========================================
# CONNECT TO CHROMADB
# ==========================================

print("Connecting to ChromaDB...")

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)


# Global collection variable
collection = None


def load_collection():

    global client
    global collection

    print("Loading collection...")

    # Reconnect to ChromaDB
    client = chromadb.PersistentClient(
        path=CHROMA_PATH
    )

    collection = client.get_collection(
        name=COLLECTION_NAME
    )

    print("Collection loaded successfully!")


# Try to load the database when app starts
try:

    load_collection()

except Exception as error:

    print("Collection not found yet.")
    print("Upload a PDF to create the database.")

    collection = None


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ==========================================
# UPLOAD PDF
# ==========================================

@app.route("/upload", methods=["POST"])
def upload_pdf():

    global collection

    # Check whether PDF was sent
    if "pdf" not in request.files:

        return jsonify({
            "success": False,
            "message": "No PDF file selected."
        })


    file = request.files["pdf"]


    # Check filename
    if file.filename == "":

        return jsonify({
            "success": False,
            "message": "No PDF file selected."
        })


    # Allow only PDF files
    if not file.filename.lower().endswith(".pdf"):

        return jsonify({
            "success": False,
            "message": "Please upload a PDF file only."
        })


    try:

        print("\n=================================")
        print("UPLOADING NEW PDF")
        print("=================================")


        # ----------------------------------
        # DELETE OLD PDFs
        # ----------------------------------

        print("Removing old PDFs...")


        for filename in os.listdir(
            DATA_FOLDER
        ):

            file_path = os.path.join(
                DATA_FOLDER,
                filename
            )


            if (
                os.path.isfile(file_path)
                and filename.lower().endswith(".pdf")
            ):

                os.remove(file_path)

                print(
                    f"Removed: {filename}"
                )


        # ----------------------------------
        # SAVE NEW PDF
        # ----------------------------------

        save_path = os.path.join(
            DATA_FOLDER,
            file.filename
        )


        file.save(save_path)


        print(
            f"New PDF saved: {file.filename}"
        )


        # ----------------------------------
        # REBUILD VECTOR DATABASE
        # ----------------------------------

        print(
            "Rebuilding vector database..."
        )


        result = subprocess.run(

            [
                sys.executable,
                "vector_store.py"
            ],

            capture_output=True,
            text=True,
            check=True

        )


        # Print vector_store output
        print(
            "\nVECTOR STORE OUTPUT:"
        )

        print(
            result.stdout
        )


        # ----------------------------------
        # RELOAD COLLECTION
        # ----------------------------------

        print(
            "Reloading database..."
        )


        load_collection()


        print(
            "New PDF database is ready!"
        )


        return jsonify({

            "success": True,

            "message": (
                f"{file.filename} uploaded successfully! "
                "The chatbot is now ready to answer questions "
                "from the new PDF."
            )

        })


    except subprocess.CalledProcessError as error:

        print(
            "\nDATABASE REBUILD ERROR:"
        )

        print(
            error.stdout
        )

        print(
            error.stderr
        )


        return jsonify({

            "success": False,

            "message": (
                "PDF was uploaded, but database rebuilding failed. "
                "Check the VS Code terminal for the error."
            )

        })


    except Exception as error:

        print(
            "\nUPLOAD ERROR:"
        )

        print(
            str(error)
        )


        return jsonify({

            "success": False,

            "message": (
                "Something went wrong while uploading the PDF."
            )

        })


# ==========================================
# ASK QUESTION
# ==========================================

@app.route("/ask", methods=["POST"])
def ask():

    global collection


    # ----------------------------------
    # CHECK DATABASE
    # ----------------------------------

    if collection is None:

        return jsonify({

            "answer": (
                "Please upload a PDF first."
            ),

            "sources": []

        })


    # ----------------------------------
    # GET QUESTION
    # ----------------------------------

    data = request.get_json()

    question = data.get(
        "question",
        ""
    ).strip()


    # Check empty question
    if not question:

        return jsonify({

            "answer": (
                "Please enter a question."
            ),

            "sources": []

        })


    print(
        f"\nQuestion: {question}"
    )


    try:

        # ----------------------------------
        # SEARCH CHROMADB
        # ----------------------------------

        results = collection.query(

            query_texts=[
                question
            ],

            n_results=2,

            include=[
                "documents",
                "metadatas"
            ]

        )


        retrieved_documents = (
            results["documents"][0]
        )


        retrieved_metadatas = (
            results["metadatas"][0]
        )


        # ----------------------------------
        # CHECK RESULTS
        # ----------------------------------

        if not retrieved_documents:

            return jsonify({

                "answer": (
                    "I could not find the answer "
                    "in the uploaded PDF."
                ),

                "sources": []

            })


        # ----------------------------------
        # CREATE CONTEXT
        # ----------------------------------

        context = "\n\n".join(
            retrieved_documents
        )


        print(
            "Retrieved relevant information!"
        )


        # ----------------------------------
        # ASK LOCAL GEMMA MODEL
        # ----------------------------------

        response = ollama.chat(

            model="gemma3:1b",

            messages=[
                {

                    "role": "user",

                    "content": f"""
You are a PDF question-answering assistant.

Answer the question using ONLY the information in the context below.

STRICT RULES:
1. Use ONLY the provided context.
2. Do NOT use your own general knowledge.
3. Do NOT make up information.
4. Do NOT answer using information outside the uploaded PDF.
5. If the answer is not clearly available in the context, reply exactly:
I could not find the answer in the uploaded PDF.

Context:
{context}

Question:
{question}

Give a clear, concise, and accurate answer.
"""

                }
            ]

        )


        # ----------------------------------
        # GET ANSWER
        # ----------------------------------

        answer = response[
            "message"
        ]["content"]


        # ----------------------------------
        # CREATE SOURCES
        # ----------------------------------

        sources = []


        for metadata in retrieved_metadatas:

            sources.append({

                "file": metadata.get(
                    "source",
                    "Unknown PDF"
                ),

                "chunk": metadata.get(
                    "chunk",
                    "Unknown"
                )

            })


        # ----------------------------------
        # SEND RESPONSE
        # ----------------------------------

        return jsonify({

            "answer": answer,

            "sources": sources

        })


    except Exception as error:

        print(
            "\nQUESTION ERROR:"
        )

        print(
            str(error)
        )


        return jsonify({

            "answer": (
                "Sorry, something went wrong "
                "while answering your question."
            ),

            "sources": []

        })


# ==========================================
# RUN FLASK APP
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )