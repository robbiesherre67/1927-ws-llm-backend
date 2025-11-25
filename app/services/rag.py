from app.services.supabase_client import supabase
from app.services.openai_client import embed_text, chat_complete

SYSTEM_PROMPT = """
You are a historian of the 1927 World Series.
Only answer using retrieved context. If the context does not contain the answer, say so.
"""

def ask_rag(question: str) -> str:
    q_emb = embed_text(question)

    matches = (
        supabase.rpc("match_documents", {
            "query_embedding": q_emb,
            "match_count": 5
        })
        .execute()
    )

    docs = matches.data or []

    context = "\n".join([d["content"] for d in docs])

    final_answer = chat_complete(SYSTEM_PROMPT, context, question)

    return final_answer
