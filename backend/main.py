import shutil
import os 

from fastapi import (
    FastAPI, HTTPException, UploadFile, File)
from fastapi.middleware.cors import CORSMiddleware


from query import (
    ask, get_last_answer, get_history, clear_history
)
from schemas import ChatRequest, EvaluationRequest
from evaluation import evaluate_answers
from ingest import ingest_document, delete_document


app = FastAPI(
    title="Homework Assistant API",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials= True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "message": "Homework Assistant Running"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    
    answer = ask(request.question)
    return {"answer": answer}


@app.get("/answers")
def answers():

    return {
        "answer_key": get_last_answer()
    }


@app.get("/history")
def history():

    return get_history()


@app.delete("/history")
def delete_history():

    clear_history()
    return{
        "message": "History cleared"
    }


@app.post("/evaluate")
def evaluate(request: EvaluationRequest):
    
    answer_key = get_last_answer()

    if not answer_key:
        
        raise HTTPException(
            status_code=400,
            detail="Generate a quiz first"
        )
    
    feedback = evaluate_answers(
        answer_key,
        request.answers
    )

    return {
        "feedback": feedback
    }


@app.get("/pdfs")
def list_pdfs():

    files = [
        file 

        for file in os.listdir("data")

        if file.endswith(".pdf")

    ]

    return {
        "pdfs" : files
    }


@app.delete("/pdfs/{filename}")
def delete_pdf(filename: str):

    path = os.path.join(
        "data",filename
    )

    if not os.path.exists(path):
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )
    
    delete_document(filename)
    
    os.remove(path)

    return {
        "message": "Deleted successfully"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    path = os.path.join(
        "data", file.filename
    )

    with open(path, "wb") as buffer:
        shutil.copyfileobj(
            file.file, buffer
        )
    
    ingest_document(path)

    return {
        "message": "File uploaded successfully"
    }



