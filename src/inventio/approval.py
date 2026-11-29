from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json

from inventio.research_models import ToolRequest


class ApprovalDecision(str, Enum):
    APPROVED = "approved"
    REJECTED = "rejected"


@dataclass(frozen=True)
class ApprovalRecord:
    request_id: str
    request_fingerprint: str
    decision: ApprovalDecision
    decided_at: datetime


def _fingerprint(request: ToolRequest) -> str:
    """Create a stable fingerprint of a tool request."""
    payload = request.model_dump(mode="json")
    canonical = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def request_approval(
    request: ToolRequest,
    decision: ApprovalDecision,
) -> ApprovalRecord:
    """Record a human decision for one exact tool request."""
    if not isinstance(decision, ApprovalDecision):
        raise ValueError("A valid approval decision is required.")

    return ApprovalRecord(
        request_id=request.request_id,
        request_fingerprint=_fingerprint(request),
        decision=decision,
        decided_at=datetime.now(timezone.utc),
    )


def is_approved(
    request: ToolRequest,
    record: ApprovalRecord,
) -> bool:
    """Check that approval matches the exact current request."""
    return (
        record.request_id == request.request_id
        and record.request_fingerprint == _fingerprint(request)
        and record.decision == ApprovalDecision.APPROVED
    )
