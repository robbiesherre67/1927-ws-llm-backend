from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def embed_info():
    return {"message": "Embedding route placeholder"}
