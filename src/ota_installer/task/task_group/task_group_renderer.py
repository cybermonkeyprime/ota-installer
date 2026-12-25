# src/ota_installer/task_group/task_group_renderer.py

from collections.abc import Callable
from dataclasses import dataclass

from ...log_setup import LogType
from .task_group_names import TaskGroupName
from .task_group_pipeline import (
    APPLICATION,
    MIGRATION,
    PREPARATION,
    Pipeline,
)


@dataclass(slots=True)
class TaskGroupRenderer:
    pipeline: Pipeline
    task_name: str

    def __call__(self) -> tuple[str, ...]:
        from ...style import decorator

        task_name = f"{self.task_name.capitalize()} Task"

        LogType.DEBUG.write(
            f"Rendering task group confirmation: {task_name}",
        )

        def result() -> tuple[str, ...]:
            return tuple(step.name for step in self.pipeline.steps)

        @decorator.PaddedFooterWrapper()
        def execute_pipeline() -> tuple[str, ...]:
            decorated_function: Callable = decorator.ConfirmationPrompt(
                char=" ",
                comment=f"perform the {task_name}s",
            )(result)

            return decorated_function()

        return execute_pipeline()


TASK_GROUPS: dict[str, TaskGroupRenderer] = {
    TaskGroupName.PREPARATION: TaskGroupRenderer(
        pipeline=PREPARATION, task_name=TaskGroupName.PREPARATION
    ),
    TaskGroupName.MIGRATION: TaskGroupRenderer(
        pipeline=MIGRATION, task_name=TaskGroupName.MIGRATION
    ),
    TaskGroupName.APPLICATION: TaskGroupRenderer(
        pipeline=APPLICATION, task_name=TaskGroupName.APPLICATION
    ),
}
