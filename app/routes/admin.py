from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def admin_info():
    return {"message": "Admin route placeholder"}
