from typing import Any

from apex.tools.base import ApexTool, ToolResult


class LightTool(ApexTool):
    name = "lights"
    description = "Control Bluetooth lights and bulbs."

    def execute(
        self,
        action: str,
        device: str | None = None,
        **kwargs: Any,
    ) -> ToolResult:

        if action == "on":
            return ToolResult(
                success=True,
                message=f"I would turn on {device or 'the light'}.",
            )

        if action == "off":
            return ToolResult(
                success=True,
                message=f"I would turn off {device or 'the light'}.",
            )

        return ToolResult(
            success=False,
            message="I don't know how to control that light.",
        )