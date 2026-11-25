import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


LOG_DIRECTORY = Path("logs")
LOG_FILE = LOG_DIRECTORY / "agent_logs.jsonl"


def log_interaction(
    question: str,
    model: str,
    status: str,
    response: str | None = None,
    error: str | None = None,
) -> None:
    """Save one agent interaction as a JSON Lines record."""

    LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

    record: dict[str, Any] = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "question": question,
        "model": model,
        "status": status,
        "response": response,
        "error": error,
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")
