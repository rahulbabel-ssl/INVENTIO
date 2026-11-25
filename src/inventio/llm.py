from google import genai
from google.genai import types

from inventio.config import settings


def generate_response(prompt: str) -> str:
    """Send a text prompt to Gemini and return its response."""

    client = genai.Client(
        api_key=settings.gemini_api_key,
        http_options=types.HttpOptions(timeout=120000),
    )

    interaction = client.interactions.create(
        model=settings.gemini_model,
        input=prompt,
    )

    return interaction.output_text
