from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_pipeline import ask_question, process_handbook
import os

app = FastAPI(title="RAG AI Assistant API")

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str
    source: str

@app.on_event("startup")
def startup_event():
    # Attempt to process the handbook on startup to make sure Vector DB is ready
    if not os.path.exists("chroma_db") and os.path.exists("handbook.pdf"):
        print("Vector database not found. Processing handbook...")
        try:
            process_handbook()
            print("Handbook processed successfully.")
        except Exception as e:
            print(f"Error processing handbook: {e}")

@app.post("/ask", response_model=AskResponse)
def ask_endpoint(req: AskRequest):
    if not req.question or req.question.strip() == "":
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    
    try:
        result = ask_question(req.question)
        return AskResponse(answer=result["answer"], source=result["source"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
