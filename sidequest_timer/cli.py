import argparse
from pathlib import Path

from .config import expand_db_path, load_config
from .formatting import format_entries_table, summarise_by_category
from .storage import append_entry, load_entries


DEFAULT_DB_PATH = Path.home() / ".sidequest_timer.json"
ENV_DB_PATH = "SIDEQUEST_DB_PATH"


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


def resolve_db_path() -> Path:
    # Environment variable wins, then the config file, and finally the original
    # default path as a last resort.
    override = os.environ.get(ENV_DB_PATH)
    if override:
        return Path(override).expanduser()

    config = load_config()
    return expand_db_path(config)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    db_path = resolve_db_path()

    if args.command == "add":
        entry = append_entry(
            db_path,
            description=args.description,
            category=args.category,
            minutes=args.minutes,
        )
        print(
            f"saved: {entry.description!r} "
            f"({entry.minutes} min, category={entry.category})"
        )
    elif args.command == "list":
        entries = load_entries(db_path)
        if not entries:
            print("no entries yet")
            return 0
        print(format_entries_table(entries))
    elif args.command == "summary":
        entries = load_entries(db_path)
        if not entries:
            print("no entries yet")
            return 0
        print(summarise_by_category(entries))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
