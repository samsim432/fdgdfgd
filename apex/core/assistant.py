import re
from typing import Any

from ollama import Client

from apex.core.events import CommandResult
from apex.tools.base import ApexTool
from apex.tools.registry import ToolRegistry


class ApexAssistant:
    def __init__(
        self,
        model: str = "qwen2.5:1.5b",
        host: str = "http://127.0.0.1:11434",
    ) -> None:
        self.model = model
        self.client = Client(host=host)
        self.registry = ToolRegistry()

        self.messages: list[dict[str, Any]] = [
            {
                "role": "system",
                "content": (
                    "You are Apex, a local Mac desktop voice assistant. "
                    "Be concise, natural and helpful. "
                    "Never claim to perform an action that was not performed."
                ),
            }
        ]

    def register_tool(self, tool: ApexTool) -> None:
        self.registry.register(tool)

    # ---------------------------------------------------------
    # DETERMINISTIC DEVICE COMMANDS
    # ---------------------------------------------------------

    def _handle_local_command(
        self,
        text: str,
    ) -> str | None:

        normalized = text.lower().strip()

        volume_tool = self.registry.get("volume")
        application_tool = self.registry.get("applications")

        if volume_tool is None:
            return None

        # GET VOLUME
        get_patterns = [
            "what is my current volume",
            "what's my current volume",
            "what is the current volume",
            "check the volume",
            "check volume",
            "current volume",
            "volume level",
        ]

        if any(pattern in normalized for pattern in get_patterns):
            result = volume_tool.execute(
                action="get"
            )
            return result.message

        # UNMUTE
        # Check this BEFORE mute because "unmute"
        # contains the word "mute".
        unmute_patterns = [
            "unmute",
            "unmute the volume",
            "unmute volume",
            "unmute the speaker",
            "unmute my speaker",
        ]

        if any(
            pattern in normalized
            for pattern in unmute_patterns
        ):
            result = volume_tool.execute(
                action="unmute"
            )
            return result.message

        # MUTE
        mute_patterns = [
            "mute",
            "mute the volume",
            "mute volume",
            "mute the speaker",
            "mute my speaker",
        ]

        if any(
            pattern in normalized
            for pattern in mute_patterns
        ):
            result = volume_tool.execute(
                action="mute"
            )
            return result.message

        # SET VOLUME
        set_patterns = [
            r"set (?:the )?volume (?:to )?(\d+)",
            r"volume (?:to )?(\d+)",
            r"change (?:the )?volume (?:to )?(\d+)",
            r"make (?:the )?volume (\d+)",
        ]

        for pattern in set_patterns:
            match = re.search(
                pattern,
                normalized,
            )

            if match:
                level = int(match.group(1))

                level = max(
                    0,
                    min(100, level),
                )

                result = volume_tool.execute(
                    action="set",
                    level=level,
                )

                return result.message

        # -------------------------------------------------
        # APPLICATION CONTROL
        # -------------------------------------------------

        if application_tool is not None:

            app_aliases = {
                "google chrome": "Google Chrome",
                "chrome": "Google Chrome",
                "safari": "Safari",
                "firefox": "Firefox",
                "vs code": "Visual Studio Code",
                "vscode": "Visual Studio Code",
                "visual studio code": "Visual Studio Code",
                "code": "Visual Studio Code",
                "terminal": "Terminal",
                "spotify": "Spotify",
                "finder": "Finder",
                "settings": "System Settings",
                "system settings": "System Settings",
                "calculator": "Calculator",
                "notes": "Notes",
                "calendar": "Calendar",
                "mail": "Mail",
                "messages": "Messages",
            }

            # Longest names first prevents
            # "chrome" matching inside "google chrome".
            app_names = sorted(
                app_aliases,
                key=len,
                reverse=True,
            )

            matched_app = None

            for alias in app_names:
                if alias in normalized:
                    matched_app = app_aliases[alias]
                    break

            if matched_app:

                if any(
                    phrase in normalized
                    for phrase in [
                        "open ",
                        "launch ",
                        "start ",
                    ]
                ):
                    result = application_tool.execute(
                        action="open",
                        application=matched_app,
                    )

                    return result.message

                if any(
                    phrase in normalized
                    for phrase in [
                        "close ",
                        "quit ",
                        "stop ",
                    ]
                ):
                    result = application_tool.execute(
                        action="close",
                        application=matched_app,
                    )

                    return result.message

                if any(
                    phrase in normalized
                    for phrase in [
                        "is running",
                        "running",
                        "status",
                    ]
                ):
                    result = application_tool.execute(
                        action="status",
                        application=matched_app,
                    )

                    return result.message

        return None

    # ---------------------------------------------------------
    # AI CHAT
    # ---------------------------------------------------------

    def _chat(
        self,
        text: str,
    ) -> str:

        self.messages.append(
            {
                "role": "user",
                "content": text,
            }
        )

        response = self.client.chat(
            model=self.model,
            messages=self.messages,
        )

        answer = (
            response["message"]["content"]
            .strip()
        )

        self.messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

        return answer

    # ---------------------------------------------------------
    # MAIN PROCESSOR
    # ---------------------------------------------------------

    def process(
        self,
        text: str,
    ) -> CommandResult:

        text = text.strip()

        if not text:
            return CommandResult(
                success=False,
                message="I didn't hear anything.",
            )

        try:

            # Device commands bypass the small LLM.
            local_result = self._handle_local_command(
                text
            )

            if local_result is not None:
                return CommandResult(
                    success=True,
                    message=local_result,
                )

            # Everything else goes to Qwen.
            answer = self._chat(text)

            return CommandResult(
                success=True,
                message=answer,
            )

        except Exception as exc:
            return CommandResult(
                success=False,
                message=(
                    f"I couldn't process that request: {exc}"
                ),
            )
