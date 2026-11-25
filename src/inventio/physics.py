import math


def _validate_finite(name: str, value: float) -> None:
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number.")


def calculate_net_force(
    mass_kg: float,
    acceleration_m_s2: float,
) -> float:
    """Calculate net force using Newton's second law."""

    _validate_finite("Mass", mass_kg)
    _validate_finite("Acceleration", acceleration_m_s2)

    if mass_kg <= 0:
        raise ValueError("Mass must be greater than zero.")

    return mass_kg * acceleration_m_s2


def calculate_weight(
    mass_kg: float,
    gravity_m_s2: float = 9.80665,
) -> float:
    """Calculate weight using W = mg."""

    _validate_finite("Mass", mass_kg)
    _validate_finite("Gravity", gravity_m_s2)

    if mass_kg <= 0 or gravity_m_s2 < 0:
        raise ValueError("Mass must be positive and gravity non-negative.")

    return mass_kg * gravity_m_s2


def calculate_kinetic_energy(
    mass_kg: float,
    velocity_m_s: float,
) -> float:
    """Calculate kinetic energy using KE = 1/2 mv^2."""

    _validate_finite("Mass", mass_kg)
    _validate_finite("Velocity", velocity_m_s)

    if mass_kg <= 0:
        raise ValueError("Mass must be greater than zero.")

    return 0.5 * mass_kg * velocity_m_s**2


def calculate_spring_force(
    spring_constant_n_m: float,
    displacement_m: float,
) -> float:
    """Calculate signed restoring force using Hooke's law."""

    _validate_finite("Spring constant", spring_constant_n_m)
    _validate_finite("Displacement", displacement_m)

    if spring_constant_n_m <= 0:
        raise ValueError("Spring constant must be greater than zero.")

    return -spring_constant_n_m * displacement_m
