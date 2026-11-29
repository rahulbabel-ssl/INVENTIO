from inventio.approval import ApprovalDecision, request_approval
from inventio.default_tools import create_default_registry
from inventio.research_models import ToolRequest


def test_quadratic_tool_is_registered():
    registry = create_default_registry()

    tool = registry.get("solve_quadratic")

    assert tool.name == "solve_quadratic"
    assert tool.requires_approval is True


def test_quadratic_tool_executes_with_approval():
    registry = create_default_registry()

    request = ToolRequest(
        request_id="math-001",
        tool_name="solve_quadratic",
        parameters={"a": 1, "b": -5, "c": 6},
    )

    approval = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    result = registry.execute(request, approval)

    assert result.success is True
    assert result.output["discriminant"] == 1
    assert result.output["verified"] is True
    assert result.output["root_type"] == "two_real_roots"


def test_quadratic_tool_rejects_execution_without_approval():
    registry = create_default_registry()

    request = ToolRequest(
        request_id="math-002",
        tool_name="solve_quadratic",
        parameters={"a": 1, "b": -5, "c": 6},
    )

    result = registry.execute(request)

    assert result.success is False
    assert "approval" in result.error.lower()


def test_quadratic_tool_rejects_invalid_parameters():
    registry = create_default_registry()

    request = ToolRequest(
        request_id="math-003",
        tool_name="solve_quadratic",
        parameters={"a": 0, "b": 2, "c": 3},
    )

    approval = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    result = registry.execute(request, approval)

    assert result.success is False
    assert "cannot be zero" in result.error

