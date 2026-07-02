# AI Document Reader

A full-stack application that uses OCR and RAG (Retrieval-Augmented Generation) to extract and query text from uploaded documents. Upload images or scanned documents, then ask questions about their content.

## Completion Progress

![Progress](https://progress-bar.dev/50)

## Tech Stack

- **Python FastAPI** - Backend API server
- **OCR** - Text extraction from images
- **RAG Pipeline** - Text chunking, embedding, and retrieval
- **Vector Store** - Semantic search over document chunks
- **Vanilla JS/HTML/CSS** - Frontend interface
- **Python** - Machine learning and NLP components

## Features Implemented

- Document upload via REST API
- OCR-based text extraction from images
- Text splitting into semantic chunks
- Vector store creation for similarity search
- Question-answering chain over document content
- Clean frontend interface for file upload and Q&A

## Future Scope

- Support for PDF, DOCX, and other document formats
- Multi-document querying and comparison
- Document summarization
- Highlight and annotate extracted text
- Batch document processing
- User authentication and document history
- Mobile-responsive frontend redesign
- On-premise vs cloud OCR switching
