import argparse


import argparse

from inventio.agent import run_agent
from inventio.physics import (
    calculate_net_force,
    calculate_weight,
    calculate_kinetic_energy,
    calculate_spring_force,
)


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
        help="Run a deterministic physics calculation",
    )

    parser.add_argument("--mass", type=float)
    parser.add_argument("--acceleration", type=float)
    parser.add_argument("--gravity", type=float, default=9.80665)
    parser.add_argument("--velocity", type=float)
    parser.add_argument("--spring-constant", type=float)
    parser.add_argument("--displacement", type=float)

    args = parser.parse_args()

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
        parser.error("Provide a question or use --calculate")

    question = " ".join(args.question)

    print("\nINVENTIO is investigating your question...\n")
    print(run_agent(question))


if __name__ == "__main__":
    main()
