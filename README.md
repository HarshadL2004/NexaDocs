# NexaDocs

### Your documents, ready for a conversation.

NexaDocs is a document Q&A app powered by Retrieval-Augmented Generation (RAG). Upload PDFs, Word documents, or text files and ask questions in a clean chat interface—with answers grounded in your content.

<p align="center">
  <img src="assets/demo.gif" alt="NexaDocs demo" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/UI-React-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React" />
  <img src="https://img.shields.io/badge/RAG-LangChain-1C3C3C?style=flat-square" alt="LangChain" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="MIT License" />
</p>

## What you can do

| Capability | Description |
| --- | --- |
| **Ask across documents** | Upload PDF, DOCX, and TXT files and search their contents with natural-language questions. |
| **Get grounded answers** | Retrieve relevant document passages to help the language model answer in context. |
| **Follow the conversation** | Use conversational memory to ask follow-up questions. |
| **Check the sources** | Answers include source citations for supporting context. |
| **Stream responses** | Read answers as they arrive in the React chat interface. |

## Built with

| Area | Technologies |
| --- | --- |
| Frontend | React, Vite, TailwindCSS |
| API | Python, FastAPI |
| RAG | LangChain, OpenAI or HuggingFace embeddings |
| Vector storage | FAISS or ChromaDB |
| Language models | OpenAI GPT-4 or Anthropic Claude |

## Get started

### Prerequisites

- Python and pip
- Node.js and npm
- API key(s) for the model providers you plan to use

### 1. Start the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source venv/bin/activate

# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

Install dependencies, configure the environment, and run the API:

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

On Windows, use `Copy-Item .env.example .env` instead of `cp`.

### 2. Start the frontend

In a separate terminal:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

On Windows, use `Copy-Item .env.example .env` instead of `cp`.

Open [http://localhost:5173](http://localhost:5173) to use NexaDocs.

## Configuration

Set the required provider credentials in `backend/.env`:

```env
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
CHROMA_PERSIST_DIR=./chroma_db
MAX_UPLOAD_SIZE_MB=20
```

`ANTHROPIC_API_KEY` is optional when using Claude. Keep real API keys private and out of version control.

## How it works

```text
Upload documents
      ↓
Split content into chunks and create embeddings
      ↓
Retrieve relevant passages for a question
      ↓
Generate an answer grounded in the retrieved context
      ↓
Return the answer with source citations
```

## Project structure

```text
rag-document-chat/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/          # Upload and chat endpoints
│   │   ├── services/        # Embedding, retrieval, and LLM logic
│   │   └── models.py        # Pydantic schemas
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── .env.example
└── docker-compose.yml
```

## Deployment

The project can be deployed with Railway (backend) and Vercel (frontend):

```bash
# Backend
railway login
railway up

# Frontend
vercel --prod
```

## License

This project is available under the [MIT License](LICENSE).
