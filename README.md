
# ResearchMate

An AI-powered document intelligence and research assistant designed to simplify document analysis, information retrieval, and research workflows using Retrieval-Augmented Generation (RAG).

**Project Status: Active Development**

## Overview

ResearchMate aims to enable users to upload PDF documents, retrieve relevant information, generate summaries, and ask contextual questions with source citations.

The document preprocessing pipeline is currently implemented and tested.

## Implemented Features

- PDF file validation
- Page-wise text extraction
- Corrupted PDF error handling
- Encrypted PDF detection
- Empty page detection
- Text cleaning and whitespace normalization
- Overlapping text chunking
- Page-level metadata preservation
- Sequential chunk identification
- Modular Python architecture

## Current Architecture

```mermaid
flowchart TD
    A[PDF Document] --> B[File Validation]
    B --> C[Text Extraction]
    C --> D[Text Cleaning]
    D --> E[Overlapping Chunking]
    E --> F[Chunk Metadata]
    F -. Planned .-> G[Embeddings]
    G -.-> H[Vector Database]
    H -.-> I[Semantic Retrieval]
    I -.-> J[LLM Response]
```

## Processing Results

The preprocessing pipeline was tested on a large PDF document.

| Metric | Result |
|---|---:|
| Total pages | 1,152 |
| Pages with extracted text | 1,150 |
| Empty pages | 1 |
| Failed pages | 1 |
| Generated chunks | 7,361 |
| Non-empty extraction rate | 99.83% |

The extraction rate represents pages with non-empty extracted text, not text accuracy.

## Technology Stack

### Currently Implemented

- Python
- PyPDF
- Pathlib
- Git and GitHub

### Planned Technologies

- Sentence Transformers
- ChromaDB
- Large Language Models
- FastAPI
- Streamlit
- Pytest

## Project Structure

```text
ResearchMate/
├── pdf_reader.py
├── text_cleaner.py
├── text_chunker.py
├── document_processor.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/AnushkaJamkar/ResearchMate.git
cd ResearchMate
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Place your own PDF document inside the project directory.

Run:

```bash
python document_processor.py
```

Enter the PDF filename when prompted.

The application generates overlapping text chunks with page numbers and chunk IDs.

## Development Roadmap

- [x] Project environment setup
- [x] PDF validation and extraction
- [x] Exception handling
- [x] Text preprocessing
- [x] Overlapping text chunking
- [x] Chunk metadata
- [ ] Embedding generation
- [ ] Vector database integration
- [ ] Semantic search
- [ ] Contextual question answering
- [ ] Document summarization
- [ ] Source citations
- [ ] REST API development
- [ ] Interactive user interface
- [ ] Automated testing
- [ ] Deployment

## Current Limitations

- Scanned documents require future OCR support.
- Encrypted PDFs are currently rejected.
- Chunking is word-based rather than token-based.
- Semantic retrieval and LLM integration are not yet implemented.

## Author

**Anushka Jamkar**

M.Sc. Computer Science Student

Interested in Software Engineering, Artificial Intelligence, and Backend Development.

GitHub: https://github.com/AnushkaJamkar
