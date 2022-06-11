from __future__ import annotations

from collections import defaultdict
from typing import Iterable, List, Tuple

from .storage import Entry


def format_entries_table(entries: Iterable[Entry]) -> str:
    rows: List[Tuple[str, str, str, str]] = [
        ("when", "minutes", "category", "description")
    ]
    for entry in entries:
        rows.append(
            (
                entry.created_at,
                str(entry.minutes),
                entry.category,
                entry.description,
            )
        )

    widths = [max(len(row[i]) for row in rows) for i in range(4)]

    lines: List[str] = []
    for index, row in enumerate(rows):
        padded = [
            row[i].ljust(widths[i]) if i != 1 else row[i].rjust(widths[i])
            for i in range(4)
        ]
        line = "  ".join(padded)
        lines.append(line)
        if index == 0:
            lines.append("-" * len(line))
    return "\n".join(lines)


def summarise_by_category(entries: Iterable[Entry]) -> str:
    totals = defaultdict(int)
    for entry in entries:
        totals[entry.category] += entry.minutes

    rows: List[Tuple[str, str]] = [("category", "minutes")]
    for category, total in sorted(totals.items(), key=lambda item: item[0]):
        rows.append((category, str(total)))

    widths = [max(len(row[i]) for row in rows) for i in range(2)]
    lines: List[str] = []
    for index, row in enumerate(rows):
        padded = [row[0].ljust(widths[0]), row[1].rjust(widths[1])]
        line = "  ".join(padded)
        lines.append(line)
        if index == 0:
            lines.append("-" * len(line))
    return "\n".join(lines)

