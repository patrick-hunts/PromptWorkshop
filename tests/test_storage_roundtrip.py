from pathlib import Path

from sidequest_timer.storage import append_entry, load_entries


def test_append_and_load_roundtrip(tmp_path: Path):
    db_path = tmp_path / "db.json"

    append_entry(
        db_path,
        description="Test entry",
        category="dev",
        minutes=10,
    )

    entries = load_entries(db_path)
    assert len(entries) == 1
    assert entries[0].description == "Test entry"
    assert entries[0].category == "dev"
