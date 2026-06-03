# Chat with PDF using LangChain, FAISS and OpenAI API

This is a beginner-friendly RAG project.

Users can upload a PDF and ask questions from the PDF content.

## Tech Stack

- Python
- Streamlit
- LangChain
- FAISS
- OpenAI API
- PyPDF

## Project Workflow

1. Upload PDF
2. Extract PDF text
3. Split text into chunks
4. Create OpenAI embeddings
5. Store vectors in FAISS
6. Retrieve relevant chunks
7. Generate answer using LLM

## How to Run in VS Code Terminal

### Step 1: Extract ZIP file

Extract this folder anywhere, for example Desktop.

### Step 2: Open folder in VS Code

Open the extracted folder `pdf-chat-rag`.

### Step 3: Create virtual environment

```powershell
python -m venv .venv
```

### Step 4: Activate virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install requirements

```powershell
pip install -r requirements.txt
```

### Step 6: Create `.env` file

Copy `.env.example` and rename it to `.env`.

Then add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 7: Run app

```powershell
streamlit run app.py
```

If Streamlit command does not work, use:

```powershell
python -m streamlit run app.py
```

## Resume Point

Built a PDF-based RAG chatbot using LangChain, FAISS, OpenAI API, and Streamlit to enable semantic question answering over uploaded documents.

## Skills

Python, LangChain, FAISS, OpenAI API, RAG, Streamlit, Vector Database, PDF Processing
