# src/ota_installer/handler/version_handler.py
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from enum import Enum


class SoftwareInfo(Enum):
    """Enumeration for software version constants."""

    TITLE = "OTA-Installer"
    MAJOR_NUMBER = 2026
    MINOR_NUMBER = 12
    PATCH_NUMBER = 14

    @classmethod
    def to_dict(cls) -> dict:
        return {
            name.lower(): member.value
            for name, member in cls.__members__.items()
        }

    @classmethod
    def render(cls) -> SoftwareRenderer:
        return SoftwareRenderer(**cls.to_dict())

    @classmethod
    def display(cls) -> str:
        return cls.render().fetch_normal_display()

    @classmethod
    def formatted(cls) -> str:
        return cls.render().fetch_formatted_display()

    @classmethod
    def version(cls) -> str:
        return cls.render().fetch_version_stats()


@dataclass(init=False)
class SoftwareBase(Mapping[str, str | int]):
    """Represents a software container with versioning information."""

    def __init__(self, **kwargs) -> None:
        self._software_info: dict[str, str | int] = SoftwareInfo.to_dict()

    def __setitem__(self, key: str, value: int) -> None:
        if key not in self._software_info:
            raise KeyError(f"'{key}' is not a valid field")

        if not isinstance(value, int):
            raise TypeError(
                f"Value for '{key}' must be an int, got {type(value).__name__}"
            )

        self._software_info[key] = value

    def __getitem__(self, key: str) -> str | int:
        if key not in self._software_info:
            raise KeyError(key)

        return self._software_info[key]

    def __iter__(self) -> Iterator[str]:
        return iter(self._software_info)

    def __len__(self) -> int:
        return len(self._software_info)


@dataclass(init=False)
class SoftwareRenderer(SoftwareBase):
    """Represents a software container with versioning information."""

    def fetch_version_stats(self) -> str:
        return (
            f"{self._software_info['major_number']}."
            f"{self._software_info['minor_number']}."
            f"{self._software_info['patch_number']}"
        )

    def fetch_normal_display(self) -> str:
        """Returns the display string for the global software version."""
        return f"Build: {self.fetch_version_stats()}"

    def fetch_formatted_display(self) -> str:
        """
        Returns a formatted string with the title or display of the software
        version."""
        si: dict[str, str | int] = self._software_info
        return f"{si['title']} - {self.fetch_normal_display()}"


# Signed off by Brian Sanford on 20260917
