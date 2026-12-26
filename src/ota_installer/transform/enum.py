from enum import Enum


def enum_values_to_tuple(enum: type[Enum]) -> tuple[str, ...]:
    """Returns the keys of the enum class."""
    return tuple(member.value for member in enum)


# Signed off by Brian Sanford on 20261226
