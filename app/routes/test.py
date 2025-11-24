from fastapi import APIRouter
from app.services.supabase_client import supabase

router = APIRouter()

@router.get("/test-supabase")
def test_supabase():
    try:
        # Simple call to verify Supabase connection
        response = supabase.table("documents").select("id").limit(1).execute()
        return {
            "status": "ok",
            "supabase_url": supabase.supabase_url,
            "test_query_success": True,
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }