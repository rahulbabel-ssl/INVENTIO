import argparse

from inventio.agent import run_agent


def main() -> None:
    """Run INVENTIO from the command line."""

    parser = argparse.ArgumentParser(
        description="INVENTIO - AI Physics Research Agent"
    )

    parser.add_argument(
        "question",
        type=str,
        help="Physics question to investigate",
    )

    args = parser.parse_args()

    print("\nINVENTIO is investigating your question...\n")

    response = run_agent(args.question)

    print(response)


if __name__ == "__main__":
    main()
