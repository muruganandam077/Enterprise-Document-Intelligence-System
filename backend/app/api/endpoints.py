from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from pydantic import BaseModel
from app.services.pdf_processor import PDFProcessor
from app.services.vector_store import vector_store
from app.services.llm_engine import llm_engine

router = APIRouter()
pdf_processor = PDFProcessor()

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    context: List[dict]

@router.post("/ingest")
async def ingest_document(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    text = await pdf_processor.extract_text(file)
    chunks = pdf_processor.chunk_text(text)
    vector_store.add_documents(chunks)
    
    return {"message": "Document processed", "chunks_count": len(chunks)}

@router.post("/query", response_model=QueryResponse)
async def query_document(request: QueryRequest):
    results = vector_store.search(request.question)
    context_text = "\n".join([r['text'] for r in results])
    
    answer = llm_engine.generate_answer(context_text, request.question)
    
    return {
        "answer": answer,
        "context": results
    }

class SimulationRequest(BaseModel):
    scenario: str

@router.post("/simulate")
async def simulate_reasoning(request: SimulationRequest):
    # Retrieve relevant context helper (simplified)
    # In a real what-if, we might query based on keywords in the scenario
    results = vector_store.search(request.scenario)
    context_text = "\n".join([r['text'] for r in results])
    
    decision_structure = llm_engine.generate_structured_decision(context_text, request.scenario)
    return decision_structure

