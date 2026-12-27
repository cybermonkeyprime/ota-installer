# src/ota_installer/task_group/task_group_director.py
from dataclasses import dataclass

from ...log_setup import LogType
from ...task.task_director import TaskDirector, TaskInvocation
from ...transform.enum_behavior import enum_values_to_tuple
from .task_group_names import TaskGroupName


@dataclass(frozen=True, slots=True)
class TaskGroupDirector:
    task_director: TaskDirector
    dispatcher: TaskInvocation
    task_group: str

    @property
    def valid_group(self) -> bool:
        """Validates task group rules."""
        group: str = self.task_group
        return bool(group) and self.dispatcher.contains(group)

    def execute(self) -> None:
        """Executes tasks based on the task group rules."""
        if self.valid_group:
            self.execute_single()
        else:
            self.execute_all()

    def execute_single(self) -> None:
        """Executes a single task if a task group is defined."""

        if not self.task_group:
            LogType.ERROR.raise_error(
                AttributeError, f"{self.task_group!r} does not exist!"
            )

        LogType.DEBUG.write(
            f"Executing single task for task group: {self.task_group}",
        )
        self.task_director.execute(self.task_group)

    def execute_all(self) -> None:
        """Executes all tasks defined in the task group keys."""
        for task_group_key in enum_values_to_tuple(enum=TaskGroupName):
            self.task_director.execute(task_group_key)


# Signed off by Brian Sanford on 20261225
