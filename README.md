# AI Document Reader

An intelligent document reader with OCR, RAG (Retrieval-Augmented Generation), and question-answering capabilities.

## Features

- **OCR**: Extract text from document images
- **RAG Pipeline**: Split text, create embeddings, and build a vector store
- **QA System**: Ask questions about uploaded documents
- **Web Frontend**: Simple UI for uploading and querying documents

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, CSS, JavaScript
- **AI**: OCR, Embeddings, Vector Store, LLM-based QA

## Setup

1. Create and activate virtual environment:
   ```
   python -m venv venv
   .\venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the server:
   ```
   uvicorn backend.main:app --reload
   ```

4. Open `frontend/index.html` in a browser.

## Usage

1. Upload a document image
2. Wait for processing
3. Ask questions about the document content
