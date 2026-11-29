from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from pydantic import BaseModel, ValidationError

from inventio.approval import ApprovalRecord, is_approved
from inventio.research_models import ToolRequest


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    description: str
    parameter_model: type[BaseModel]
    function: Callable[..., Any]
    requires_approval: bool = True


@dataclass
class ToolResult:
    tool_name: str
    success: bool
    output: Any = None
    error: str | None = None


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ToolDefinition] = {}

    def register(self, tool: ToolDefinition) -> None:
        if tool.name in self._tools:
            raise ValueError(f"Tool '{tool.name}' is already registered.")

        self._tools[tool.name] = tool

    def get(self, name: str) -> ToolDefinition:
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' is not registered.")

        return self._tools[name]

    def execute(
        self,
        request: ToolRequest,
        approval: ApprovalRecord | None = None,
    ) -> ToolResult:
        try:
            tool = self.get(request.tool_name)

            if tool.requires_approval:
                if approval is None or not is_approved(request, approval):
                    return ToolResult(
                        tool_name=request.tool_name,
                        success=False,
                        error="Valid human approval is required.",
                    )

            parameters = tool.parameter_model.model_validate(
                request.parameters
            )

            output = tool.function(**parameters.model_dump())

            return ToolResult(
                tool_name=request.tool_name,
                success=True,
                output=output,
            )

        except (KeyError, ValidationError, ValueError, TypeError) as exc:
            return ToolResult(
                tool_name=request.tool_name,
                success=False,
                error=str(exc),
            )
        except Exception:
            return ToolResult(
                tool_name=request.tool_name,
                success=False,
                error="Tool execution failed.",
            )
