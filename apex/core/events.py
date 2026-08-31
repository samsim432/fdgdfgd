from dataclasses import dataclass
from enum import Enum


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


@dataclass
class CommandResult:
    success: bool
    message: str