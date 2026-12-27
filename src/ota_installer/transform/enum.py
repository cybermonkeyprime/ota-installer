from enum import Enum


def enum_values_to_tuple(enum: type[Enum]) -> tuple[str, ...]:
    """Returns the keys of the enum class."""
    return tuple(member.value for member in enum)


def validate_enum_value(enum: type[Enum], field_name: str) -> type:
    """Validates field existence using a whitelist check."""
    if (key := field_name.upper()) not in enum._member_names_:
        raise AttributeError(
            f"Invalid field: '{field_name}'. "
            f"Allowed fields are: {', '.join(enum._member_names_)}"
        ) from None

    return enum[key].value


# Signed off by Brian Sanford on 20261226
