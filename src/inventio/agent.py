from inventio.config import settings
from inventio.llm import generate_response
from inventio.logger import log_interaction


def run_agent(question: str) -> str:
    """Process a physics question and log the interaction."""

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    model = settings.gemini_model

    try:
        response = generate_response(question)

        log_interaction(
            question=question,
            model=model,
            status="success",
            response=response,
        )

        return response

    except Exception as exc:
        log_interaction(
            question=question,
            model=model,
            status="failure",
            error=str(exc),
        )
        raise
