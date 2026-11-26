
import math
import numpy as np


def simulate_projectile(
    initial_velocity_m_s: float,
    launch_angle_deg: float,
    gravity_m_s2: float = 9.80665,
    time_step_s: float = 0.01,
) -> dict:
    """
    Simulate ideal projectile motion.

    Assumptions:
    - No air resistance.
    - Launch and landing heights are equal.
    - Gravity is constant.
    """

    values = [
        initial_velocity_m_s,
        launch_angle_deg,
        gravity_m_s2,
        time_step_s,
    ]

    if not all(math.isfinite(value) for value in values):
        raise ValueError("All inputs must be finite numbers.")

    if initial_velocity_m_s <= 0:
        raise ValueError("Initial velocity must be greater than zero.")

    if not 0 < launch_angle_deg < 90:
        raise ValueError("Launch angle must be between 0 and 90 degrees.")

    if gravity_m_s2 <= 0:
        raise ValueError("Gravity must be greater than zero.")

    if time_step_s <= 0:
        raise ValueError("Time step must be greater than zero.")

    angle_rad = math.radians(launch_angle_deg)

    vx = initial_velocity_m_s * math.cos(angle_rad)
    vy = initial_velocity_m_s * math.sin(angle_rad)

    time_of_flight = 2 * vy / gravity_m_s2
    maximum_height = vy**2 / (2 * gravity_m_s2)
    horizontal_range = vx * time_of_flight

    time = np.arange(
        0,
        time_of_flight,
        time_step_s,
    )

    if time.size == 0 or time[-1] < time_of_flight:
        time = np.append(time, time_of_flight)

    x = vx * time
    y = vy * time - 0.5 * gravity_m_s2 * time**2

    y[-1] = 0.0

    return {
        "time_of_flight_s": time_of_flight,
        "maximum_height_m": maximum_height,
        "horizontal_range_m": horizontal_range,
        "time_s": time,
        "x_m": x,
        "y_m": y,
    }
