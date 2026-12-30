# ResearchMate AI

An AI-powered document research assistant that helps users explore, understand, and retrieve information from PDF documents using Retrieval-Augmented Generation (RAG).

> Good questions lead to better understanding.

## Project Status

Working full-stack prototype — actively under development.

## Features

- PDF text extraction and preprocessing
- Overlapping text chunking
- Semantic embeddings using Sentence Transformers
- Persistent vector storage using ChromaDB
- Cosine similarity-based document retrieval
- Gemini-powered answer generation
- Document-grounded answers with source references
- Relevance filtering for unrelated questions
- FastAPI REST API
- React-based research workspace
- Markdown and mathematical expression rendering
- Retrieved source cards with page numbers
- Response-time reporting
- Custom reading-focused interface

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Python, FastAPI, Uvicorn |
| Embeddings | Sentence Transformers, MiniLM |
| Vector Database | ChromaDB |
| Generative AI | Google Gemini |
| PDF Processing | PyPDF |
| Similarity Search | NumPy, Scikit-learn |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[PDF Document] --> B[Text Extraction]
    B --> C[Text Cleaning]
    C --> D[Overlapping Chunking]
    D --> E[Embedding Generation]
    E --> F[ChromaDB]
    G[React Workspace] --> H[FastAPI]
    H --> I[Query Processing]
    I --> J[Semantic Retrieval]
    F --> J
    J --> K[Context Builder]
    K --> L[Prompt Builder]
    L --> M[Gemini LLM]
    M --> N[Answer and Source Metadata]
    N --> G
```

## Development Benchmark

During local development, ResearchMate was tested with a large PDF document.

| Metric | Observed Result |
|---|---:|
| Total PDF pages | 1,152 |
| Successfully extracted nonempty pages | 1,150 |
| Empty pages | 1 |
| Failed pages | 1 |
| Generated chunks | 7,361 |
| Embedding dimensions | 384 |
| Example query response time | 1.83–4.29 seconds |

These are preliminary local development measurements, not formal performance or accuracy benchmarks.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/AnushkaJamkar/ResearchMate.git
cd ResearchMate
```

### 2. Configure the Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Gemini

Create a `.env` file using `.env.example` as a reference and provide your own Gemini API key.

### 4. Index a document

Place an authorized PDF named `sample.pdf` in the project root.

```bash
python document_embedder.py
```

Enter `sample.pdf` when prompted.

```bash
python migrate_to_chroma.py
```

### 5. Start the backend

```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

API documentation: http://localhost:8000/docs

### 6. Start the frontend

In a separate terminal:

```bash
cd frontend
npm ci
npm run dev
```

Open http://localhost:5173.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Backend status and indexed chunk count |
| POST | `/ask` | Submit a research question |

Example request:

```json
{
  "question": "What is breadth-first search?"
}
```

## Current Limitations

- Documents must currently be indexed through the command line.
- The frontend document library is not yet dynamic.
- Conversation history is not persisted.
- Scanned PDFs requiring OCR are not supported.
- Source citation correctness has not been formally evaluated.
- Retrieved document excerpts are sent to the configured Gemini API.
- Authentication and production deployment are not yet implemented.

## Development Roadmap

- [x] PDF processing pipeline
- [x] Text chunking
- [x] Embedding generation
- [x] Semantic search
- [x] ChromaDB integration
- [x] RAG pipeline
- [x] Gemini integration
- [x] FastAPI backend
- [x] React frontend
- [x] Custom UI theme
- [ ] Dynamic PDF upload
- [ ] Multiple document support
- [ ] Document management
- [ ] Interactive source citations
- [ ] Persistent conversation history
- [ ] Document summarization
- [ ] Automated testing
- [ ] Production deployment

## Author

**Anushka Jamkar**

M.Sc. Computer Science | Software Development | Artificial Intelligence

GitHub: https://github.com/AnushkaJamkar

---

ResearchMate is an independent learning and software engineering project exploring practical applications of Retrieval-Augmented Generation.