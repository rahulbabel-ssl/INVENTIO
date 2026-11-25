import json

from inventio import logger


def test_logger_writes_valid_json(monkeypatch, tmp_path):
    """Verify that the logger writes a valid JSON record."""

    log_file = tmp_path / "agent_logs.jsonl"

    monkeypatch.setattr(logger, "LOG_DIRECTORY", tmp_path)
    monkeypatch.setattr(logger, "LOG_FILE", log_file)

    logger.log_interaction(
        question="Explain Newton's second law.",
        model="test-model",
        status="success",
        response="F = ma",
    )

    with log_file.open("r", encoding="utf-8") as file:
        record = json.loads(file.readline())

    assert record["question"] == "Explain Newton's second law."
    assert record["model"] == "test-model"
    assert record["status"] == "success"
    assert record["response"] == "F = ma"
    assert record["error"] is None
    assert "timestamp" in record


def test_logger_appends_multiple_records(monkeypatch, tmp_path):
    """Verify that new records do not overwrite existing records."""

    log_file = tmp_path / "agent_logs.jsonl"

    monkeypatch.setattr(logger, "LOG_DIRECTORY", tmp_path)
    monkeypatch.setattr(logger, "LOG_FILE", log_file)

    logger.log_interaction(
        question="Question one",
        model="test-model",
        status="success",
        response="Answer one",
    )

    logger.log_interaction(
        question="Question two",
        model="test-model",
        status="success",
        response="Answer two",
    )

    with log_file.open("r", encoding="utf-8") as file:
        records = [json.loads(line) for line in file]

    assert len(records) == 2
    assert records[0]["question"] == "Question one"
    assert records[1]["question"] == "Question two"
