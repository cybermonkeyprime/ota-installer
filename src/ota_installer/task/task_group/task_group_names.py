# src/ota_installer/task_group/task_group_names.py
from enum import Enum, StrEnum, auto


class TaskGroupName(StrEnum):
    """Enumeration for task group names."""

    PREPARATION = auto()
    MIGRATION = auto()
    APPLICATION = auto()


def get_enum_members(cls: type[Enum]) -> tuple[str, ...]:
    """Returns the keys of the task groups."""
    return tuple(enum.value for enum in cls)


# Signed off by Brian Sanford on 20260903
