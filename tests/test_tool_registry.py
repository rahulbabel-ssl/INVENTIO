import pytest
from pydantic import BaseModel

from inventio.approval import ApprovalDecision, request_approval
from inventio.research_models import ToolRequest
from inventio.tool_registry import ToolDefinition, ToolRegistry


class AddParameters(BaseModel):
    a: float
    b: float


def add_numbers(a: float, b: float) -> float:
    return a + b


def create_registry():
    registry = ToolRegistry()

    registry.register(
        ToolDefinition(
            name="add_numbers",
            description="Add two numbers.",
            parameter_model=AddParameters,
            function=add_numbers,
            requires_approval=True,
        )
    )

    return registry


def test_registered_tool_executes_with_approval():
    registry = create_registry()

    request = ToolRequest(
        request_id="request-1",
        tool_name="add_numbers",
        parameters={"a": 10, "b": 5},
    )

    approval = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    result = registry.execute(request, approval)

    assert result.success
    assert result.output == 15


def test_tool_rejected_without_approval():
    registry = create_registry()

    request = ToolRequest(
        request_id="request-2",
        tool_name="add_numbers",
        parameters={"a": 10, "b": 5},
    )

    result = registry.execute(request)

    assert not result.success
    assert "approval" in result.error.lower()


def test_unregistered_tool_is_rejected():
    registry = create_registry()

    request = ToolRequest(
        request_id="request-3",
        tool_name="unknown_tool",
        parameters={},
    )

    result = registry.execute(request)

    assert not result.success
    assert "not registered" in result.error


def test_invalid_parameters_are_rejected():
    registry = create_registry()

    request = ToolRequest(
        request_id="request-4",
        tool_name="add_numbers",
        parameters={"a": "not-a-number", "b": 5},
    )

    approval = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    result = registry.execute(request, approval)

    assert not result.success
    assert result.error is not None


def test_duplicate_tool_registration_is_rejected():
    registry = create_registry()

    with pytest.raises(ValueError):
        registry.register(
            ToolDefinition(
                name="add_numbers",
                description="Duplicate tool.",
                parameter_model=AddParameters,
                function=add_numbers,
            )
        )
def test_request_cannot_bypass_tool_approval_requirement():
    registry = create_registry()

    request = ToolRequest(
        request_id="request-6",
        tool_name="add_numbers",
        parameters={"a": 10, "b": 5},
        requires_approval=False,
    )

    result = registry.execute(request)

    assert not result.success
    assert "approval" in result.error.lower()
