
import pytest

from inventio.validation import (
    convert_unit,
    check_dimension,
    validate_equation,
    validate_quantity,
)


def test_convert_centimeters_to_meters():
    assert convert_unit(100, "cm", "m") == pytest.approx(1.0)


def test_convert_grams_to_kilograms():
    assert convert_unit(1000, "g", "kg") == pytest.approx(1.0)


def test_convert_kilometers_to_meters():
    assert convert_unit(2, "km", "m") == pytest.approx(2000.0)


def test_compatible_dimensions():
    assert check_dimension("kg*m/s^2", "N") is True


def test_incompatible_dimensions():
    assert check_dimension("m", "s") is False


def test_validate_force_equation():
    assert validate_equation("kg*m/s^2", "N") is True


def test_validate_quantity():
    assert validate_quantity(25, "V") is True


def test_reject_incompatible_conversion():
    with pytest.raises(ValueError):
        convert_unit(5, "m", "s")


def test_reject_unknown_unit():
    with pytest.raises(ValueError):
        validate_quantity(10, "unknown_unit_xyz")


def test_reject_non_finite_quantity():
    with pytest.raises(ValueError):
        validate_quantity(float("inf"), "m")


@pytest.mark.parametrize(
    "calculated_unit, expected_unit",
    [
        ("kg*m/s^2", "N"),          # Newton's second law
        ("kg*m/s^2", "N"),          # Weight
        ("kg*m^2/s^2", "J"),        # Kinetic energy
        ("N", "kg*m/s^2"),          # Hooke's law
    ],
)
def test_physics_formula_dimensions(calculated_unit, expected_unit):
    assert validate_equation(calculated_unit, expected_unit) is True

