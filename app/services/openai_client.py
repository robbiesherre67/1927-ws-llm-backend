print(">>> LOADING openai_client.py NOW <<<")

def openai_chat(system_prompt: str, context: str, question: str):
    print("DEBUG: openai_chat loaded OK — version 2")


import os
from openai import OpenAI

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

client = OpenAI(api_key=OPENAI_API_KEY)


# ---------------------------------------------------------
# Create embeddings using text-embedding-3-small (1536 dims)
# ---------------------------------------------------------
def embed_text(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


# ---------------------------------------------------------
# Chat completion wrapper (ALWAYS return a string)
# ---------------------------------------------------------
def openai_chat(system_prompt: str, context: str, question: str):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"CONTEXT:\n{context}\n\nQUESTION:\n{question}"}
    ]

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=messages,
        temperature=0
    )

    content = response.choices[0].message.content

    # 🟦 Normalize into a STRING (never a dict or list)
    if isinstance(content, dict):
        # If model returned JSON-style result
        if "answer" in content:
            return str(content["answer"])
        return json.dumps(content)

    if isinstance(content, list):
        # Rare case with message parts
        return " ".join(str(x) for x in content)

    return str(content)
