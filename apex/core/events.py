from dataclasses import dataclass
from enum import Enum
from typing import Any


class Intent(str, Enum):
    UNKNOWN = "unknown"
    LIGHT_ON = "light_on"
    LIGHT_OFF = "light_off"
    PLAY_MUSIC = "play_music"
    GET_NEWS = "get_news"
    SYSTEM_COMMAND = "system_command"


@dataclass
class Command:
    text: str
    intent: Intent = Intent.UNKNOWN
    device: str | None = None
    parameters: dict[str, Any] | None = None


@dataclass
class CommandResult:
    success: bool
    message: str
    data: Any = None
