# VeriStack AI 🧠

![VeriStack Demo](demo.gif)

VeriStack AI is an advanced, autonomous Multi-Agent System designed for **Verified Technical Q&A and Fact-Checking**. It bypasses standard LLM hallucinations and knowledge cutoffs by actively researching the live web, breaking down information into atomic claims, and independently verifying each claim against authoritative sources before synthesizing a final answer.

## ✨ Features
- **Planner Agent**: Classifies the query (e.g., QA vs. Research) and dynamically dictates the pipeline execution steps.
- **Researcher Agent**: Fetches real-time web documents (using DuckDuckGo with exponential backoff) and optimizes search strings using LLM context.
- **Claim Extractor**: Dissects complex web content into distinct, atomic, and verifiable factual claims.
- **Verifier Agent**: The core truth-engine. Evaluates every atomic claim against the retrieved sources, assigning `verified`, `contradicted`, or `uncertain` statuses alongside the exact source URL.
- **Executor Agent**: Synthesizes the verified data into a final, highly accurate, and confidence-scored answer.
- **Glassmorphic UI**: A premium, real-time React/Vite frontend to visualize the autonomous reasoning pipeline.

## 🚀 Tech Stack
- **Backend**: FastAPI, Python 3.12, Google GenAI SDK (Gemini 1.5 Flash), Pydantic
- **Frontend**: React, Vite, Vanilla CSS
- **Tools**: DuckDuckGo Search (`ddgs`)

## 🛠️ Installation & Setup

### 1. Backend Setup
Navigate to the root directory and create a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set your Gemini API key:
```bash
export GEMINI_API_KEY="your_api_key_here"
```

Start the FastAPI server:
```bash
uvicorn backend.main:app --reload
```
The API will run on `http://127.0.0.1:8000`.

### 2. Frontend Setup
Open a new terminal tab and navigate to the frontend directory:
```bash
cd frontend
npm install
npm run dev
```
The React UI will run on `http://localhost:5173`. Open it in your browser to start verifying!

## 🧪 Testing
The backend features a fully mocked test suite (no API key required):
```bash
pytest -v tests/
```

## 📜 License
MIT License
