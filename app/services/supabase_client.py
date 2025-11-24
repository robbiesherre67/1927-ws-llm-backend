import os
from supabase import create_client
from dotenv import load_dotenv
from app.services.openai_client import embed_text

load_dotenv("backend/.env")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def supabase_query(query: str, top_k: int = 5):
    """Semantic search with pgvector using match_documents RPC.
       Returns: chunk content, id, document id, similarity score.
    """

    # Create embedding
    query_embedding = embed_text(query)

    # RPC call
    response = supabase.rpc(
        "match_documents",
        {
            "query_embedding": query_embedding,
            "match_count": top_k
        }
    ).execute()

    if not response.data:
        return []

    # Expected output per row:
    # { id, content, similarity, document_id, filename }
    return response.data
