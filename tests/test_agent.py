import pytest

from inventio.agent import run_agent


def test_agent_returns_response(monkeypatch):
    """Verify that the agent returns the LLM response."""

    def mock_generate_response(question: str) -> str:
        return "Newton's second law is F = ma."

    monkeypatch.setattr(
        "inventio.agent.generate_response",
        mock_generate_response,
    )

    response = run_agent("Explain Newton's second law.")

    assert response == "Newton's second law is F = ma."


def test_agent_rejects_empty_question():
    """Verify that empty questions are rejected."""

    with pytest.raises(ValueError, match="Question cannot be empty"):
        run_agent("   ")


def test_agent_logs_success(monkeypatch):
    """Verify that successful interactions are logged."""

    import inventio.agent as agent

    logged_records = []

    def mock_generate_response(question: str) -> str:
        return "F = ma"

    def mock_log_interaction(**kwargs):
        logged_records.append(kwargs)

    monkeypatch.setattr(
        agent,
        "generate_response",
        mock_generate_response,
    )

    monkeypatch.setattr(
        agent,
        "log_interaction",
        mock_log_interaction,
    )

    response = agent.run_agent("Explain force.")

    assert response == "F = ma"
    assert len(logged_records) == 1
    assert logged_records[0]["status"] == "success"
    assert logged_records[0]["question"] == "Explain force."


def test_agent_logs_failure(monkeypatch):
    """Verify that failed interactions are logged and errors propagated."""

    import inventio.agent as agent

    logged_records = []

    def mock_generate_response(question: str) -> str:
        raise RuntimeError("Simulated API failure")

    def mock_log_interaction(**kwargs):
        logged_records.append(kwargs)

    monkeypatch.setattr(
        agent,
        "generate_response",
        mock_generate_response,
    )

    monkeypatch.setattr(
        agent,
        "log_interaction",
        mock_log_interaction,
    )

    with pytest.raises(RuntimeError, match="Simulated API failure"):
        agent.run_agent("Explain gravity.")

    assert len(logged_records) == 1
    assert logged_records[0]["status"] == "failure"
    assert logged_records[0]["error"] == "Simulated API failure"
