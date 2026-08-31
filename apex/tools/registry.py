from typing import Any

from apex.tools.base import ApexTool


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ApexTool] = {}

    def register(self, tool: ApexTool) -> None:
        self._tools[tool.name] = tool

    def get(self, name: str) -> ApexTool | None:
        return self._tools.get(name)

    def all(self) -> list[ApexTool]:
        return list(self._tools.values())

    def descriptions(self) -> list[dict[str, Any]]:
        return [
            {
                "name": tool.name,
                "description": tool.description,
            }
            for tool in self._tools.values()
        ]
