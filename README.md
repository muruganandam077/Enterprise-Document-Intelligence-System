# Enterprise Document Intelligence System

A local, privacy-focused RAG (Retrieval Augmented Generation) system for querying and analyzing enterprise documents.

This system allows you to upload PDF documents (contracts, reports, policies), indexing them using local embeddings, and perform Question Answering and "What-if" scenario simulation using an on-device LLM (Google Flan-T5).

**Everything runs locally on your CPU. No API keys required.**

---

## 🚀 Key Features

*   **📄 PDF Ingestion**: Uploads and cleans text from PDF documents (auto-fixes spacing issues).
*   **🔍 Semantic Search**: Uses `SentenceTransformers` (all-MiniLM-L6-v2) and FAISS for fast vector retrieval.
*   **🤖 Local LLM**: Integrated `google/flan-t5-base` for intelligent, instruction-following QA.
*   **🧠 Decision Simulation**: Simulates "What-if" scenarios with structured JSON output.
*   **⚡ Faster Inference**: Optimized for CPU execution.

## 🛠️ Tech Stack

*   **Backend**: FastAPI, Uvicorn
*   **Frontend**: Streamlit
*   **ML/AI**: HuggingFace Transformers, PyTorch, FAISS
*   **Containerization**: Docker & Docker Compose

---

## 💻 Installation & Usage

You can run this project either using **Docker** (Recommended) or **Locally**.

### Option 1: Docker (Easiest)
Ensure you have Docker Desktop installed.

1.  Clone the repository:
    ```bash
    git clone https://github.com/StartYourFork/enterprise-document-intelligence.git
    cd enterprise-document-intelligence
    ```
2.  Build and Run:
    ```bash
    docker-compose up --build
    ```
3.  Access the App:
    *   **Frontend**: [http://localhost:8501](http://localhost:8501)
    *   **Backend Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 2: Local Python Execution
Requires Python 3.10+.

1.  Create a virtual environment:
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```
2.  Install dependencies:
    ```bash
    pip install -r backend/requirements.txt
    pip install -r frontend/requirements.txt
    ```
3.  Run the Backend (in one terminal):
    ```bash
    uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
    ```
4.  Run the Frontend (in another terminal):
    ```bash
    streamlit run frontend/app.py
    ```

---

## 📂 Project Structure

```
├── backend/
│   ├── app/
│   │   ├── api/          # API Endpoints
│   │   ├── core/         # Config
│   │   ├── services/     # Logic (PDF, Vector Store, LLM)
│   │   └── main.py       # Entry point
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── app.py            # Streamlit UI
│   ├── Dockerfile
│   └── requirements.txt
├── docker-compose.yml
└── README.md
```
