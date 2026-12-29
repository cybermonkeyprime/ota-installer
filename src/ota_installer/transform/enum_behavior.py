from enum import Enum


def enum_values_to_tuple(enum: type[Enum]) -> tuple[str, ...]:
    """Returns the value of the enum class as a tuple."""
    return tuple(member.value for member in enum)


def enum_to_fields(
    enum_cls: type[Enum],
) -> tuple[tuple[str, type, object], ...]:
    """
    Converts enum members into (name, type, default) tuples for make_dataclass.
    """
    return tuple(
        (member.name.lower(), type(member.value), member.value)
        for member in enum_cls
    )


def validate_field_value(enum: type[Enum], field_name: str) -> type:
    """
    Validates field existence using a whitelist check.
    Raises AttributeError immediately on failure (Fail-Fast).
    """
    member_names = enum._member_names_
    if (key := field_name.upper()) not in member_names:
        raise AttributeError(
            f"Invalid field: '{field_name}'. "
            f"Allowed fields are: {', '.join(member_names)}"
        ) from None

    return enum[key].value


def get_field_value(enum: type[Enum], field_name: str) -> type:
    """
    Validates field existence using a whitelist check.
    Raises AttributeError immediately on failure (Fail-Fast).
    """
    if not (key := field_name.upper()):
        raise AttributeError(
            f"Invalid field: '{field_name}'. "
            f"Allowed fields are: {', '.join(enum._member_names_)}"
        ) from None
    return enum[key].value


def enum_to_dict(enum: type[Enum]) -> dict:
    return {
        name.lower(): member.value for name, member in enum.__members__.items()
    }


# Signed off by Brian Sanford on 20261226
