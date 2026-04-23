# Production-Ready RAG System with Data Pipeline

A production-ready Retrieval-Augmented Generation (RAG) system built using FastAPI, LangChain, FAISS, and Ollama. It supports PDF ingestion, semantic search, and local LLM-based question answering with an automated data pipeline using Apache Airflow.

## 🚀 Features
- PDF document ingestion and chunking
- Vector storage using FAISS
- HuggingFace embeddings for semantic search
- Local LLM responses using Ollama (phi3/mistral)
- REST API with FastAPI
- Automated ingestion pipeline using Apache Airflow

## 🏗️ Tech Stack
- FastAPI  
- LangChain  
- FAISS  
- HuggingFace Transformers  
- Ollama (local LLM)  
- Apache Airflow  

## 📂 Project Structure
```

backend/
├── main.py
├── services/
│ ├── rag_service.py
│ ├── ingestion_service.py
airflow/
└── dag_rag_pipeline.py
vector_store/
│ ├── index.faiss
│ ├── index.pkl
.env
