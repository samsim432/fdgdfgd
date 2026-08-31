import subprocess
from typing import Any

from apex.tools.base import ApexTool, ToolResult


class ApplicationTool(ApexTool):
    name = "applications"
    description = (
        "Open, launch, quit, and check macOS applications."
    )

    # Common application names and their macOS bundle/application names.
    APP_ALIASES = {
        "chrome": "Google Chrome",
        "google chrome": "Google Chrome",
        "safari": "Safari",
        "firefox": "Firefox",
        "vscode": "Visual Studio Code",
        "vs code": "Visual Studio Code",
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
        "music": "Music",
        "photos": "Photos",
        "preview": "Preview",
        "safari": "Safari",
    }

    def _resolve_app(self, application: str) -> str:
        normalized = application.lower().strip()

        return self.APP_ALIASES.get(
            normalized,
            application.strip(),
        )

    def _is_running(self, application: str) -> bool:
        result = subprocess.run(
            [
                "pgrep",
                "-x",
                application,
            ],
            capture_output=True,
            text=True,
        )

        return result.returncode == 0

    def execute(
        self,
        action: str,
        application: str,
        **kwargs: Any,
    ) -> ToolResult:

        action = action.lower().strip()
        app = self._resolve_app(application)

        try:

            # ---------------------------------------------
            # OPEN
            # ---------------------------------------------

            if action in {"open", "launch", "start"}:

                subprocess.run(
                    [
                        "open",
                        "-a",
                        app,
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )

                return ToolResult(
                    success=True,
                    message=f"Opened {app}.",
                    data={
                        "application": app,
                        "action": "open",
                    },
                )

            # ---------------------------------------------
            # QUIT
            # ---------------------------------------------

            if action in {"close", "quit", "stop"}:

                if not self._is_running(app):
                    return ToolResult(
                        success=True,
                        message=f"{app} is not running.",
                    )

                subprocess.run(
                    [
                        "osascript",
                        "-e",
                        f'tell application "{app}" to quit',
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )

                return ToolResult(
                    success=True,
                    message=f"Closed {app}.",
                    data={
                        "application": app,
                        "action": "close",
                    },
                )

            # ---------------------------------------------
            # CHECK STATUS
            # ---------------------------------------------

            if action in {
                "check",
                "status",
                "is_running",
            }:

                running = self._is_running(app)

                if running:
                    message = f"{app} is running."
                else:
                    message = f"{app} is not running."

                return ToolResult(
                    success=True,
                    message=message,
                    data={
                        "application": app,
                        "running": running,
                    },
                )

            return ToolResult(
                success=False,
                message=(
                    f"I don't know how to "
                    f"{action} {app}."
                ),
            )

        except subprocess.CalledProcessError as exc:

            error = exc.stderr.strip()

            return ToolResult(
                success=False,
                message=(
                    f"I couldn't control {app}"
                    + (
                        f": {error}"
                        if error
                        else "."
                    )
                ),
            )

        except Exception as exc:

            return ToolResult(
                success=False,
                message=(
                    f"Application control failed: {exc}"
                ),
            )
