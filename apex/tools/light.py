from typing import Any

from apex.tools.base import ApexTool, ToolResult


class LightTool(ApexTool):
    name = "lights"
    description = "Control smart lights. Actions: on and off."

    def execute(
        self,
        action: str,
        device: str | None = None,
        **kwargs: Any,
    ) -> ToolResult:

        action = action.lower().strip()

        if action == "on":
            target = device or "the light"
            return ToolResult(
                success=True,
                message=f"Turning on {target}.",
            )

        if action == "off":
            target = device or "the light"
            return ToolResult(
                success=True,
                message=f"Turning off {target}.",
            )

        return ToolResult(
            success=False,
            message=f"I can't perform the light action '{action}'.",
        )
