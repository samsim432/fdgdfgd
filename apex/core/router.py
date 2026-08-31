from apex.core.events import Command, Intent


class CommandRouter:
    def route(self, text: str) -> Command:
        normalized = text.lower().strip()

        if "turn on" in normalized and "light" in normalized:
            return Command(
                text=text,
                intent=Intent.LIGHT_ON,
            )

        if "turn off" in normalized and "light" in normalized:
            return Command(
                text=text,
                intent=Intent.LIGHT_OFF,
            )

        if "play" in normalized and (
            "music" in normalized or "song" in normalized
        ):
            return Command(
                text=text,
                intent=Intent.PLAY_MUSIC,
            )

        if "news" in normalized:
            return Command(
                text=text,
                intent=Intent.GET_NEWS,
            )

        return Command(
            text=text,
            intent=Intent.UNKNOWN,
        )