from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, List, Dict, Any


@dataclass
class Entry:
    created_at: str
    description: str
    category: str
    minutes: int


def _now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


def load_entries(path: Path) -> List[Entry]:
    if not path.exists():
        return []

    content = path.read_text(encoding="utf-8")
    if not content.strip():
        return []

    raw: Iterable[Dict[str, Any]] = json.loads(content)
    entries: List[Entry] = []
    for item in raw:
        # Be a bit defensive in case of manual edits.
        try:
            entries.append(
                Entry(
                    created_at=item.get("created_at") or _now_iso(),
                    description=item["description"],
                    category=item.get("category", "general"),
                    minutes=int(item.get("minutes", 0)),
                )
            )
        except Exception:
            # Skip rows that do not look usable.
            continue
    return entries


def append_entry(
    path: Path,
    description: str,
    category: str,
    minutes: int,
) -> Entry:
    entries = load_entries(path)
    entry = Entry(
        created_at=_now_iso(),
        description=description,
        category=category,
        minutes=minutes,
    )
    entries.append(entry)

    serialised = [asdict(item) for item in entries]
    path.write_text(json.dumps(serialised, indent=2, sort_keys=True), encoding="utf-8")
    return entry

