
import math
from pint import UnitRegistry
from pint.errors import DimensionalityError, UndefinedUnitError

ureg = UnitRegistry()


def convert_unit(value: float, source_unit: str, target_unit: str) -> float:
    """Convert a value between compatible physical units."""

    if not math.isfinite(value):
        raise ValueError("Value must be finite.")

    try:
        quantity = value * ureg(source_unit)
        return float(quantity.to(target_unit).magnitude)
    except (DimensionalityError, UndefinedUnitError) as exc:
        raise ValueError(f"Invalid unit conversion: {exc}") from exc


def check_dimension(
    first_unit: str,
    second_unit: str,
) -> bool:
    """Check whether two units have compatible dimensions."""

    try:
        first = 1 * ureg(first_unit)
        second = 1 * ureg(second_unit)
        return first.dimensionality == second.dimensionality
    except UndefinedUnitError as exc:
        raise ValueError(f"Unknown unit: {exc}") from exc


def validate_equation(
    result_unit: str,
    expected_unit: str,
) -> bool:
    """Check whether an equation produces the expected dimension."""

    return check_dimension(result_unit, expected_unit)


def validate_quantity(value: float, unit: str) -> bool:
    """Check that a quantity has a finite value and valid unit."""

    if not math.isfinite(value):
        raise ValueError("Quantity must be finite.")

    try:
        ureg(unit)
        return True
    except UndefinedUnitError as exc:
        raise ValueError(f"Unknown unit: {exc}") from exc
