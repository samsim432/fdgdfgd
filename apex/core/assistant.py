from apex.core.events import CommandResult
from apex.core.router import CommandRouter


class ApexAssistant:
    def __init__(self) -> None:
        self.router = CommandRouter()

    def process(self, text: str) -> CommandResult:
        command = self.router.route(text)

        if command.intent.value == "light_on":
            return CommandResult(
                success=True,
                message="I would turn the light on.",
            )

        if command.intent.value == "light_off":
            return CommandResult(
                success=True,
                message="I would turn the light off.",
            )

        if command.intent.value == "play_music":
            return CommandResult(
                success=True,
                message="I would play music.",
            )

        if command.intent.value == "get_news":
            return CommandResult(
                success=True,
                message="I would get the latest news.",
            )

        return CommandResult(
            success=False,
            message="I don't understand that command yet.",
        )