# RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that retrieves relevant information from PDF documents and uses it to answer user questions.

## About the Project

This project implements a RAG-based chatbot using Python. It processes PDF documents, converts their content into embeddings, stores them in ChromaDB, and retrieves relevant information when a user asks a question.

The chatbot uses the retrieved information to generate relevant responses.

## Features

- PDF document processing
- Text extraction and document chunking
- Text embeddings using Sentence Transformers
- Vector storage and retrieval using ChromaDB
- Retrieval of relevant document content
- Web-based chatbot interface using Flask

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Vector Database:** ChromaDB
- **Embedding Model:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Frontend:** HTML
- **Version Control:** Git and GitHub

## Project Structure

```text
rag-chatbot/
│
├── templates/
│   └── index.html
│
├── app.py
├── embedding_test.py
├── ingest.py
├── llm.py
├── rebuild_db.py
├── retrieve.py
├── vector_store.py
│
├── requirements.txt
└── .gitignore
```

## How It Works

1. **Document Loading:** PDF documents are loaded from the data folder.
2. **Text Processing:** The extracted text is divided into smaller chunks.
3. **Embedding Generation:** Sentence Transformers converts text chunks into numerical embeddings.
4. **Vector Storage:** The embeddings are stored in ChromaDB.
5. **Question Processing:** The user's question is converted into an embedding.
6. **Information Retrieval:** ChromaDB retrieves relevant document chunks.
7. **Response Generation:** The retrieved information is used to generate an answer.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pallavikakarla10/rag-chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd rag-chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

1. Add your PDF documents to the `data` folder.
2. Build or update the vector database using the project's document ingestion/rebuilding process.
3. Start the Flask application:

```bash
python app.py
```

4. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Future Enhancements

- Support for additional document formats.
- Improved response generation.
- Enhanced chatbot user interface.
- Conversation history and context retention.

## Author

**Kakarla Pallavi**

GitHub: [pallavikakarla10](https://github.com/pallavikakarla10)

---

*This project was developed to explore Retrieval-Augmented Generation, semantic search, vector databases, and document-based question answering.*