from apex.core.events import Command, Intent


class CommandRouter:
    """
    Kept for compatibility with the existing project structure.

    Natural-language understanding is now handled by the Ollama
    AI assistant instead of hard-coded keyword matching.
    """

    def route(self, text: str) -> Command:
        return Command(
            text=text,
            intent=Intent.UNKNOWN,
        )
