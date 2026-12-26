# src/ota_installer/directory/directory_type.py
from enum import StrEnum, auto


class DirectoryType(StrEnum):
    """Enumeration for directory types used in OTA installation."""

    STOCK = auto()
    MAGISK = auto()
    LOCAL = auto()
    REMOTE = auto()


# Signed off by Brian Sanford on 20261226
