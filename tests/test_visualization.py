import numpy as np
import pytest

from inventio.simulation import simulate_projectile
from inventio.visualization import plot_projectile_trajectory


def test_projectile_plot_creates_png(tmp_path):
    result = simulate_projectile(20, 45)

    output_file = tmp_path / "trajectory.png"

    saved_path = plot_projectile_trajectory(result, output_file)

    assert saved_path.exists()
    assert saved_path.suffix == ".png"
    assert saved_path.stat().st_size > 0


def test_projectile_plot_creates_missing_directory(tmp_path):
    result = simulate_projectile(20, 45)

    output_file = tmp_path / "graphs" / "trajectory.png"

    saved_path = plot_projectile_trajectory(result, output_file)

    assert saved_path.exists()


def test_projectile_plot_rejects_missing_data(tmp_path):
    with pytest.raises(ValueError):
        plot_projectile_trajectory({}, tmp_path / "invalid.png")


def test_projectile_plot_rejects_empty_data(tmp_path):
    result = {
        "x_m": np.array([]),
        "y_m": np.array([]),
    }

    with pytest.raises(ValueError):
        plot_projectile_trajectory(result, tmp_path / "empty.png")


def test_projectile_plot_rejects_mismatched_data(tmp_path):
    result = {
        "x_m": np.array([0, 1, 2]),
        "y_m": np.array([0, 1]),
    }

    with pytest.raises(ValueError):
        plot_projectile_trajectory(result, tmp_path / "mismatch.png")
