
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ResearchDomain(str, Enum):
    MATHEMATICS = "mathematics"
    PHYSICS = "physics"


class ResearchStatus(str, Enum):
    PROPOSED = "proposed"
    APPROVED = "approved"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    REJECTED = "rejected"


class VerificationStatus(str, Enum):
    NOT_VERIFIED = "not_verified"
    VERIFIED = "verified"
    PARTIALLY_VERIFIED = "partially_verified"
    FAILED = "failed"


class ResearchQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question_id: str = Field(default_factory=lambda: str(uuid4()))
    question: str = Field(min_length=5, max_length=2000)
    domain: ResearchDomain
    context: str | None = Field(default=None, max_length=5000)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class ResearchTask(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task_id: str = Field(default_factory=lambda: str(uuid4()))
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5, max_length=2000)
    status: ResearchStatus = ResearchStatus.PROPOSED
    dependencies: list[str] = Field(default_factory=list)


class ToolRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    request_id: str = Field(default_factory=lambda: str(uuid4()))
    tool_name: str = Field(min_length=1, max_length=100)
    parameters: dict[str, Any] = Field(default_factory=dict)
    requires_approval: bool = True


class Evidence(BaseModel):
    model_config = ConfigDict(extra="forbid")

    evidence_id: str = Field(default_factory=lambda: str(uuid4()))
    source: str = Field(min_length=1, max_length=1000)
    description: str = Field(min_length=1, max_length=2000)
    evidence_type: str = Field(min_length=1, max_length=100)
    supports_claim: str | None = Field(default=None, max_length=2000)


class VerificationResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    verification_id: str = Field(default_factory=lambda: str(uuid4()))
    status: VerificationStatus = VerificationStatus.NOT_VERIFIED
    method: str = Field(min_length=1, max_length=200)
    details: str = Field(min_length=1, max_length=3000)
    verified_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class ResearchPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    plan_id: str = Field(default_factory=lambda: str(uuid4()))
    research_question: ResearchQuestion
    objective: str = Field(min_length=5, max_length=2000)
    tasks: list[ResearchTask] = Field(min_length=1, max_length=50)
    proposed_tools: list[ToolRequest] = Field(default_factory=list)
    evidence: list[Evidence] = Field(default_factory=list)
    verification_results: list[VerificationResult] = Field(
        default_factory=list
    )
    status: ResearchStatus = ResearchStatus.PROPOSED
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
