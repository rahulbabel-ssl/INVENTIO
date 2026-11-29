from pydantic import BaseModel, ConfigDict, Field

from inventio.math_tools import solve_quadratic
from inventio.tool_registry import ToolDefinition, ToolRegistry


class QuadraticParameters(BaseModel):
    model_config = ConfigDict(extra="forbid")

    a: float = Field(allow_inf_nan=False)
    b: float = Field(allow_inf_nan=False)
    c: float = Field(allow_inf_nan=False)


def create_default_registry() -> ToolRegistry:
    """Create INVENTIO's default allowlisted tool registry."""

    registry = ToolRegistry()

    registry.register(
        ToolDefinition(
            name="solve_quadratic",
            description="Solve and numerically verify a quadratic equation.",
            parameter_model=QuadraticParameters,
            function=solve_quadratic,
            requires_approval=True,
        )
    )

    return registry
