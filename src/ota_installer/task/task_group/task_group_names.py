# src/ota_installer/task_group/task_group_names.py
from enum import StrEnum, auto


class TaskGroupName(StrEnum):
    """Enumeration for task group names."""

    PREPARATION = auto()
    MIGRATION = auto()
    APPLICATION = auto()


# Signed off by Brian Sanford on 20260903
