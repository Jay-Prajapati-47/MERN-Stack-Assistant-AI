from fastapi import HTTPException, status

from app.models import ChatRequest, ChatResponse
from app.services.llm_service import LLMError, generate_answer
from app.services.validation_service import sanitize_input, validate_question


async def chat_controller(payload: ChatRequest) -> ChatResponse:
    question = sanitize_input(payload.question)
    print(f"[chat] received question: {question}")

    validation = validate_question(question)
    print(f"[chat] validation result: is_valid={validation.is_valid}, message={validation.message}")

    if not validation.is_valid:
        print("[chat] LLM called: false")
        return ChatResponse(reply=validation.message or "")

    try:
        print("[chat] LLM called: true")
        reply = await generate_answer(question)
        print(f"[chat] LLM response: {reply}")
    except LLMError as exc:
        print(f"[chat] LLM error: {exc}")
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="AI service is unavailable. Please try again.",
        ) from exc

    return ChatResponse(reply=reply)
