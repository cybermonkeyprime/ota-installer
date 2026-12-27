from enum import Enum


def enum_values_to_tuple(enum: type[Enum]) -> tuple[str, ...]:
    """Returns the keys of the enum class."""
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


def validate_enum_value(enum: type[Enum], field_name: str) -> type:
    """Validates field existence using a whitelist check."""
    if (key := field_name.upper()) not in enum._member_names_:
        raise AttributeError(
            f"Invalid field: '{field_name}'. "
            f"Allowed fields are: {', '.join(enum._member_names_)}"
        ) from None

    return enum[key].value


def validate_key_existance(enum: type[Enum], field_name: str) -> type:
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
