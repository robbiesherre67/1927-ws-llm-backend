from fastapi import APIRouter
from app.models.schemas import AskRequest, AskResponse
from app.services.rag import rag_pipeline

router = APIRouter()

@router.post("/", response_model=AskResponse)
def ask_question(payload: AskRequest):
    answer = rag_pipeline(payload.question)
    return AskResponse(answer=answer)
