# 🤖 RAG PDF Chatbot with Llama 3

Transform PDFs into an intelligent AI assistant.

This project implements a **Retrieval-Augmented Generation (RAG)** pipeline that enables users to chat with PDF documents using **Llama 3**, **LangChain**, and **FAISS**.

## ✨ What It Does

✅ Reads and processes PDF documents
✅ Splits content into semantic chunks
✅ Creates vector embeddings for efficient retrieval
✅ Stores embeddings in FAISS vector database
✅ Retrieves the most relevant document context
✅ Generates accurate answers using Llama 3 via Ollama

## 🛠 Tech Stack

* Python
* LangChain
* Llama 3 (Ollama)
* FAISS
* Hugging Face Embeddings
* PyPDF

## 🔄 Workflow

PDF → Chunking → Embeddings → FAISS → Retrieval → Llama 3 → Response

## 🚀 Getting Started

```bash
git clone <repository-url>
pip install -r requirements.txt
ollama pull llama3
python ingest.py
python app.py
```

## 💡 Sample Questions

* Summarize this document
* What are the key findings?
* Explain Chapter 2
* Extract important information

## 🎯 Key Learning Outcomes

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Semantic Search
* LLM Integration
* LangChain Workflows

⭐ If you found this project useful, consider starring the repository.

