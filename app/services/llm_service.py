import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def generate_answer(question, context):
    prompt = f"""
You are an AI assistant that answers questions using the provided document context.

Rules:
- Answer using only the information in the context.
- Do not make up facts.
- If the answer is not available in the context, say:
  "The information is not available in the document."

Document Context:
{context}

User Question:
{question}

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]
