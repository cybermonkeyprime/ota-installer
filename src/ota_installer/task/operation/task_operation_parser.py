# task/operation/task_operation_parser.py
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum, IntEnum, StrEnum

from ...style import decorator
from ...style.rich_colors import RichColors


class TaskItemType(StrEnum):
    STYLE = RichColors.BOLD_GREEN


class TaskItemAspect(Enum):
    INDENT = 2
    STYLE = TaskItemType.STYLE


class TaskItemStyle(StrEnum):
    HEADER = TaskItemType.STYLE.value
    ASPECT = TaskItemType.STYLE.value
    DEFAULT = RichColors.BOLD_GREEN


class TaskItemIndent(IntEnum):
    HEADER = 1
    ASPECT = 2


colorized_indent_printer = decorator.ColorizedIndentPrinter(
    indent=TaskItemIndent.ASPECT.value,
    begin="",
    end="",
    style=TaskItemStyle.ASPECT.value,
)


@dataclass
class TaskItemParser:
    """Parser for task items with aspect and header display capabilities."""

    value: str
    constants: type[TaskItemAspect] = TaskItemAspect

    def show_pane(self) -> str:
        """Display the the task item pane."""

        def func() -> str:
            return f"{self.value}"

        decorated_func: Callable = colorized_indent_printer(func)
        return decorated_func()

    @decorator.ColorizedIndentPrinter(
        indent=TaskItemIndent.HEADER.value,
        end="",
        style=TaskItemStyle.HEADER.value,
    )
    def show_header(self) -> str:
        """Display the header of the task item."""
        return f"{self.value}"


# Signed off by Brian Sanford on 20260626
