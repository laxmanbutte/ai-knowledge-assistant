from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pathlib import Path
import shutil

from app.services.rag_service import RAGService


app = FastAPI(
    title="AI Knowledge Assistant",
    description="RAG Based PDF Question Answering System",
    version="1.0.0"
)

# Project documents folder
DOCUMENTS_DIR = Path("documents")
DOCUMENTS_DIR.mkdir(exist_ok=True)

# Initialize RAG service
rag_service = RAGService()


# Request model for asking questions
class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Knowledge Assistant",
        "status": "Application Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = DOCUMENTS_DIR / Path(file.filename).name

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "filename": file.filename,
        "message": "PDF uploaded successfully",
        "saved_path": str(file_path)
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    answer = rag_service.ask(request.question)

    return {
        "question": request.question,
        "answer": answer
    }
