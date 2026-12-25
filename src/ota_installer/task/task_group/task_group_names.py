# src/ota_installer/task_group/task_group_names.py
from enum import Enum, StrEnum, auto


class TaskGroupName(StrEnum):
    """Enumeration for task group names."""

    PREPARATION = auto()
    MIGRATION = auto()
    APPLICATION = auto()


def enum_values_to_tuple(enum: type[Enum]) -> tuple[str, ...]:
    """Returns the keys of the enum class."""
    return tuple(member.value for member in enum)


# Signed off by Brian Sanford on 20260903
