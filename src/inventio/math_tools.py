import math
import cmath


def solve_quadratic(a: float, b: float, c: float) -> dict:
    """Solve and numerically verify ax² + bx + c = 0."""

    coefficients = (a, b, c)

    if not all(math.isfinite(value) for value in coefficients):
        raise ValueError("Coefficients must be finite numbers.")

    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero.")

    discriminant = b**2 - 4 * a * c
    sqrt_discriminant = cmath.sqrt(discriminant)

    complex_roots = [
        (-b + sqrt_discriminant) / (2 * a),
        (-b - sqrt_discriminant) / (2 * a),
    ]

    residuals = [
        abs(a * root**2 + b * root + c)
        for root in complex_roots
    ]

    tolerance = 1e-9 * max(
        1.0, abs(a), abs(b), abs(c)
    )

    verified = all(
        math.isfinite(residual) and residual <= tolerance
        for residual in residuals
    )

    # Convert roots into standard JSON-compatible values.
    roots = []

    for root in complex_roots:
        if root.imag == 0:
            roots.append(float(root.real))
        else:
            roots.append({
                "real": float(root.real),
                "imaginary": float(root.imag),
            })

    root_type = (
        "two_real_roots"
        if discriminant > 0
        else "one_repeated_real_root"
        if discriminant == 0
        else "two_complex_roots"
    )

    return {
        "discriminant": discriminant,
        "roots": roots,
        "root_type": root_type,
        "residuals": residuals,
        "verified": verified,
    }
