
import math
import pytest

from inventio.simulation import simulate_projectile


def test_projectile_flight_time():
    result = simulate_projectile(20, 45)

    expected = 2 * 20 * math.sin(math.radians(45)) / 9.80665

    assert result["time_of_flight_s"] == pytest.approx(expected)


def test_projectile_maximum_height():
    result = simulate_projectile(20, 45)

    expected = (20 * math.sin(math.radians(45))) ** 2 / (2 * 9.80665)

    assert result["maximum_height_m"] == pytest.approx(expected)


def test_projectile_horizontal_range():
    result = simulate_projectile(20, 45)

    expected = (20**2 * math.sin(math.radians(90))) / 9.80665

    assert result["horizontal_range_m"] == pytest.approx(expected)


def test_projectile_starts_at_origin():
    result = simulate_projectile(20, 45)

    assert result["x_m"][0] == pytest.approx(0)
    assert result["y_m"][0] == pytest.approx(0)


def test_projectile_lands_at_ground():
    result = simulate_projectile(20, 45)

    assert result["y_m"][-1] == pytest.approx(0)


def test_projectile_rejects_zero_velocity():
    with pytest.raises(ValueError):
        simulate_projectile(0, 45)


def test_projectile_rejects_invalid_angle():
    with pytest.raises(ValueError):
        simulate_projectile(20, 100)


def test_projectile_rejects_negative_gravity():
    with pytest.raises(ValueError):
        simulate_projectile(20, 45, gravity_m_s2=-9.8)


def test_projectile_rejects_invalid_time_step():
    with pytest.raises(ValueError):
        simulate_projectile(20, 45, time_step_s=0)


def test_projectile_rejects_non_finite_input():
    with pytest.raises(ValueError):
        simulate_projectile(float("inf"), 45)

