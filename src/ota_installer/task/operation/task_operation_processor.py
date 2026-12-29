# src/ota_installer/tasks/operations/task_operation_processor.py
from dataclasses import dataclass, field
from enum import StrEnum, auto
from functools import partial
from typing import Self

from ...style import decorator
from ...style.style_renderer import StyleRenderer
from ...transform.enum_behavior import (
    get_field_value,
    validate_field_value,
)
from .shell_command_execution import ShellCommandExecutor
from .task_operation_invocation import (
    DefaultIndent,
    Indents,
    Styles,
    TaskOpsItemType,
)
from .task_operation_parser import TaskItemParser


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


TASK_INDENT = StyleRenderer(
    character="_",
    spacing=DefaultIndent.SPACING,
    interval=DefaultIndent.INTERVAL,
)


@dataclass
class TaskOperationProcessor:
    index: int = field(init=False)
    title: str = field(init=False)
    description: str = field(init=False)
    comment: str = field(init=False)
    reminder: str = field(init=False)
    command_string: str = field(init=False)

    def set_item(self, field_name: str, value: object) -> Self:
        """Sets the value of a task field."""
        expected_type: type = get_field_value(TaskOpsItemType, field_name)
        if not isinstance(value, expected_type):
            raise TypeError(
                f"Expected value of type {expected_type.__name__} for "
                f"'{field_name}', but got {type(value).__name__} instead."
            )
        setattr(self, field_name.lower(), value)
        return self

    def get_item(self, field_name: str) -> object:
        """Retrieves the value of a task field."""
        validate_field_value(TaskOpsItemType, field_name)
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
        return TaskItemParser(value=self.comment).show_aspect()

    def show_reminder(self) -> str:
        """Displays the reminder of the task."""
        return TaskItemParser(value=self.reminder).show_aspect()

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


def main() -> None:
    """Main entry point of the application."""
    pass


if __name__ == "__main__":
    main()
# Signed off by Brian Sanford on 20261225
