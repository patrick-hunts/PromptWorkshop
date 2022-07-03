from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict


DEFAULT_CONFIG_PATH = Path.home() / ".sidequest_timer_config.json"
ENV_CONFIG_PATH = "SIDEQUEST_CONFIG_PATH"


@dataclass
class Config:
    db_path: str


def resolve_config_path() -> Path:
    override = os.environ.get(ENV_CONFIG_PATH)
    if override:
        return Path(override).expanduser()
    return DEFAULT_CONFIG_PATH


def load_config() -> Config:
    path = resolve_config_path()
    if not path.exists():
        # Default to the original hard-coded location to keep behaviour predictable.
        return Config(db_path="~/.sidequest_timer.json")

    raw: Dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    value = raw.get("db_path") or "~/.sidequest_timer.json"
    return Config(db_path=str(value))


def expand_db_path(config: Config) -> Path:
    return Path(config.db_path).expanduser()

