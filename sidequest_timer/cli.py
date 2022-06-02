import argparse
from pathlib import Path


DEFAULT_DB_PATH = Path.home() / ".sidequest_timer.json"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sidequest",
        description="Track tiny side quests you do in your spare time.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new side quest entry.")
    add_parser.add_argument("description", help="Short description of what you did.")
    add_parser.add_argument(
        "--category",
        "-c",
        default="general",
        help="Optional category, e.g. reading, dev, chores.",
    )
    add_parser.add_argument(
        "--minutes",
        "-m",
        type=int,
        default=15,
        help="Rough number of minutes you spent.",
    )

    subparsers.add_parser("list", help="List recent entries.")
    subparsers.add_parser("summary", help="Summarize time spent.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    # Wiring will be filled in later commits; for now we just echo.
    if args.command == "add":
        print(
            f"[planned] add entry: {args.description!r}, "
            f"category={args.category}, minutes={args.minutes}"
        )
    elif args.command == "list":
        print("[planned] list recent entries")
    elif args.command == "summary":
        print("[planned] show summary")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

