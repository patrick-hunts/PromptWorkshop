from sidequest_timer.formatting import format_entries_table, summarise_by_category
from sidequest_timer.storage import Entry


def sample_entries():
    return [
        Entry(
            created_at="2022-06-11T08:42:19",
            description="Read a few pages of a book",
            category="reading",
            minutes=20,
        ),
        Entry(
            created_at="2022-06-12T09:10:03",
            description="Quick refactor on a personal script",
            category="dev",
            minutes=35,
        ),
    ]


def test_format_entries_table_shapes_text():
    table = format_entries_table(sample_entries())
    assert "when" in table
    assert "minutes" in table
    assert "reading" in table
    assert "dev" in table


def test_summarise_by_category_shows_totals():
    table = summarise_by_category(sample_entries())
    assert "reading" in table
    assert "dev" in table
    assert "20" in table
    assert "35" in table

