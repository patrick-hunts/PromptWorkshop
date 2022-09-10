SideQuestTimer
==============

SideQuestTimer is a tiny command line tool for tracking small personal side quests you work on in your spare time.

The idea is to keep things lightweight and simple: you add a short description, an optional category, and the minutes you spent. The tool appends entries to a local JSON file so you can glance back later and see where your evenings and weekends went.

This is mostly a scratchpad project for personal use and tinkering.

Planned features
----------------

- Add a new entry with description, category, and minutes
- List recent entries in a simple table
- Summarize time spent by category
- Basic configuration for where data is stored

Quick start (planned)
---------------------

These commands are not wired up yet, but the intent is:

- `sidequest add "Cleaned up dotfiles" --category dev --minutes 25`
- `sidequest list`
- `sidequest summary --by category`

Configuration
-------------

By default SideQuestTimer writes to `~/.sidequest_timer.json`. If you prefer to keep things in a different folder you can either:

- Set `SIDEQUEST_DB_PATH` to point at a specific file, or
- Create a small JSON config file at `~/.sidequest_timer_config.json` with a single `db_path` field.

Example config file:

.. code-block:: json

    {
      "db_path": "~/notes/sidequests.json"
    }

Everything is intentionally plain and file-based so it is easy to move around or back up.
