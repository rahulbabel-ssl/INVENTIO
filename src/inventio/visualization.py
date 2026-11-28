from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def plot_projectile_trajectory(
    simulation_result: dict,
    output_path: str | Path = "outputs/projectile_trajectory.png",
) -> Path:
    """Plot and save a projectile trajectory."""

    required_keys = {"x_m", "y_m"}

    if not required_keys.issubset(simulation_result):
        raise ValueError("Simulation result must contain x_m and y_m.")

    x = simulation_result["x_m"]
    y = simulation_result["y_m"]

    if len(x) == 0 or len(y) == 0 or len(x) != len(y):
        raise ValueError("Trajectory data must be non-empty and equal in length.")

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(10, 6))

    plt.plot(x, y, label="Projectile trajectory")

    plt.title("INVENTIO - Projectile Motion")
    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Vertical Height (m)")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig(destination, dpi=150)
    plt.close()

    return destination
