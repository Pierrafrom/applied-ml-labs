"""Command line entry point: ``uv run python -m applied_ml``."""

from applied_ml.hello import ASSIGNMENT_TITLES, build_greeting


def main() -> None:
    """Print the hello-world greeting of every assignment."""
    for assignment_id in ASSIGNMENT_TITLES:
        print(build_greeting(assignment_id))  # noqa: T201


if __name__ == "__main__":
    main()
