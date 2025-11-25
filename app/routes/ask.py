from fastapi import APIRouter
from app.models.ask_models import AskRequest, AskResponse
from app.services.rag import ask_rag

router = APIRouter(prefix="/ask")

@router.post("/", response_model=AskResponse)
def ask_question(payload: AskRequest):
    answer = ask_rag(payload.question)
    return AskResponse(answer=answer)
