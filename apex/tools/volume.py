import subprocess
from typing import Any

from apex.tools.base import ApexTool, ToolResult


class VolumeTool(ApexTool):
    name = "volume"
    description = "Control the Mac speaker volume."

    def _run_osascript(self, script: str) -> str:
        result = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True,
            text=True,
            check=True,
        )

        return result.stdout.strip()

    def execute(
        self,
        action: str,
        level: int | None = None,
        **kwargs: Any,
    ) -> ToolResult:

        action = action.lower().strip()

        try:
            # -------------------------------------------------
            # GET
            # -------------------------------------------------

            if action == "get":
                output = self._run_osascript(
                    "output volume of (get volume settings)"
                )

                return ToolResult(
                    success=True,
                    message=f"Volume is {output} percent.",
                    data=int(output),
                )

            # -------------------------------------------------
            # SET
            # -------------------------------------------------

            if action == "set":
                if level is None:
                    return ToolResult(
                        success=False,
                        message="Please tell me the volume level.",
                    )

                level = max(
                    0,
                    min(100, int(level)),
                )

                self._run_osascript(
                    f"set volume output volume {level}"
                )

                return ToolResult(
                    success=True,
                    message=f"Volume set to {level} percent.",
                    data=level,
                )

            # -------------------------------------------------
            # MUTE
            # -------------------------------------------------

            if action == "mute":
                self._run_osascript(
                    "set volume with output muted"
                )

                return ToolResult(
                    success=True,
                    message="Volume muted.",
                )

            # -------------------------------------------------
            # UNMUTE
            # -------------------------------------------------

            if action == "unmute":
                self._run_osascript(
                    "set volume without output muted"
                )

                return ToolResult(
                    success=True,
                    message="Volume unmuted.",
                )

            return ToolResult(
                success=False,
                message=f"Unknown volume action: {action}",
            )

        except subprocess.CalledProcessError as exc:
            error = exc.stderr.strip()

            return ToolResult(
                success=False,
                message=(
                    f"I couldn't control the Mac volume"
                    + (f": {error}" if error else ".")
                ),
            )

        except Exception as exc:
            return ToolResult(
                success=False,
                message=f"Volume control failed: {exc}",
            )
