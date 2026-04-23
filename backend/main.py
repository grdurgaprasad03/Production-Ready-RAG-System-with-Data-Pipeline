from fastapi import FastAPI
from pydantic import BaseModel
from backend.services.rag_service import query_rag
from backend.services.ingestion_service import ingest_documents

app = FastAPI(title="RAG System API")

# -----------------------------
# Request Models
# -----------------------------
class QueryRequest(BaseModel):
    question: str

class IngestRequest(BaseModel):
    folder_path: str


# -----------------------------
# Routes
# -----------------------------
@app.get("/")
def root():
    return {"message": "RAG API is running"}

@app.post("/query")
def query_endpoint(request: QueryRequest):
    answer = query_rag(request.question)
    return {"answer": answer}

@app.post("/ingest")
def ingest_endpoint(request: IngestRequest):
    ingest_documents(request.folder_path)
    return {"status": "Ingestion started"}