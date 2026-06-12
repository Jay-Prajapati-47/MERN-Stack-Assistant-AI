import httpx

from app.config import settings
from app.services.prompt_service import build_messages


class LLMError(Exception):
    pass


async def generate_answer(question: str) -> str:
    messages = build_messages(question)

    print("[llm] provider selected: groq")
    print(f"[llm] user question sent to model: {question}")

    return await _groq(messages)


async def _groq(messages: list[dict[str, str]]) -> str:
    if not settings.groq_api_key or settings.groq_api_key == "PASTE_YOUR_GROQ_API_KEY_HERE":
        raise LLMError("GROQ_API_KEY is missing. Paste your real Groq API key in backend/.env.")

    payload = {
        "model": settings.groq_model,
        "messages": messages,
        "temperature": 0.3,
        "max_tokens": 2000,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {settings.groq_api_key}"},
            json=payload,
        )

    if response.status_code >= 400:
        raise LLMError(f"Groq request failed: {response.text}")

    data = response.json()
    return data["choices"][0]["message"]["content"].strip()
