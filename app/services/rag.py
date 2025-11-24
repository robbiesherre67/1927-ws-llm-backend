from app.services.supabase_client import supabase_query
from app.services.openai_client import openai_chat

def rag_pipeline(question: str) -> str:
    # Retrieve top-k relevant chunks
    docs = supabase_query(question, top_k=5)

    # Join chunks into a context block
    context = "\n\n".join([d["content"] for d in docs]) if docs else ""

    system_prompt = """
You are a strict factual assistant for questions about the 1927 World Series.
Rules:
- Only answer using the provided CONTEXT.
- If the answer is not in the context, say:
  'This information is not available in the 1927 World Series dataset.'
- Never guess.
- Never hallucinate.
"""

    # Get LLM answer
    answer = openai_chat(system_prompt, context, question)

    # IMPORTANT — must return a STRING, not a dict
    return answer
