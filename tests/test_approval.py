import pytest

from inventio.approval import (
    ApprovalDecision,
    is_approved,
    request_approval,
)
from inventio.research_models import ToolRequest


def create_request():
    return ToolRequest(
        request_id="request-1",
        tool_name="calculate_force",
        parameters={"mass": 10, "acceleration": 5},
    )


def test_approved_request_is_accepted():
    request = create_request()

    record = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    assert is_approved(request, record)


def test_rejected_request_is_not_accepted():
    request = create_request()

    record = request_approval(
        request,
        ApprovalDecision.REJECTED,
    )

    assert not is_approved(request, record)


def test_modified_parameters_invalidate_approval():
    request = create_request()

    record = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    modified_request = request.model_copy(
        update={"parameters": {"mass": 10, "acceleration": 50}}
    )

    assert not is_approved(modified_request, record)


def test_different_request_id_invalidates_approval():
    request = create_request()

    record = request_approval(
        request,
        ApprovalDecision.APPROVED,
    )

    different_request = request.model_copy(
        update={"request_id": "request-2"}
    )

    assert not is_approved(different_request, record)


def test_invalid_decision_is_rejected():
    request = create_request()

    with pytest.raises(ValueError):
        request_approval(request, "maybe")
