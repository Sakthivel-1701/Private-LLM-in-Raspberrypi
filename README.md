# 📚 Pi Document Chatbot (LLM on Raspberry Pi)

This project implements a **document-aware chatbot** running **locally on Raspberry Pi** using a quantized LLaMA model. It supports PDF ingestion, context-based Q&A, and real-time streaming responses in a clean web UI.

## ✨ Features
- Runs a quantized **TinyLLaMA GGUF** model on Raspberry Pi
- **Upload PDFs** → text is embedded with MiniLM and stored in ChromaDB
- **Ask questions** → chatbot answers using Retrieval-Augmented Generation (RAG)
- **Streaming output** → see tokens appear in real time
- Web UI with chat history, file upload, and resume-friendly design
- Fully offline, privacy-preserving

## 🛠 Tech Stack
- **Flask** (backend server + API)
- **llama.cpp / llama-cpp-python** (quantized LLaMA model)
- **SentenceTransformers** (MiniLM embeddings)
- **ChromaDB** (vector database)
- **HTML + CSS + JS** (chat-style UI)

## 🚀 Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/pi-llm-chatbot.git
cd pi-llm-chatbot


2. Create environment & install deps
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

Download model

Download a quantized TinyLLaMA model (e.g., tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf)
from Hugging Face
 and place it in:

models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf

Run the server
python app.py
