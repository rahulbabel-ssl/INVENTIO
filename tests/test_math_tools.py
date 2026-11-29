import json
import pytest

from inventio.math_tools import solve_quadratic


def test_two_distinct_real_roots():
    result = solve_quadratic(1, -5, 6)

    assert result["discriminant"] == 1
    assert result["root_type"] == "two_real_roots"
    assert result["roots"] == [3, 2]


def test_repeated_real_root():
    result = solve_quadratic(1, -4, 4)

    assert result["discriminant"] == 0
    assert result["root_type"] == "one_repeated_real_root"


def test_complex_roots():
    result = solve_quadratic(1, 0, 4)

    assert result["discriminant"] == -16
    assert result["root_type"] == "two_complex_roots"


def test_zero_a_coefficient_is_rejected():
    with pytest.raises(ValueError):
        solve_quadratic(0, 2, 3)


def test_non_finite_coefficient_is_rejected():
    with pytest.raises(ValueError):
        solve_quadratic(float("inf"), 2, 3)
def test_calculated_roots_have_small_residuals():
    result = solve_quadratic(1, -5, 6)

    assert all(
        residual < 1e-9
        for residual in result["residuals"]
    )


def test_successful_solution_is_verified():
    result = solve_quadratic(1, -5, 6)

    assert result["verified"] is True
def test_real_roots_are_json_compatible():
    result = solve_quadratic(1, -5, 6)

    assert result["roots"] == [3.0, 2.0]
    assert all(isinstance(root, float) for root in result["roots"])

    json.dumps(result)


def test_complex_roots_are_json_compatible():
    result = solve_quadratic(1, 0, 1)

    assert result["roots"] == [
        {"real": 0.0, "imaginary": 1.0},
        {"real": 0.0, "imaginary": -1.0},
    ]

    json.dumps(result)
