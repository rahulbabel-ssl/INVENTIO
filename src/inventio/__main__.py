
import argparse

from inventio.agent import run_agent
from inventio.physics import (
    calculate_net_force,
    calculate_weight,
    calculate_kinetic_energy,
    calculate_spring_force,
)
from inventio.validation import (
    convert_unit,
    check_dimension,
    validate_equation,
)
from inventio.simulation import simulate_projectile
from inventio.visualization import plot_projectile_trajectory


def main() -> None:
    parser = argparse.ArgumentParser(
        description="INVENTIO - AI Physics Research Agent"
    )

    parser.add_argument(
        "question",
        nargs="*",
        help="Physics question to investigate",
    )

    parser.add_argument(
        "--calculate",
        choices=["force", "weight", "kinetic-energy", "spring-force"],
    )

    parser.add_argument("--mass", type=float)
    parser.add_argument("--acceleration", type=float)
    parser.add_argument("--gravity", type=float, default=9.80665)
    parser.add_argument("--velocity", type=float)
    parser.add_argument("--spring-constant", type=float)
    parser.add_argument("--displacement", type=float)

    parser.add_argument(
        "--convert",
        nargs=3,
        metavar=("VALUE", "FROM_UNIT", "TO_UNIT"),
    )

    parser.add_argument(
        "--check-dimensions",
        nargs=2,
        metavar=("UNIT_1", "UNIT_2"),
    )

    parser.add_argument(
        "--validate-equation",
        nargs=2,
        metavar=("RESULT_UNIT", "EXPECTED_UNIT"),
    )

    parser.add_argument(
        "--simulate",
        choices=["projectile"],
        help="Run a physics simulation",
    )

    parser.add_argument(
        "--angle",
        type=float,
        help="Projectile launch angle in degrees",
    )

    parser.add_argument(
        "--time-step",
        type=float,
        default=0.01,
        help="Simulation time step in seconds",
    )

    parser.add_argument(
        "--plot",
        action="store_true",
        help="Generate and save the projectile trajectory graph",
    )

    args = parser.parse_args()

    if args.convert:
        value = float(args.convert[0])
        result = convert_unit(value, args.convert[1], args.convert[2])
        print(f"Converted value: {result} {args.convert[2]}")
        return

    if args.check_dimensions:
        result = check_dimension(*args.check_dimensions)
        print(f"Dimensions compatible: {result}")
        return

    if args.validate_equation:
        result = validate_equation(*args.validate_equation)
        print(f"Equation dimensions valid: {result}")
        return

    if args.simulate:
        if args.velocity is None or args.angle is None:
            parser.error(
                "Projectile simulation requires --velocity and --angle"
            )

        result = simulate_projectile(
            initial_velocity_m_s=args.velocity,
            launch_angle_deg=args.angle,
            gravity_m_s2=args.gravity,
            time_step_s=args.time_step,
        )

        print("\nINVENTIO — Projectile Simulation")
        print("--------------------------------")
        print(f"Initial velocity: {args.velocity} m/s")
        print(f"Launch angle: {args.angle} degrees")
        print(f"Flight time: {result['time_of_flight_s']:.3f} s")
        print(f"Maximum height: {result['maximum_height_m']:.3f} m")
        print(f"Horizontal range: {result['horizontal_range_m']:.3f} m")
        print(f"Trajectory points: {len(result['time_s'])}")

        if args.plot:
            graph_path = plot_projectile_trajectory(result)
            print(f"Trajectory graph saved: {graph_path}")

        return

    if args.calculate:
        if args.calculate == "force":
            if args.mass is None or args.acceleration is None:
                parser.error("Force requires --mass and --acceleration")

            result = calculate_net_force(args.mass, args.acceleration)
            print(f"Net force: {result} N")

        elif args.calculate == "weight":
            if args.mass is None:
                parser.error("Weight requires --mass")

            result = calculate_weight(args.mass, args.gravity)
            print(f"Weight: {result} N")

        elif args.calculate == "kinetic-energy":
            if args.mass is None or args.velocity is None:
                parser.error("Kinetic energy requires --mass and --velocity")

            result = calculate_kinetic_energy(args.mass, args.velocity)
            print(f"Kinetic energy: {result} J")

        elif args.calculate == "spring-force":
            if args.spring_constant is None or args.displacement is None:
                parser.error(
                    "Spring force requires --spring-constant and --displacement"
                )

            result = calculate_spring_force(
                args.spring_constant,
                args.displacement,
            )
            print(f"Spring restoring force: {result} N")

        return

    if not args.question:
        parser.error(
            "Provide a question or a calculation, validation, or simulation option"
        )

    question = " ".join(args.question)

    print("\nINVENTIO is investigating your question...\n")
    print(run_agent(question))


if __name__ == "__main__":
    main()
