# src/ota_installer/image/magisk/magisk_image_info.py
from dataclasses import dataclass
from enum import Enum
from pathlib import Path


@dataclass(frozen=True, slots=True)
class MagiskImageContainer:
    """Represents a Magisk image with local and remote paths."""

    local_path: Path
    remote_path: Path


class MagiskImagePath(Enum):
    """Enumeration for Magisk image paths."""

    LOCAL_PATH = Path.home() / "Android" / "boot-images" / "magisk"
    REMOTE_PATH = Path("/sdcard") / "Download" / "magisk"

    @classmethod
    def to_path_container(cls) -> MagiskImageContainer:
        return MagiskImageContainer(
            local_path=cls.LOCAL_PATH.value,
            remote_path=cls.REMOTE_PATH.value,
        )

    @classmethod
    def to_tuple(cls) -> tuple[Path, ...]:
        return tuple(enum_member.value for enum_member in cls)

    @property
    def local_path(self) -> Path:
        """Returns the local path from the path container."""
        return self.to_path_container().local_path

    @property
    def remote_path(self) -> Path:
        """Returns the remote path from the path container."""
        return self.to_path_container().remote_path


# Signed off by Brian Sanford on 20260831
