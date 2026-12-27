# src/ota_installer/image/boot/boot_image_dispatcher.py
from dataclasses import dataclass, field
from enum import Enum, StrEnum

from ...dispatcher.dispatcher_template import DispatcherTemplate
from ...dispatcher.dispatcher_type import DispatcherType
from ...plugin.plugin_registry import Plugin


class BootImageType(StrEnum):
    TOKAY = "init_boot"
    SHIBA = "init_boot"
    DEFAULT = "init_boot"


@Plugin.DISPATCHER.register(name=DispatcherType.IMAGE.value)
@dataclass
class ImageTypeDispatcher(DispatcherTemplate):
    obj: type = field(default_factory=lambda: type)

    def get_key(self, key: str) -> str:
        """Normalizes the provided key and returns the corresponding image
        type value.
        """
        return validate_key(BootImageType, key)


def validate_key(enum: type[Enum], key: str) -> str:
    """Normalizes the provided key and returns the corresponding image
    type value.
    """
    normalized_key: str = get_normalize_key(key).upper()
    return enum.__members__.get(normalized_key, enum["DEFAULT"]).value


def get_normalize_key(key: str) -> str:
    """Normalize dictionary keys for consistent dispatcher behavior."""
    return key.lower().strip()


# Signed off by Brian Sanford on 20261226
