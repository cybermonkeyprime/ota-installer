# src/display/display_constants.py
from enum import Enum, StrEnum, auto

from ..versioning.version_config import SoftwareInfo


class DisplayType(Enum):
    VERBOSE = SoftwareInfo.display()
    CONCISE = SoftwareInfo.formatted()


class DisplayHeader(StrEnum):
    TITLE = auto()
    MOVE_CURSOR_UP = auto()
    SEPARATOR = auto()
    SUBTITLE = auto()


# Signed off by Brian Sanford on 20261226
