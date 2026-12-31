# src/ota_installer/tasks/operations/task_operation_processor.py
from collections.abc import Callable
from dataclasses import dataclass, field
from enum import Enum, StrEnum, auto
from functools import partial
from typing import Never, Self

from ...style import decorator
from ...style.style_renderer import StyleRenderer
from ...transform.enum_behavior import build_base
from .shell_command_execution import ShellCommandExecutor
from .task_operation_invocation import (
    DefaultIndent,
    Indents,
    Styles,
)
from .task_operation_parser import TaskItemParser


class TaskOpsItemType(Enum):
    """Constants for task item types."""

    INDEX = int
    TITLE = str
    DESCRIPTION = str
    COMMENT = str
    REMINDER = str
    COMMAND_STRING = str

    @property
    def to_lower(self):
        return self.name.lower()


class TaskAspect(StrEnum):
    COMMAND = auto()
    DESCRIPTION = auto()

    @property
    def indent_printer(self) -> partial:
        return partial(
            decorator.ColorizedIndentPrinter,
            indent=Indents[self.name],
            style=Styles[self.name],
            end="",
        )


def indent_printer(member: str) -> partial:
    return partial(
        decorator.ColorizedIndentPrinter,
        indent=Indents[member],
        style=Styles[member],
        end="",
    )


TASK_INDENT = StyleRenderer(
    character="_",
    spacing=DefaultIndent.SPACING,
    interval=DefaultIndent.INTERVAL,
)


@dataclass(frozen=True, slots=True)
class TaskOpsFieldTypeValidater:
    enum: type[Enum] = TaskOpsItemType

    @property
    def enum_member_names(self) -> list[str]:
        return self.enum._member_names_

    def get_field_type(self, field_name: str) -> type:
        key: str = field_name.upper()
        return (
            self._raise_error(field_name) if not key else self.enum[key].value
        )

    def validate_field_value(self, field_name: str) -> type:
        key: str = field_name.upper()

        return (
            self._raise_error(field_name)
            if key not in self.enum_member_names
            else self.enum[key].value
        )

    def _raise_error(self, field_name) -> Never:
        raise AttributeError(
            f"Invalid field: '{field_name}'. "
            f"Allowed fields are: {', '.join(self.enum_member_names)}"
        ) from None


TaskOperationBase: type = build_base(
    "TaskOperationBase", TaskOpsItemType, field(init=False)
)


@dataclass
class TaskOperationProcessor[TaskOperationBase]:
    def __post_init__(self) -> None:
        for member in TaskOpsItemType:
            value = 0 if member == TaskOpsItemType.INDEX else ""
            object.__setattr__(self, member.name.lower(), value)

    @property
    def task_validation(self) -> TaskOpsFieldValidater:
        return TaskOpsFieldValidater(TaskOpsItemType)

    def set_item(self, field_name: str, value: object) -> Self:
        """Sets the value of a task field."""
        expected_type: type = self.task_validation.get_field_type(field_name)
        if not is_expected_type(value, expected_type):
            raise TypeError(
                f"Expected value of type {expected_type.__name__} for "
                f"'{field_name}', but got {type(value).__name__} instead."
            )
        setattr(self, field_name.lower(), value)
        return self

    def get_item(self, field_name: str) -> object:
        """Retrieves the value of a task field."""
        self.task_validation.validate_field_value(field_name)
        return getattr(self, field_name.lower(), None)

    def show_index_and_title(self) -> str:
        """Displays the index and title of the task."""
        return TaskItemParser(f"{self.index}. {self.title}:").show_header()

    @decorator.FooterWrapper()
    @TaskAspect.DESCRIPTION.indent_printer()
    def show_description(self) -> str:
        """Displays the description of the task."""
        return self.description

    @decorator.FooterWrapper()
    @TaskAspect.COMMAND.indent_printer()
    def show_command_string(self) -> str:
        """Displays the command string of the task."""
        return self.command_string

    def show_comment(self) -> str:
        """Displays the comment of the task."""
        return TaskItemParser(value=self.comment).show_pane()

    def show_reminder(self) -> str:
        """Displays the reminder of the task."""
        return TaskItemParser(value=self.reminder).show_pane()

    def execute_command_string(self) -> None:
        """Executes the command string associated with the task."""
        ShellCommandExecutor(self.command_string).execute()
        if getattr(self, "reminder", None):
            self.show_reminder()

    def execute_and_return_output(self, output_name) -> str:
        """Executes the command string and returns the output."""
        output = ShellCommandExecutor(
            self.command_string
        ).execute_and_return_output(output_name)
        return output or "No output"

    def run_with_output(self) -> None:
        """Runs the task and displays its output."""
        self.show_index_and_title()
        if getattr(self, "description", None):
            self.show_description()
        self.show_command_string()
        self.execute_command_string()


@dataclass(frozen=True, slots=True)
class TaskOpsFieldValidater:
    enum: type[Enum]

    @property
    def enum_member_names(self) -> list[str]:
        return self.enum._member_names_

    def get_field_type(self, field_name: str) -> type:
        key: str = field_name.upper()
        return (
            self._raise_error(field_name) if not key else self.enum[key].value
        )

    def validate_field_value(self, field_name: str) -> type:
        key: str = field_name.upper()

        return (
            self._raise_error(field_name)
            if key not in self.enum_member_names
            else self.enum[key].value
        )

    def _raise_error(self, field_name) -> Never:
        raise AttributeError(
            f"Invalid field: '{field_name}'. "
            f"Allowed fields are: {', '.join(self.enum_member_names)}"
        ) from None


def is_expected_type(value: object, expected_type: type) -> bool:
    return isinstance(value, expected_type)


def main() -> None:
    """Main entry point of the application."""
    pass


if __name__ == "__main__":
    main()
# Signed off by Brian Sanford on 20261225
