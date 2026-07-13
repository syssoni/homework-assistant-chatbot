from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str

class EvaluationRequest(BaseModel):
    answers: str