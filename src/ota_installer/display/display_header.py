# src/ota_installer/display/display_header.py
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from enum import Enum, StrEnum, auto
from subprocess import CompletedProcess, run
from typing import Self

from rich.control import Control

from ota_installer.style.decorator.figletizer import FontType

from ..log_setup import LogType
from ..style import decorator
from ..style.rich_colors import RichColors
from ..style.style_renderer import SEPARATOR
from ..versioning.version_config import SoftwareInfo

type DisplayDecorator = Callable[[Callable[[], str]], Callable[[], str]]


class DisplayStepError(Exception):
    pass


class DisplayType(Enum):
    VERBOSE = SoftwareInfo.display()
    CONCISE = SoftwareInfo.formatted()


class DisplayHeader(StrEnum):
    TITLE = auto()
    MOVE_CURSOR_UP = auto()
    SEPARATOR = auto()
    SUBTITLE = auto()


@dataclass(frozen=True)
class DisplayRenderer:
    """Render a display value with an optional decorator."""

    value: str
    decorator: DisplayDecorator | None = None

    def __call__(self) -> str:
        """Return the value processed by the decorator if available."""

        def provider() -> str:
            return self.value

        if self.decorator is None:
            return provider()

        callback: Callable = self.decorator(provider)
        return callback()


@dataclass(frozen=True, slots=True)
class DisplayStep:
    """Define one named step in a display pipeline."""

    name: DisplayHeader
    renderer: DisplayRenderer

    @decorator.OutputPrinter(suffix="")
    def run(self) -> str:
        """Render and print this display step."""
        return self.renderer()


HEADER_DISPLAY_STEPS: Sequence[DisplayStep] = (
    DisplayStep(
        name=DisplayHeader.TITLE,
        renderer=DisplayRenderer(
            value=f" {SoftwareInfo.TITLE.value}",
            decorator=decorator.StyledFigletPrinter(
                style=RichColors.BOLD_GREEN,
                font=FontType.SLANT,
            ),
        ),
    ),
    DisplayStep(
        name=DisplayHeader.MOVE_CURSOR_UP,
        renderer=DisplayRenderer(
            value=str(Control.move(y=-1)),
        ),
    ),
    DisplayStep(
        name=DisplayHeader.SEPARATOR,
        renderer=DisplayRenderer(
            value=f"{SEPARATOR()}> ",
            decorator=decorator.Colorizer(
                style=RichColors.BOLD_GREEN,
            ),
        ),
    ),
    DisplayStep(
        name=DisplayHeader.SUBTITLE,
        renderer=DisplayRenderer(
            value=f"{DisplayType.VERBOSE.value}\n\n",
            decorator=decorator.Colorizer(
                style=RichColors.YELLOW,
            ),
        ),
    ),
)


def process_display_steps(
    steps: Sequence[DisplayStep],
) -> None:
    """Process an ordered collection of display steps."""
    for step in steps:
        LogType.DEBUG.write(f"{step=}")
        if not isinstance(step, DisplayStep):
            LogType.ERROR.raise_error(
                DisplayStepError,
                f"Expected DisplayStep, received {type(step).__name__}.",
            )
        step.run()


@decorator.FooterWrapper(message="")
def process_header_display() -> None:
    """Process all header display steps."""
    process_display_steps(HEADER_DISPLAY_STEPS)


@dataclass(frozen=True, slots=True)
class DisplayHeaderPipeline:
    """Coordinate the header display pipeline."""

    steps: Sequence[DisplayStep] = HEADER_DISPLAY_STEPS

    def process_header(self) -> Self:
        """Process the complete display header."""
        LogType.DEBUG.write(f"{self.steps=}")
        process_display_steps(self.steps)
        return self


def clear_screen() -> None:
    """Clears the terminal screen."""
    if not execute_clear_command():
        LogType.ERROR.write("Failed to clear the screen.")


def execute_clear_command() -> CompletedProcess:
    from os import name

    """Executes the command to clear the terminal screen."""
    command = "cls" if name == "nt" else "clear"
    return run(command, check=True, text=True)


def main() -> None:
    """Render the application header."""
    DisplayHeaderPipeline().process_header()


if __name__ == "__main__":
    main()

# Signed off by Brian Sanford on 20260628
