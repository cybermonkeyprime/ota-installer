# src/ota_installer/handler/version_handler.py
from dataclasses import dataclass, make_dataclass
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
    def to_tuple(cls) -> tuple:
        return tuple(
            (member.name.lower(), str | int, member.value)
            for member in SoftwareInfo
        )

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


SoftwareBase: type = (
    # Class that converts SoftwareInfo keys into object variables
    make_dataclass(
        cls_name="SoftwareBase",
        fields=SoftwareInfo.to_tuple(),
        slots=True,
    )
)


@dataclass(init=False)
class SoftwareRenderer(SoftwareBase):  # ty: ignore[unsupported-base]
    """Represents a software container with versioning information."""

    def fetch_version_stats(self) -> str:
        return f"{self.major_number}.{self.minor_number}.{self.patch_number}"

    def fetch_normal_display(self) -> str:
        """Returns the display string for the global software version."""
        return f"Build: {self.fetch_version_stats()}"

    def fetch_formatted_display(self) -> str:
        """
        Returns a formatted string with the title or display of the software
        version."""
        return f"{self.title} - {self.fetch_normal_display()}"


# Signed off by Brian Sanford on 20261214
