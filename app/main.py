import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# -----------------------------------------------------
# ABSOLUTE .env PATH LOADER — NEVER FAILS
# -----------------------------------------------------
# /backend/app/main.py → up to /backend → load .env
ENV_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),  # /backend/app
    "..",                                        # /backend
    ".env"                                       # /backend/.env
)

ENV_PATH = os.path.abspath(ENV_PATH)
load_dotenv(ENV_PATH)

print("\n================ ENV DEBUG ================")
print("ENV PATH:", ENV_PATH)
print("SUPABASE_URL:", os.getenv("SUPABASE_URL"))
print("SUPABASE_SERVICE_KEY:", "LOADED" if os.getenv("SUPABASE_SERVICE_KEY") else "MISSING")
print("OPENAI_API_KEY:", "LOADED" if os.getenv("OPENAI_API_KEY") else "MISSING")
print("==========================================\n")

# Routes must be imported AFTER env is loaded
from app.routes.ask import router as ask_router
from app.routes.embed import router as embed_router
from app.routes.admin import router as admin_router
from app.routes.test import router as test_router

app = FastAPI(title="1927 World Series LLM Backend")

# -----------------------------------------------------
# CORS
# -----------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # During dev — wide open
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------------------------------
# ROUTES
# -----------------------------------------------------

@app.get("/")
def root():
    return {
        "status": "Backend running",
        "SUPABASE_URL": os.getenv("SUPABASE_URL"),
        "SUPABASE_SERVICE_KEY_PRESENT": bool(os.getenv("SUPABASE_SERVICE_KEY")),
        "OPENAI_KEY_PRESENT": bool(os.getenv("OPENAI_API_KEY"))
    }

app.include_router(ask_router, prefix="/ask")
app.include_router(embed_router, prefix="/embed")
app.include_router(admin_router, prefix="/admin")
app.include_router(test_router)

