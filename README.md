

# AI Knowledge Assistant

An AI-powered PDF question-answering assistant built using **Retrieval-Augmented Generation (RAG)**. It extracts text from PDF documents, splits the text into chunks, generates embeddings, retrieves relevant information using FAISS, and generates context-based answers using a locally running Ollama language model.

## Features

- Extract text from PDF documents
- Split extracted text into smaller overlapping chunks
- Generate text embeddings using Sentence Transformers
- Store and search embeddings using FAISS
- Generate context-grounded answers using Ollama
- Run a local LLM using Qwen 2.5 3B
- FastAPI endpoints for interacting with the assistant
- Save and reload the FAISS vector database
- Automated tests for core services

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- PyPDF
- Sentence Transformers
- FAISS
- Ollama
- Qwen 2.5 3B
- Pydantic
- Pytest

## How It Works

The project follows a Retrieval-Augmented Generation (RAG) pipeline:

1. **PDF Extraction:** Extract text from uploaded PDF documents.
2. **Text Chunking:** Split extracted text into smaller overlapping chunks.
3. **Embedding Generation:** Convert text chunks into numerical vectors using Sentence Transformers.
4. **Vector Storage:** Store embeddings in a FAISS vector index.
5. **Similarity Search:** Convert the user's question into an embedding and retrieve relevant document chunks.
6. **Answer Generation:** Pass the question and retrieved context to the Ollama language model to generate an answer based on the document.

## Project Structure

```text
ai-knowledge-assistant/
│
├── app/
│   ├── main.py
│   │
│   └── services/
│       ├── pdf_service.py
│       ├── chunk_service.py
│       ├── embedding_service.py
│       ├── vector_store_service.py
│       ├── llm_service.py
│       └── rag_service.py
│
├── documents/       # Local PDF documents
├── vector_db/       # Saved FAISS vector index
│
├── tests/
│   ├── test_chunk_service.py
│   ├── test_embedding_service.py
│   ├── test_llm_service.py
│   ├── test_pdf_reader.py
│   ├── test_rag_service.py
│   ├── test_vector_store.py
│   └── test_vector_store_persistence.py
│
├── .gitignore
└── README.md
```

## Requirements

- Python 3.12
- Ollama installed on your system
- Ollama model `qwen2.5:3b`
- Internet connection for installing Python packages and downloading models

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/laxmanbutte/ai-knowledge-assistant.git
cd ai-knowledge-assistant
```

### 2. Create a Virtual Environment

For Windows:

```cmd
python -m venv venv
venv\Scripts\activate
```

For macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn pypdf sentence-transformers faiss-cpu requests pytest
```

### 4. Install the Ollama Model

Download the Qwen 2.5 3B model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before using the application.

The application communicates with Ollama through its local API:

```text
http://localhost:11434
```

### 5. Run the Application

From the project root directory:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive Swagger documentation.

Open:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/upload` | Upload and save a PDF document |
| POST | `/ask` | Ask questions using the existing vector index |

## Running Tests

Run the test suite using Pytest:

```bash
python -m pytest tests -v
```

The tests cover:

- PDF text extraction
- Text chunking
- Embedding generation
- FAISS vector search
- Vector database persistence
- LLM answer generation
- RAG pipeline functionality

## Limitations

- The assistant can answer only from information available in the indexed documents.
- The current PDF upload endpoint saves files but does not automatically process them into the FAISS index.
- Response quality depends on document content and retrieval relevance.
- Ollama runs locally, so response speed depends on available system resources.
- Scanned PDFs may require OCR for text extraction.

## Future Improvements

- Automatically extract, chunk, embed, and index PDFs after upload
- Support multiple documents
- Add source references and citations to generated answers
- Develop a user-friendly web chat interface
- Improve retrieval accuracy and document management

## Author

**Laxman Butte**

Computer Science Engineering Graduate

## License

No open-source license has been added yet.

