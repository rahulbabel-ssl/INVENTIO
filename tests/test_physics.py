import pytest

from inventio.physics import (
    calculate_net_force,
    calculate_weight,
    calculate_kinetic_energy,
    calculate_spring_force,
)


def test_calculate_net_force():
    assert calculate_net_force(10, 5) == 50


def test_calculate_weight():
    assert calculate_weight(2, 9.8) == pytest.approx(19.6)


def test_calculate_kinetic_energy():
    assert calculate_kinetic_energy(2, 3) == 9


def test_calculate_spring_force():
    assert calculate_spring_force(100, 0.05) == pytest.approx(-5)


def test_reject_zero_mass():
    with pytest.raises(ValueError):
        calculate_net_force(0, 5)


def test_reject_negative_mass():
    with pytest.raises(ValueError):
        calculate_weight(-2)


def test_reject_invalid_spring_constant():
    with pytest.raises(ValueError):
        calculate_spring_force(0, 0.05)


def test_reject_non_finite_values():
    with pytest.raises(ValueError):
        calculate_kinetic_energy(2, float("inf"))
